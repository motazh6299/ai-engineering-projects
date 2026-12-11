import anthropic
from dotenv import load_dotenv
from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

load_dotenv()
client = anthropic.Anthropic()

SYSTEM_PROMPT = """You are an expert career coach who writes cover letters.

Rules:
- Write only the letter. No notes or tips before or after it.
- Plain text only. No Markdown, so no ** and no #.
- No placeholders in brackets, like [Email] or [Date].
- Use only facts from the CV. Never invent experience, skills or numbers.
- Between 200 and 300 words.
- Start with "Dear Hiring Team," and end with "Kind regards," and the name from the CV."""

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
)


class LetterRequest(BaseModel):
    cv: str
    job_post: str


@app.post("/cover-letter")
def write_cover_letter(body: LetterRequest):
    print("(Python got a CV and a job post...)")
    prompt = f"""Write a cover letter for this job.

My CV:
{body.cv}

The job post:
{body.job_post}"""

    response = client.beta.messages.create(
        model="claude-opus-5-5",
        max_tokens=16000,
        betas=["server-side-fallback-2026-07-01"],
        fallbacks="default",
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": prompt}],
    )

    letter = ""

    for block in response.content:
        if block.type == "text":
            letter += block.text

    return {"cover_letter": letter}
