#!/usr/bin/env python3
"""
ResumeMatch - CLI tool that compares your resume against a job description
using the Claude API, and reports a match score, missing keywords, and
suggested bullet point rewrites.

MVP usage:
    python resumematch.py --resume my_resume.txt --job-desc job.txt

You can also paste the job description directly:
    python resumematch.py --resume my_resume.txt --job-text "Paste JD here..."
"""

import argparse
import os
import sys

from anthropic import Anthropic

# The model to use for analysis. Sonnet is a good balance of quality and cost.
MODEL_NAME = "claude-sonnet-4-6"


def read_text_file(path: str) -> str:
    """Read a plain-text file and return its contents as a string."""
    if not os.path.isfile(path):
        print(f"Error: file not found: {path}", file=sys.stderr)
        sys.exit(1)

    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def build_prompt(resume_text: str, job_text: str) -> str:
    """
    Construct the prompt sent to Claude. We ask for a specific output
    format so the response is easy to read and (later) easy to parse.
    """
    return f"""You are a career coach helping a job applicant tailor their resume.

Below are two documents: the applicant's current RESUME and a JOB DESCRIPTION
for a role they want to apply to.

Analyze how well the resume matches the job description and respond using
EXACTLY this structure:

MATCH SCORE: <a single number from 0-100>

MISSING KEYWORDS:
- <important keyword/skill from the job description that is missing or
  underrepresented in the resume>
- <...repeat as needed>

SUGGESTED BULLET REWRITES:
1. <an existing resume bullet, rewritten to better match the job description,
   using stronger language and/or keywords from the job posting>
2. <...>
(provide 3-5 total)

Be specific and base your suggestions only on real experience already present
in the resume - do not invent qualifications the applicant doesn't have.

---RESUME---
{resume_text}

---JOB DESCRIPTION---
{job_text}
"""


def get_analysis(resume_text: str, job_text: str) -> str:
    """Send the prompt to Claude and return the text of its response."""
    # The SDK reads the API key from the ANTHROPIC_API_KEY environment
    # variable automatically, so we don't need to pass it explicitly.
    client = Anthropic()

    prompt = build_prompt(resume_text, job_text)

    response = client.messages.create(
        model=MODEL_NAME,
        max_tokens=1500,
        messages=[{"role": "user", "content": prompt}],
    )

    # response.content is a list of content blocks; for a simple text
    # reply there is just one block of type "text".
    return response.content[0].text


def main():
    parser = argparse.ArgumentParser(
        description="Compare your resume to a job description using Claude."
    )
    parser.add_argument(
        "--resume",
        required=True,
        help="Path to a plain-text (.txt) resume file.",
    )

    # Job description can come from a file OR be pasted directly as text.
    job_group = parser.add_mutually_exclusive_group(required=True)
    job_group.add_argument(
        "--job-desc",
        help="Path to a plain-text file containing the job description.",
    )
    job_group.add_argument(
        "--job-text",
        help="The job description text, pasted directly on the command line.",
    )

    args = parser.parse_args()

    if not os.environ.get("ANTHROPIC_API_KEY"):
        print(
            "Error: ANTHROPIC_API_KEY environment variable is not set.",
            file=sys.stderr,
        )
        sys.exit(1)

    resume_text = read_text_file(args.resume)

    if args.job_desc:
        job_text = read_text_file(args.job_desc)
    else:
        job_text = args.job_text

    print("Analyzing resume against job description... (this may take a few seconds)\n")

    analysis = get_analysis(resume_text, job_text)

    print("=" * 60)
    print("RESUMEMATCH ANALYSIS")
    print("=" * 60)
    print(analysis)
    print("=" * 60)


if __name__ == "__main__":
    main()
