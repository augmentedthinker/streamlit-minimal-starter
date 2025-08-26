# Streamlit Minimal Starter (No-Terminal Deploy)

This is the smallest possible Streamlit app so you can practice the deploy flow.

## Files
- `streamlit_app.py` — the app
- `requirements.txt` — what the cloud needs to install

## Deploy on Streamlit Community Cloud (GitHub-based)
1. Create a **public** GitHub repo (e.g., `streamlit-minimal-starter`).
2. Upload **both** files to the repo: `streamlit_app.py` and `requirements.txt`.
3. In Streamlit Community Cloud, click **New app**, choose your repo, branch (`main`), and main file `streamlit_app.py`.
4. Click **Deploy**. When it finishes building, you get a URL. Open it. You should see the title and a simple chart with a slider in the sidebar.

## Edit and Redeploy
- Any commit you push to GitHub will trigger a redeploy. Change the title, hit commit, refresh the app URL, and you’ll see it update.
