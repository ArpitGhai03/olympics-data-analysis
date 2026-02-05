# Olympics Data Analysis

This repository contains an Olympics data cleaning notebook, a Streamlit dashboard, and the cleaned dataset.

Files:
- `main.ipynb` — Jupyter notebook with the data cleaning steps, EDA, and focused visualizations.
- `streamlit_app.py` — interactive Streamlit dashboard (uses `athlete_events_cleaned.csv`).
- `athlete_events_cleaned.csv` — cleaned CSV (ready for analysis and dashboard).
- `requirements.txt` — Python dependencies for local run and deployment.

Quick local run (Windows):
1. Create and activate a virtual environment
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\activate
   pip install -r requirements.txt
   streamlit run streamlit_app.py
   ```

Deploy to Streamlit Community Cloud (fastest):
1. Push this repo to GitHub (see commands below).
2. Go to https://share.streamlit.io, sign in with GitHub and create a new app.
3. Select the `olympics-data-analysis` repo, branch (main) and set the file to `streamlit_app.py`.

Git: push steps (if repo is created and remote is set):
```bash
git add .
git commit -m "Add notebook, Streamlit app, cleaned data, and deployment files"
git branch -M main
git push -u origin main
```

If you haven't created a repo yet or need help connecting to your GitHub remote, tell me and I can give step-by-step guidance.

Notes & tips:
- The app reads `athlete_events_cleaned.csv` from the repo root — keep that file in the repo or point the app to a remote URL if you prefer not to commit the CSV.
- If you want continuous deployment on Render or other hosts, add a `Procfile` (included) or a `Dockerfile` (I can add one if you want a container).

License: MIT (see `LICENSE`)
