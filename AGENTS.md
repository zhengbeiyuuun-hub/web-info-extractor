# Agent Instructions

Read this file before editing. Work only on the current development stage.
Check Git status first and preserve the student's existing changes.

## Project layout

The CLI accepts a webpage URL and prints the title, unique link count and
one absolute HTTP or HTTPS link per line.

```text
.
├── AGENTS.md                     Agent workflow and quality requirements
├── README.md                     User setup and CLI usage
├── .python-version               Python version for local development
├── pyproject.toml                Dependencies, build, CLI entry point and Ruff rules
├── uv.lock                       Resolved dependency versions
├── .pre-commit-config.yaml       Local Ruff hooks
├── .gitignore                    Local environments, caches and generated reports
├── src/web_info_extractor/
│   ├── __init__.py               main(), CLI arguments, output and exit codes
│   └── extractor.py              PageInfo, parse_html(), URL checks and WebInfoExtractor
└── tests/
    ├── test_parser.py            Titles, link resolution, filtering and order
    └── test_requests_and_cli.py  Mocked requests, redirects, errors and CLI behavior
```

## Environment and commands

Use Python 3.12 and run commands from the project root. Manage dependencies
with uv. Use `uv add` for runtime packages and `uv add --dev` for development
tools. Retain `uv.lock` and review dependency changes with `pyproject.toml`.

Restore locked dependencies and install the Git hooks once per checkout.

```powershell
uv sync --locked
uv run pre-commit install
```

For a manual run with network access, use a full URL.

```powershell
uv run web-info-extractor https://example.com/
```

## Implementation

- Keep package code in `src/web_info_extractor/`. Use clear names, small
  functions and four-space indentation. Keep core business code within
  150 lines in total, excluding blank lines and comment-only lines.
- Keep HTTP requests separate from parsing. Use `requests` in
  `WebInfoExtractor.extract()` with a configurable timeout (default 10 seconds).
  Call `raise_for_status()` and preserve the original exception when reporting
  request failures. The CLI writes failures to stderr and exits with code 1.
- Use BeautifulSoup from `beautifulsoup4` in `parse_html()`. Return an empty
  string for a missing or empty title. Resolve relative anchor links against
  the final `response.url` after redirects.
- Skip empty hrefs, non-HTTP(S) URLs and invalid hosts or ports. Deduplicate
  complete absolute URLs in first-seen order. Return an empty list and count
  zero when no valid links remain.

## Tests and coverage

Keep pytest tests in `tests/`. Use fixed HTML for parsing tests. Mock all HTTP
requests, including those made through the CLI, with `monkeypatch`, `Mock` or
fake responses. Automated tests must never depend on live websites. Assert
specific results, request arguments, error behavior and CLI output.

Run the full suite with pytest-cov after code changes.

```powershell
uv run pytest --cov=web_info_extractor --cov-branch --cov-report=term-missing
```

| Metric | Required | Current baseline |
| --- | ---: | ---: |
| Statement coverage | 100% | 100% (69/69) |
| Branch coverage | At least 50% | 100% (16/16) |

Evaluate both metrics separately. The combined `Cover` column alone cannot
verify either threshold. For exact counts, append `--cov-report=json:coverage.json`
and use `covered_lines / num_statements` and `covered_branches / num_branches`
from `totals`. Investigate regressions and report uncovered lines and branches.
Never inflate coverage by excluding business code, deleting tests or weakening
assertions.

## Quality checks and handoff

After each code change, run relevant tests, the coverage suite above and
the checks below. Review the diff before handing changes to the student.

```powershell
uv run ruff check .
uv run ruff format --check .
uv run pre-commit run --all-files
git diff --check
git status --short
```

Follow the Ruff settings in `pyproject.toml` (Python 3.12, 88 columns, double
quotes, spaces and lint groups E, F, I, B, UP). The two local pre-commit hooks
use the locked Ruff version to check lint and formatting on Python files.
Run pytest separately. Fix problems and rerun affected checks without
lowering standards.

Explain changes, commands actually run, results and unresolved issues.
Never fabricate terminal output, test evidence or Git history. Keep secrets,
virtual environments, caches and coverage artifacts out of version control.
Leave staging, milestone commits and pushes to the student after human review.
