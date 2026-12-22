# Agent Instructions



## Project goal



Build a small Python command-line tool that accepts a webpage URL

and prints its title, unique absolute HTTP/HTTPS links, and link count.



## Development tools



- Use Python 3.12 and uv.

- Use requests for HTTP requests.

- Use beautifulsoup4 for HTML parsing.

- Manage dependencies through uv and retain uv.lock.

- Use pytest, pytest-cov, Ruff, and pre-commit in later stages.



## Code organization and style



- Store package code in src/web_info_extractor/.

- Store automated tests in tests/.

- Separate HTML parsing from HTTP requests.

- Provide a parsing function and a class for fetching and extraction.

- Use clear names, small functions, and four-space indentation.

- Keep core business code within 150 nonblank, noncomment lines.



## Functional requirements



- Return an empty string when the title is missing.

- Convert relative links to absolute URLs.

- Keep only valid HTTP and HTTPS links.

- Remove duplicates while preserving first appearance order.

- Handle pages without valid links.

- Set a request timeout and handle HTTP request failures.

- Provide a simple command-line entry point.



## Agent workflow



- Read these instructions before modifying code.

- Work only on the current development stage.

- Explain changes and commands for human review.

- Do not claim a command or test passed unless it was actually run.

- Do not fabricate terminal output, evidence, or Git history.

- Do not commit secrets, virtual environments, or generated caches.

- Automated tests must mock HTTP requests rather than use live websites.

- Do not exclude business code merely to increase test coverage.

- Let the student review changes and create each milestone commit.

