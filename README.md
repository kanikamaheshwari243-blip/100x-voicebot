
# 100x Textbot — Stage 1 Assessment (Streamlit)

This repository contains a Streamlit web app that implements a text-input version of the Stage 1 voicebot demo. It uses embedded personal answers and simple keyword matching to return replies — no external API keys are required.

## Files
- `app.py` — Streamlit application (type your question and get the bot's reply)
- `requirements.txt` — Python package list for deployment
- `README.md` — this file

## How to run locally
1. Install Python 3.8+
2. Create a virtual environment (recommended) and activate it
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the app:
   ```bash
   streamlit run app.py
   ```
5. Open the URL shown by Streamlit in your browser (http://localhost:8501 by default).

## Deploy on Streamlit Cloud
1. Create a GitHub repository and push these files.
2. Go to https://streamlit.io/cloud and link your GitHub account.
3. Click 'New app', choose the repo and branch, and deploy. Streamlit Cloud will install dependencies from `requirements.txt` and run `app.py` automatically.
