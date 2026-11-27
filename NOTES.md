# Day 1 – AI Agent Fundamentals & Environment Setup

## 1. Objective
Understand AI Agent fundamentals and establish a Python development environment connected to Google's Gemini API.

## 2. Environment Setup
- Python 3.13
- VS Code
- uv package manager
- Git and GitHub
- Virtual environment: `.venv`

## 3. Dependencies Installed
- `google-genai` – Gemini API integration.
- `python-dotenv` – Environment variable management.

## 4. Important Concepts Learned

### What is an AI Agent?
An AI Agent is a system that uses an AI model to understand a goal, make decisions, select tools and execute actions to accomplish a task.

### What is an LLM?
A Large Language Model (LLM) is an AI model trained to understand and generate human language.

### What is an API?
An API allows two software applications to communicate with each other.

### What is an API Key?
An API key is a credential used to authenticate requests to an API.

### What is an Agent Loop?
The Agent Loop represents the continuous process of:
1. Observe
2. Think
3. Act
4. Observe the result
5. Repeat or finish

## 5. Practical Implementation
Built my first Python application using the Gemini API.

### Implementation Flow
1. Imported required libraries.
2. Loaded environment variables using `python-dotenv`.
3. Retrieved the Gemini API key.
4. Validated the API key.
5. Initialized the Gemini client.
6. Sent a prompt using `generate_content()`.
7. Displayed the generated response.

## 6. Project Structure

```text
ai-agents-21-days/
│
├── .venv/
├── src/
│   └── main.py
├── .env
├── .gitignore
├── .python-version
├── pyproject.toml
├── README.md
└── uv.lock
```

## 7. What I Learned
- Creating and activating Python virtual environments.
- Managing Python dependencies using uv.
- Securing API keys using environment variables.
- Connecting Python applications with Gemini.
- Sending prompts and receiving LLM responses.
- Understanding the difference between an LLM application and an AI Agent.

## 8. Practical Result
Successfully connected Python with the Gemini API and generated my first AI response.

## 9. Key Takeaway
A basic LLM application generates responses, whereas an AI Agent can make decisions and use tools to accomplish goals.

## 10. Next Learning Goal
Understand the internal architecture of AI Agents and how the Agent Loop works.