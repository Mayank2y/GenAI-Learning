# GenAI Learning Repository

This repository contains my hands-on experiments with Generative AI models using different providers.

## Implementations

- Gemini chatbot (Google GenAI)
- Hugging Face chatbot (DeepSeek)
- Local LLM chatbot (TinyLlama)

## Features

- API-based chat models
- Local model inference
- Environment-based configuration
- LangChain integration

## Tech Stack

- Python
- LangChain
- OpenAI / Gemini / Hugging Face
- FastAPI (planned)

## Setup

git clone <repo>
cd genai-learning
pip install -r requirements.txt


## Project Structure

genai-learning/
│
├── chat_models/        # Different chatbot implementations
│   ├── gemini_chat.py
│   ├── huggingface_chat.py
│   └── local_llm_chat.py
│
├── docs/               # Notes and learnings
├── assets/             # Screenshots
├── requirements.txt
├── .env.example
└── README.md

## Model Implementations

### 1. Gemini Chatbot
- Uses Google Gemini API via LangChain
- Suitable for fast general-purpose queries

### 2. Hugging Face Chatbot
- Uses hosted models (DeepSeek)
- Demonstrates API-based inference

### 3. Local LLM Chatbot
- Runs TinyLlama locally using HuggingFacePipeline
- No API required
- Works offline

## Key Learnings

- Difference between API-based and local LLMs
- Managing API keys securely using environment variables
- Using LangChain to abstract multiple LLM providers
- Handling model parameters (tokens, sampling, penalties)
- Trade-offs between performance, cost, and control

## Challenges Faced

- Managing multiple API keys securely
- Understanding differences between various LLM providers
- Running local models efficiently with limited resources
- Configuring model parameters for better output

## Usage

Run different models:

python chat_models/gemini_chat.py
python chat_models/huggingface_chat.py
python chat_models/local_llm_chat.py


## Future Improvements

- Build a multi-model AI router
- Add conversation memory
- Create a frontend UI (React)
- Implement Retrieval-Augmented Generation (RAG)
- Add FastAPI backend for deployment

## Screenshots

![alt text](<Screenshot 2026-04-28 235717.png>)