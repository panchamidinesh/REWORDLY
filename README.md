# REWORDLY— AI Professional Email Rewriter

REWORDLY rewrites casual or unprofessional emails into polished, 
context-aware professional communication using LLaMA/Mistral via HuggingFace.

## Features
- Context-aware rewriting by recipient type and urgency
- Tone classification before rewriting
- Explanation of what was improved
- Input validation

## Tech Stack
- LangChain + Mistral 7B (HuggingFace Inference API)
- Streamlit frontend
- Modular backend: prompts, tone classifier, validator

## Run Locally
pip install -r requirements.txt
export HF_TOKEN=your_token_here
streamlit run frontend/app.py

## Project Structure
GEN AI/
├── backend/
│   ├── main.py
│   ├── prompts.py
│   ├── tone_classifier.py
│   └── validator.py
├── frontend/
│   └── app.py
├── requirements.txt
└── README.md
