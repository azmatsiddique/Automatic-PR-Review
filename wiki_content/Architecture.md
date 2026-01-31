# System Architecture

The Automatic PR Reviewer operates as a pipeline:

`GitHub API` -> `Diff Extraction` -> `Gemini Analysis` -> `Review Logic` -> `Action (Comment/Alert)`

## 1. Diff Extraction (`src/github_client.py`)
The tool fetches the "diff" of a Pull Request.
*   **Limitation Handling**: If a diff is massive, the tools truncates it (currently ~30k characters) to fit within the AI's context window and ensure speed.
*   **Deduplication**: It checks existing comments for a signature (`## 🤖 AI Code Review`). If found, it skips the PR to prevent spamming.

## 2. Gemini Analysis (`src/gemini_client.py`)
The extracted code is sent to **Google Gemini**.
*   **Model**: Uses `gemini-1.5-flash` (or configured model) for high speed and low latency.
*   **Prompt Engineering**: The prompt forces the AI to output **JSON**. This is crucial for programmatic parsing. It asks the AI to categorize findings into "Issues", "Suggestions", or "Praise".

## 3. Review Logic (`main.py`)
The JSON response is parsed.
*   **Major Issue Flag**: The AI decides if `major_issues_found` is `true` based on security flaws or crashes.
*   **Slack Filter**: Slack alerts are **only** sent if `major_issues_found` is true. This prevents "alert fatigue" where developers ignore the bot because it talks too much about minor style nits.

## 4. Feedback Loop
*   **GitHub Comment**: A markdown table is posted to the PR.
*   **Slack Alert**: A high-priority message is sent to the configured channel with a direct link to the PR.
