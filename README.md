# Test Forge

A Python API testing project in progress. Test Forge sends HTTP requests, compares response status codes with expected values, and reports passing, failing, and request-error results.

## Current features

- Configurable test name, URL, HTTP method, expected status, and optional JSON body.
- Five-second Requests timeout and handling for timeouts, connection failures, missing URL schemes, and invalid URLs.
- Result dictionaries containing status codes, response time, and error details.
- A console report with totals for passed, failed, and errored cases.

## Setup

Install Python 3 and Git, then clone your repository using its GitHub URL:

```bash
git clone <repository-url>
cd Test-Forge
python -m venv .venv
```

Activate the environment:

- Windows PowerShell: `.\.venv\Scripts\Activate.ps1`
- macOS/Linux: `source .venv/bin/activate`

Install dependencies and run the sample tests:

```bash
python -m pip install -r requirements.txt
python main.py
```

The examples use JSONPlaceholder, a public test API, and need an internet connection. Its POST requests simulate creation; they do not permanently add data. Two examples intentionally report FAILED and ERROR to demonstrate the runner. Response time is the Requests elapsed time through receipt of response headers, not a full body download measurement. Other request errors may still propagate.

## Customize tests

Edit `main.py` to create `TestCase` objects and add them to the `tests` list. Each case specifies a URL, method, and expected status; use `body` for optional JSON data. Run requests only against systems you are authorized to test.

## Work from another computer

Clone once and run the setup above. Before a new coding session, run `git pull`. When ready to save changes, use `git status`, `git add`, `git commit`, and `git push`. Never commit credentials or your `.venv` folder.

## Planned improvements

Automated unit tests, cleaner separation of execution and reporting, additional assertions, and saved run history. These are ideas, not current features.
