# AI-Powered Research & Content Creation Crew

<p align="center"><strong>Research, plan, write and review content with a team of specialised AI agents.</strong></p>
<p align="center">![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white) ![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white) ![CrewAI](https://img.shields.io/badge/Agents-CrewAI-5A3EBA) ![CI](https://img.shields.io/badge/CI-GitHub%20Actions-2088FF?logo=githubactions&logoColor=white)</p>

## Overview
A Streamlit application powered by CrewAI. Five agents collaborate to turn a topic into a structured content draft.

## Agent team
1. **Research Agent** — gathers research notes and source links.
2. **Content Strategist** — defines the audience and outline.
3. **Content Writer** — drafts the content.
4. **Editor & Fact-Checker** — reviews clarity and flags unsupported claims.
5. **SEO Agent** — prepares SEO metadata and headings.

## Setup
```powershell
git clone https://github.com/sariya2007/AI-Content-Crew.git
cd AI-Content-Crew
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```
Add the required Groq and Serper credentials to local `.env`, then run:
```bash
streamlit run app.py
```

## CI
A GitHub Actions workflow is included for dependency installation and test execution on pushes and pull requests to `main`.

## Responsible use & security
Verify sources and factual claims before publishing. Never commit `.env` or real API keys. For hosted deployment, configure secrets in the hosting provider.

## Repository
[Open AI Content Crew](https://github.com/sariya2007/AI-Content-Crew)
