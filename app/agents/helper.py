import subprocess
import shlex
import logging
from pathlib import Path
from typing import Optional, List, Union
from dataclasses import dataclass

logger = logging.getLogger(__name__)


@dataclass
class CommandResult:
    """Result of running a command with safe_run."""

    command: str
    returncode: int
    stdout: str
    stderr: str
    execution_time: float


def safe_run(
    command: Union[str, List[str]],
    cwd: Optional[Union[str, Path]] = None,
    timeout: float = 30.0,
    allowed_commands: Optional[List[str]] = None,
    capture_output: bool = True,
    text: bool = True,
    shell: bool = False,
) -> CommandResult:
    """
    Safely execute a command with security and error handling.

    Args:
        command: Command to execute (string or list of arguments)
        cwd: Working directory for command execution
        timeout: Maximum execution time in seconds
        allowed_commands: List of allowed command prefixes for security
        capture_output: Whether to capture stdout/stderr
        text: Whether to return output as text (vs bytes)
        shell: Whether to use shell execution (discouraged for security)

    Returns:
        CommandResult: Object containing command result details

    Raises:
        ValueError: If command is not allowed or invalid
        subprocess.TimeoutExpired: If command exceeds timeout
        subprocess.SubprocessError: For other subprocess errors
    """
    import time

    start_time = time.time()

    # Convert string command to list if needed
    if isinstance(command, str):
        if shell:
            cmd_list = command
        else:
            cmd_list = shlex.split(command)
            command_str = command
    else:
        cmd_list = command
        command_str = " ".join(shlex.quote(arg) for arg in command)

    # Security check: validate against allowed commands
    if allowed_commands is not None:
        if isinstance(cmd_list, str):
            first_word = cmd_list.split()[0] if cmd_list.strip() else ""
        else:
            first_word = cmd_list[0] if cmd_list else ""

        if not any(first_word.startswith(allowed) for allowed in allowed_commands):
            raise ValueError(
                f"Command '{first_word}' not allowed. "
                f"Allowed prefixes: {', '.join(allowed_commands)}"
            )

    # Default allowed commands for git operations (security baseline)
    git_safe_commands = [
        "git show",
        "git log",
        "git diff",
        "git rev-parse",
        "git status",
        "git branch",
        "git tag",
        "git ls-files",
        "git cat-file",
        "git blame",
        "git describe",
        "git shortlog",
        "git name-rev",
        "git rev-list",
    ]

    # If no allowed commands specified, use git-safe defaults
    if allowed_commands is None and isinstance(cmd_list, (str, list)):
        first_cmd = (
            (cmd_list.split()[0] if isinstance(cmd_list, str) else cmd_list[0])
            if cmd_list
            else ""
        )
        if first_cmd == "git":
            full_cmd = command_str
            if not any(full_cmd.startswith(safe_cmd) for safe_cmd in git_safe_commands):
                logger.warning(f"Git command may not be safe: {command_str}")

    # Validate working directory
    if cwd:
        cwd_path = Path(cwd)
        if not cwd_path.exists():
            raise ValueError(f"Working directory does not exist: {cwd}")
        if not cwd_path.is_dir():
            raise ValueError(f"Working directory is not a directory: {cwd}")

    logger.debug(f"Executing command: {command_str} (cwd: {cwd})")

    try:
        result = subprocess.run(
            cmd_list,
            cwd=cwd,
            timeout=timeout,
            capture_output=capture_output,
            text=text,
            shell=shell,
            check=False,  # Don't raise on non-zero exit codes
        )

        execution_time = time.time() - start_time

        # Log the result
        if result.returncode == 0:
            logger.debug(f"Command succeeded in {execution_time:.2f}s: {command_str}")
        else:
            logger.warning(
                f"Command failed with code {result.returncode} in {execution_time:.2f}s: {command_str}"
            )
            if result.stderr:
                logger.debug(f"Command stderr: {result.stderr[:200]}...")

        return CommandResult(
            command=command_str,
            returncode=result.returncode,
            stdout=result.stdout or "",
            stderr=result.stderr or "",
            execution_time=execution_time,
        )

    except subprocess.TimeoutExpired as e:
        execution_time = time.time() - start_time
        logger.error(f"Command timed out after {timeout}s: {command_str}")
        return CommandResult(
            command=command_str,
            returncode=-1,
            stdout="",
            stderr=f"Command timed out after {timeout} seconds",
            execution_time=execution_time,
        )

    except subprocess.SubprocessError as e:
        execution_time = time.time() - start_time
        logger.error(f"Subprocess error executing {command_str}: {e}")
        return CommandResult(
            command=command_str,
            returncode=-1,
            stdout="",
            stderr=f"Subprocess error: {str(e)}",
            execution_time=execution_time,
        )

    except Exception as e:
        execution_time = time.time() - start_time
        logger.error(f"Unexpected error executing {command_str}: {e}")
        return CommandResult(
            command=command_str,
            returncode=-1,
            stdout="",
            stderr=f"Unexpected error: {str(e)}",
            execution_time=execution_time,
        )


def safe_git(
    git_args: Union[str, List[str]],
    cwd: Optional[Union[str, Path]] = None,
    timeout: float = 30.0,
) -> CommandResult:
    """
    Safely execute a git command.

    Args:
        git_args: Git arguments (without 'git' prefix)
        cwd: Working directory (should be a git repository)
        timeout: Maximum execution time in seconds

    Returns:
        CommandResult: Object containing command result details
    """
    if isinstance(git_args, str):
        command = f"git {git_args}"
    else:
        command = ["git"] + git_args

    # Git-specific allowed commands
    git_allowed = [
        "git show",
        "git log",
        "git diff",
        "git rev-parse",
        "git status",
        "git branch",
        "git tag",
        "git ls-files",
        "git cat-file",
        "git blame",
        "git describe",
        "git shortlog",
        "git name-rev",
        "git rev-list",
    ]

    return safe_run(
        command=command,
        cwd=cwd,
        timeout=timeout,
        allowed_commands=git_allowed,
    )
