# AI-Powered Research & Content Creation Crew

A Streamlit application powered by CrewAI. Five agents collaborate in sequence:

1. Research Agent — researches the topic and gathers source URLs.
2. Content Strategist Agent — defines the audience and article outline.
3. Content Writer Agent — writes the article.
4. Editor & Fact-Checker Agent — edits the article and flags unsupported claims.
5. SEO Agent — creates SEO metadata, keywords and headings.

## Setup (Windows PowerShell)

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
notepad .env
```

Add your own Groq and Serper API keys to `.env`, then run:

```powershell
streamlit run app.py
```

## CI/CD

GitHub Actions runs dependency installation and pytest automatically on pushes and pull requests to `main`.

For automatic hosting deployment, connect this repository to Streamlit Community Cloud and add `GROQ_API_KEY` and `SERPER_API_KEY` in the app's Secrets settings. Deployment is then triggered by approved pushes to the connected branch.

## Security

Never commit `.env` or publish API keys. The `.gitignore` file excludes `.env`.

## Notes

Research quality depends on the search results and model output. Always review generated sources and factual claims before publishing.
