# Hariom Yadav — Portfolio

A responsive, interactive portfolio built with **Python + Streamlit**, highlighting Data Engineering, backend development, analytics and machine-learning projects.

## Features
- Dark responsive layout with animated hero and card hover transitions
- Interactive project filtering by domain
- Skills, education, project summaries and contact section
- Contact form prepares an email draft without storing messages or exposing credentials
- Editable profile, project details and links in `app.py`

## Run locally (Windows / VS Code)

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run app.py
```

If PowerShell blocks activation, run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` in that terminal, then activate again.

## Personalize before publishing

Edit the `PROFILE` dictionary in `app.py`: professional email, GitHub URL, LinkedIn URL and resume URL. Then update each project's `github` and `demo` values with the real links. Empty links are intentionally not fabricated. Verify descriptions and technologies against the final implementation before publishing.

Optional: place your resume or project screenshots in `assets/` and add them to the relevant sections.

## Deploy on Streamlit Community Cloud
1. Create a GitHub repository, for example `hariom-portfolio`.
2. Upload the **contents** of this folder to the repository root (ensure `app.py` is at root).
3. Commit and push to the `main` branch.
4. Sign in at [Streamlit Community Cloud](https://share.streamlit.io/) using GitHub.
5. Select **Create app**, choose the repository, branch `main`, and main file path `app.py`.
6. Deploy. Streamlit installs packages from `requirements.txt`.
7. Test the public URL on desktop and mobile.

## Contact form
The form creates a `mailto:` draft in the visitor's email application. It does not send or store messages itself. For server-side delivery, connect a trusted form service or backend and keep credentials in Streamlit secrets; never commit passwords, API keys or database credentials.

## Structure

```text
hariom-portfolio/
├── .streamlit/config.toml
├── assets/
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```
