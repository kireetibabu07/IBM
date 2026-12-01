# AI Resume & Cover Letter Builder

A Streamlit app that uses Google's Gemini API to turn your details and a job description into a tailored, ATS-friendly resume and a matching cover letter. Built as an IBM SkillsBuild project.

![App UI](UI.png)

## Features
- Paste a job description and your experience, projects and skills
- Choose a resume style: Professional, Modern or Minimalist
- Generate a tailored resume (Markdown) and a cover letter
- Edit both in the browser and download them

## Setup

```bash
pip install -r requirements.txt
```

Get a Gemini API key from [Google AI Studio](https://aistudio.google.com/apikey), then provide it in **one** of these ways (never put it in a `.py` file):

- **Streamlit secrets** (local): create `.streamlit/secrets.toml` containing
  ```toml
  GOOGLE_API_KEY = "your-key"
  ```
  This file is listed in `.gitignore`.
- **Environment variable**: `export GOOGLE_API_KEY="your-key"` (PowerShell: `$env:GOOGLE_API_KEY="your-key"`)
- **Streamlit Community Cloud**: App settings → Secrets.

Optionally set `GEMINI_MODEL` the same way to use a model other than the default `gemini-2.5-flash`. Run `python check_models.py` to see which models your key can use.

## Run

```bash
streamlit run app.py
```

## Screenshots
| Resume | Cover letter |
|---|---|
| ![Resume](Resume.png) | ![Cover letter](CL.png) |

## Privacy
The app does not store your data, but your inputs are sent to the Gemini API. On the free tier Google may use them to improve its models.
