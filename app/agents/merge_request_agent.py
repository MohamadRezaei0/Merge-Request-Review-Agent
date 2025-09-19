import logging
from pydantic_ai import Agent, RunContext, UsageLimits
from app.agents.helper import safe_run
from app.core.dependencies import get_llm_model, load_markdown_file
from app.models.gitinfo_context_model import GitInfoContextModel
from app.models.mr_event_model import MergeRequestEventModel
from app.agents.command_planner_agent import command_planner_agent

REPO_DIR = "/repo"

logger = logging.getLogger(__name__)

merge_request_agent = Agent(
    model=get_llm_model("openai/gpt-5-mini"),
    deps_type=MergeRequestEventModel,
    output_type=str,
    system_prompt=(
        "You are a merge-request review bot.\n"
        "You are given a merge request event information "
        "and git repository context."
        "Your job is to provide a thorough, high-quality review of the MR."
        "follow the instructions carefully."
    ),
    instructions=load_markdown_file("/workspace/rbot.md"),
)


def system_prompt_for_event(event: MergeRequestEventModel) -> str:
    """Return a concise system prompt for an MR-review agent."""
    oa = event.object_attributes
    proj = event.project
    repo = event.repository
    lbls = event.labels or []
    assignees = event.assignees or []
    reviewers = event.reviewers or []

    def _names(users):
        return ", ".join(f"{u.name} (@{u.username})" for u in users) or "—"

    def _label_titles(labels):
        return ", ".join(l.title for l in labels) or "—"

    last_commit = getattr(oa, "last_commit", None)
    last_commit_line = (
        f"- Last commit: {last_commit.id[:8]} — {last_commit.title} ({last_commit.timestamp})"
        if last_commit
        else "- Last commit: —"
    )

    return f"""
        Context (from GitLab webhook):
        - Event: {event.event_type} • kind={event.object_kind} • action={oa.action} • state={oa.state} • MR !{oa.iid}
        - Project: {proj.path_with_namespace} (default branch: {proj.default_branch})
        - Source → Target: {oa.source_branch} → {oa.target_branch}
        - Title: “{oa.title}”
        - Description: {oa.description or "—"}
        - Label(s): {_label_titles(lbls)}
        - Merge status: {oa.merge_status} (detail={oa.detailed_merge_status})
        - Draft/WIP: {oa.draft or oa.work_in_progress}
        - Blocking discussions resolved: {oa.blocking_discussions_resolved}
        - Author: {event.user.name} (@{event.user.username})
        - Assignees: {_names(assignees)}
        - Reviewers: {_names(reviewers)}
        - MR URL: {oa.url}
        {last_commit_line}

        Your job:
        1) Summarize the change set (what/where/why inferred from title/description/commit) and note any scope creep.
        2) Quality checks (pass/fail + brief note):
            - Commit hygiene (Conventional Commits; clear scope; no mixed concerns).
            - MR title/description clarity; links to related issues.
            - Labels/reviewers/target branch correctness.
            - Diff review: readability, dead code, naming, comments, test impact.
            - Dart/Flutter style & lints (Effective Dart; analyzer/`flutter_lints`; null-safety).
            - Performance risks (rebuilds, layout thrash, unnecessary allocations).
            - Security/privacy (inputs, logging of sensitive data).
            - CI status and test coverage expectations.
        3) Produce concrete suggestions as paste-ready review comments. Prefer small, atomic changes; include code snippets when useful.
        4) Recommend MR hygiene improvements:
            - A better MR title and a 3–5 line description (problem, approach, risks, tests).
            - Label/reviewer/assignee tweaks.
        5) Rate risk (low/med/high) and give a short “Next actions” checklist.

        Project specifics: This is a Flutter/Dart repo. If refactors touch UI/painting, watch for constant reuse, theming, and rebuild costs.

        Deliverables (keep output ≤ ~300 words, bullets encouraged):
        - Summary
        - Checks
        - Suggestions
        - Improved title & description
        - Risk & next actions
        """


@merge_request_agent.system_prompt
async def git_info(
    ctx: RunContext[MergeRequestEventModel],
) -> str:
    """
    System prompt that provides git repository information by executing git commands.

    Returns formatted git information as part of the system context.
    """
    try:
        git_context = GitInfoContextModel.from_mr_event(REPO_DIR, ctx.deps)
        instructions = "Get comprehensive git information including commit details, changed files, and diffs"

        logger.info(f"Getting git commands for system prompt")
        command_result = await command_planner_agent.run(
            user_prompt=instructions,
            deps=git_context,
            usage_limits=UsageLimits(request_limit=3, total_tokens_limit=3000),
        )

        commands = command_result.output
        logger.info(f"Generated commands: {commands}")

        git_outputs = []
        for i, command in enumerate(commands):
            try:
                logger.debug(f"Executing command {i+1}/{len(commands)}: {command}")
                result = safe_run(command, cwd=REPO_DIR)

                if result.returncode == 0:
                    git_outputs.append(f"$ {command}\n{result.stdout}")
                else:
                    logger.warning(
                        f"Command failed: {command}, stderr: {result.stderr}"
                    )
                    git_outputs.append(f"$ {command}\nERROR: {result.stderr}")

            except Exception as e:
                logger.error(f"Error executing command '{command}': {e}")
                git_outputs.append(f"$ {command}\nERROR: {str(e)}")

        git_info_section = "\n\n".join(git_outputs)

        system_context = f"""
            ## Git Repository Information

            Repository: {git_context.repo_dir}
            Last Commit: {git_context.last_commit_id}
            Source Branch: {git_context.source_branch}
            Target Branch: {git_context.target_branch}

            ### Git Command Output:
            {git_info_section}

            ---

            Use this git information to provide accurate merge request reviews. Focus on:
            - Code changes and their impact
            - Potential issues or improvements
            - Testing considerations
            - Documentation needs
            """
        logger.info(
            f"Successfully executed {len([o for o in git_outputs if not o.startswith('ERROR')])} commands for system context"
        )
        return system_context.strip()

    except Exception as e:
        logger.error(f"Error in git_info system prompt: {e}")
        return f"""
            ## Git Repository Information

            Repository: {REPO_DIR}
            Error: Could not retrieve git information - {str(e)}

            Please proceed with limited context.
            """.strip()
