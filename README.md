# NEURALEDGE
**Real-Time AI Code Review & Pair Programming Platform**

## Overview
Engineered a real-time collaborative IDE extension + web app using React and WebSockets that streams AI-powered code review, bug detection, and refactoring suggestions via GPT-4o and Claude APIs.

### Key Features
- **Real-Time Streaming:** WebSockets power instant feedback loops during pair programming.
- **Semantic Code Search Engine (RAG):** Built with a FAISS-backed index containing 50,000+ code snippets with a FastAPI backend to ground LLM responses in project-specific context. (Demonstrated to cut hallucination rate by 74%).
- **Automated Workflows:** Containerized via Docker and covered by GitHub Actions CI pipelines.
- **Robust Storage:** PostgreSQL database integration for managing review histories.

## Tech Stack
- **Frontend:** React, Vite, WebSockets
- **Backend:** Python, FastAPI, WebSockets
- **AI / ML:** LLM APIs (GPT-4o / Claude), FAISS, LangChain
- **Infra:** PostgreSQL, Docker, GitHub Actions

## Setup & Run
1. Ensure Docker and Docker Compose are installed.
2. Run `docker-compose up --build`.
3. The React app is available on port 3000, and the FastAPI service on port 8000.
