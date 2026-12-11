# Cover Letter Writer

A web app that writes a cover letter for one specific job. Paste your CV and the job post, and it writes a letter for that job, using only the facts in your CV. The React page sends your text to my own Python API, and the API asks Claude to write the letter.

This is my third project and my first AI app, built while learning to become an AI engineer.

![The app: a CV and a job post on the left, the finished letter on the right](screenshot.png)

## Features

- Paste a CV and a job post, and get a cover letter for that job
- Uses only facts from the CV, and never invents experience, skills or numbers
- Plain text, 200 to 300 words, ready to paste into an email or a job form
- Copy the letter with one click
- Works on phones too
- Clear messages when something goes wrong, for example when the back end isn't running

## How it works

```text
React page      --{cv, job_post}-->   FastAPI back end   --prompt-->   Claude
(localhost:5173)                      (127.0.0.1:8000)
                <--{cover_letter}--                      <--letter--
```

- **Front end** (`frontend/`): a React app made with Vite. It sends the CV and the job post to the back end with `fetch`.
- **Back end** (`backend/main.py`): a FastAPI app with one endpoint, `POST /cover-letter`. It builds the prompt and calls Claude (`claude-opus-5-5`) with the Anthropic Python SDK.
- The API key and the prompt stay on the back end, so the browser never sees them.
- CORS is set so that only the React page can call the API from a browser.

## The prompt

The back end sends Claude a system prompt with a role and exact rules:

- Write only the letter, with no notes or tips before or after it
- Plain text only, with no Markdown
- No placeholders in brackets, like `[Email]` or `[Date]`
- Use only facts from the CV, and never invent experience, skills or numbers
- Between 200 and 300 words
- Start with "Dear Hiring Team," and end with "Kind regards," and the name from the CV

The first version had no rules. Its letters had placeholders like `[Email]`, Markdown stars, and extra tips after the letter. The rules fixed all three.

## How to run

You need [Python 3](https://www.python.org/downloads/), [Node.js](https://nodejs.org/), and access to the Claude API from the [Claude Console](https://platform.claude.com/).

**1. The back end**

```bash
git clone https://github.com/motazh6299/ai-engineering-projects.git
cd ai-engineering-projects/cover-letter-writer/backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

To sign in, run `ant auth login` (the Anthropic CLI), or create a file called `.env` in the `backend` folder with your API key:

```text
ANTHROPIC_API_KEY=your-key-here
```

Then start the API:

```bash
uvicorn main:app --reload
```

The API runs at http://127.0.0.1:8000. You can try it in your browser at http://127.0.0.1:8000/docs.

**2. The front end** (in a second terminal)

```bash
cd ai-engineering-projects/cover-letter-writer/frontend
npm install
npm run dev
```

Open http://localhost:5173, paste a CV and a job post, and click **Write my cover letter**.

On Windows, create the environment with `py -m venv .venv`, then switch it on with `source .venv/Scripts/activate` (Git Bash) or `.venv\Scripts\Activate.ps1` (PowerShell).

## What I learned

- Calling Claude from Python with the Anthropic SDK, and reading the text blocks in its answer
- Writing a system prompt with a role and exact rules, and checking the output against them
- Building an API with FastAPI: a `POST` endpoint, a JSON body described with Pydantic, and the automatic docs at `/docs`
- Keeping the API key and the prompt on the server, never in the browser
- Connecting a React front end to a Python back end, and fixing the CORS error that the browser shows first
- Using a virtual environment and `requirements.txt`
