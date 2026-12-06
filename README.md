# Support Ticket Intelligence Platform

An end-to-end ML and GenAI system for IT support tickets: it classifies tickets,
routes them to the right team, and suggests fixes using past tickets and
knowledge-base documents.

> Status: in progress. I'm building this project step by step to learn ML, NLP,
> GenAI, MLOps and DevOps.

## Planned features
- Classify tickets into Network, Infrastructure, Database, Security and Application
- Recommend the support team, with a confidence score
- Suggest fixes with retrieval-augmented generation (RAG)
- REST API with FastAPI
- Experiment tracking, model versioning and retraining with MLflow
- Docker, CI/CD with GitHub Actions, AWS deployment

## Progress
- [x] Phase 1: Python fundamentals (rule-based classifier, classes, modules, exceptions, logging)
- [ ] Phase 2: Data engineering
- [ ] Phase 3: Machine learning
- [ ] Phase 4: NLP and GenAI
- [ ] Phase 5: REST API
- [ ] Phase 6: Docker
- [ ] Phase 7: MLOps
- [ ] Phase 8: AWS and DevOps
- [ ] Phase 9: Integration

## Run locally (Windows)
    git clone https://github.com/<your-username>/support-ticket-intelligence-platform.git
    cd support-ticket-intelligence-platform
    python -m venv .venv
    .\.venv\Scripts\Activate.ps1
    pip install -r requirements.txt
    python learning\phase1_python\lesson08_exercise\main.py

## Tech stack
Python 3.12 (more added each phase)