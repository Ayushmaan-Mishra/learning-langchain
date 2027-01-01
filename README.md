# Learning LangChain

A personal learning repository documenting my hands-on journey with LangChain and large language models in Python. I am starting with Google Gemini integrations and will add more examples as I explore the LangChain ecosystem.

## What I am learning

- How to initialize and invoke language and chat models using LangChain.
- How to configure model parameters such as temperature and maximum output tokens.
- How to manage API credentials using environment variables.
- Embedding models, prompt templates, chains, and retrieval-augmented generation (planned).

## Project structure

| Path | Purpose |
| --- | --- |
| `1.LLMs/1.llm_demo.py` | Basic Gemini model invocation using `ChatGoogleGenerativeAI`. |
| `2.ChatModels/chatmodel_gemini.py` | An experiment with the `GoogleGenerativeAI` model wrapper. |
| `3.EmbeddedModels/` | Reserved for upcoming embedding experiments. |
| `test.py` | Checks the installed LangChain version. |
| `requirements.txt` | Python dependencies for the learning project. |

## Getting started

### 1. Set up the environment

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 2. Configure your API key

Copy `.env.example` to `.env` and replace the placeholder with your Google Gemini API key.

```powershell
Copy-Item .env.example .env
```

### 3. Run the examples

```powershell
python test.py
python 1.LLMs/1.llm_demo.py
python 2.ChatModels/chatmodel_gemini.py
python -m streamlit run .\Langchain_prompt\prompt_ui.py
```

The model examples and Streamlit app require a valid API key and access to the configured Gemini model. These scripts are part of an ongoing learning project and may evolve as I explore different model integrations.

## Learning roadmap

- [x] Set up LangChain and Python dependencies
- [x] Experiment with Gemini model invocation
- [ ] Explore embedding models
- [ ] Learn prompt templates and chains
- [ ] Build a basic retrieval-augmented generation (RAG) application

This repository will grow as I continue learning and experimenting with LangChain.
