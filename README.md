# GitLab Merge Request Review Agent

This project implements a tool for **automated review of GitLab Merge Requests** using Large Language Model Agents and gitlab webhooks.

## Overview
The system connects to GitLab via webhooks: when a new Merge Request is created, a webhook event is sent to a lightweight **HTTP server** built with Python.  
The server processes the incoming payload, extracts the context of the Merge Request (commits, diffs, metadata), and then queries an LLM to generate **review suggestions**.  

These suggestions cover different aspects of the code, such as:
- **Correctness**
- **Readability**
- **Maintainability**
- **Security**

The response is returned as an **HTTP response** in **Markdown format**.

## Key Features
- **Automation of code reviews** → Reduces reviewer workload by surfacing potential issues and improvement ideas.  
- **Context-aware analysis** → Uses git commands (e.g., checking out branches or commits) to enrich the review context.  
- **Customizable rules** → Applies review policies defined at the bot level (global) or project level (via a `rbot.md` file inside the repository).  
- **Extensibility** → Easily extendable to support additional review strategies and agents.  

## Project Structure

```bash
├── app
│   ├── agents
│   │   ├── __init__.py
│   │   ├── helper.py
│   │   ├── merge_request_agent.py
│   │   └── command_planner_agent.py
│   ├── api
│   │   ├── __init__.py
│   │   └── v1
│   │       ├── __init__.py
│   │       └── routes
│   │           ├── __init__.py
│   │           ├── gitlab.py
│   │           └── health.py
│   ├── core
│   │   ├── __init__.py
│   │   ├── dependencies.py
│   │   └── gitlab_webhook_verifier.py
│   ├── main.py
│   └── models
│       ├── __init__.py
│       ├── mr_event_model.py
│       ├── mr_label_model.py
│       ├── mr_commit_model.py
│       ├── gitlab_user_model.py
│       ├── gitlab_project_model.py
│       ├── mr_object_attr_model.py
│       ├── gitinfo_context_model.py
│       ├── gitlab_repository_model.py
│       └── gitlab_webhook_headers_model.py
├── rbot.md
├── README.md
├── Dockerfile
├── docker-compose.yml
└── requirements.txt
```

## Deployment
The project is **Docker-based**. You can build and run the service as follows:

Before running, make sure to set the required environment variables in the .env file or your shell. use the `.env.template` file as a template.

```bash
docker build -t rbot . && docker run -p 8080:8080 -v /repo:/repo rbot
```

### Alternative: Using Docker Compose
You can also use Docker Compose for easier management:

```bash
docker-compose up --build
```
### Cloudflare Tunnel
To expose the service to the internet (for real GitLab webhooks), you can use [Cloudflare Tunnel](https://developers.cloudflare.com/cloudflare-one/connections/connect-apps/install-and-setup/tunnel-guide/).
On this project cloudflared is already included in the docker-compose file and you can easily find the service url in the tunnel service logs.


## Token Usage

The agents used in this repository consume, on average, about **$0.0046** per merge request event (using the GPT-5 mini model).
This amount can be reduced significantly by optimizing the prompts.

### Cost calculation(Average Case)

- **Input cost** = `4000 ÷ 1,000,000 × $0.25 = $0.001`
- **Output cost** = `1800 ÷ 1,000,000 × $2.00 = $0.0036`



## Next Works
- Reduce token usage by selecting commands instead of generating them.
- Use MCP server to separate LLM tools from the main application.
- Edit the prompts to reduce token usage.
- Add output validation for the agents.