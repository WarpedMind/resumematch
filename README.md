# ResumeMatch

A simple CLI tool that uses the Claude API to compare your resume against a
job description, giving you a match score, missing keywords, and suggested
bullet point rewrites.

## Status

🚧 MVP - work in progress. Current version supports plain-text resumes and
job descriptions pasted as text or provided as a file.

## Features

- [x] Match score (0-100)
- [x] List of missing keywords from the job description
- [x] 3-5 suggested bullet point rewrites
- [ ] .docx resume support
- [ ] Scrape job description from a URL
- [ ] Save dated output to a results file

## Setup

1. Clone this repo and `cd` into it.
2. Create a virtual environment and install dependencies:

   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. Set your Anthropic API key as an environment variable. Copy `.env.example`
   to `.env` and fill in your key (the `.env` file is gitignored and will
   never be committed), or export it directly in your shell:

   ```bash
   export ANTHROPIC_API_KEY="your-key-here"
   ```

   > **Note:** This script currently reads `ANTHROPIC_API_KEY` directly from
   > the environment. If you use a `.env` file, load it first with a tool
   > like [`python-dotenv`](https://pypi.org/project/python-dotenv/) or
   > `export $(cat .env | xargs)` before running the script.

## Usage

Compare a resume file against a job description in another file:

```bash
python resumematch.py --resume resume.txt --job-desc job.txt
```

Or paste the job description directly:

```bash
python resumematch.py --resume resume.txt --job-text "Paste job description here..."
```

## Example Output

```
============================================================
RESUMEMATCH ANALYSIS
============================================================
MATCH SCORE: 72

MISSING KEYWORDS:
- Kubernetes
- CI/CD pipelines
- Stakeholder management

SUGGESTED BULLET REWRITES:
1. ...
2. ...
3. ...
============================================================
```

## Roadmap

- .docx parsing via `python-docx`
- Job description scraping from a URL via `requests` + `beautifulsoup4`
- Save results to a dated `.txt` file in a `results/` folder
- Optional JSON output for programmatic use

## License

MIT
