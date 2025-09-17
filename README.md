```bash
├── app
│   ├── core
│   │   ├── dependencies.py
│   │   └── gitlab_webhook_verifier.py
│   ├── models
│   │   ├── __init__.py
│   │   ├── gitlab_project_model.py
│   │   ├── gitlab_repository_model.py
│   │   ├── gitlab_user_model.py
│   │   ├── gitlab_webhook_headers_model.py
│   │   ├── mr_commit_model.py
│   │   ├── mr_event_model.py
│   │   ├── mr_label_model.py
│   │   └── mr_object_attr_model.py
│   ├── api
│   │   ├── __init__.py
│   │   └── v1
│   │       ├── __init__.py
│   │       └── routes
│   │           ├── __init__.py
│   │           ├── gitlab.py
│   │           └── health.py
│   └── main.py
├── docker-compose.yml
├── Dockerfile
├── rbot.md
├── README.md
├── repo
├── requirements.txt
├── test_payload.json
└── test.json
```