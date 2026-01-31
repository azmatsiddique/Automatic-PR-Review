# 🤖 Automatic PR Reviewer & Analyzer

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.8%2B-blue.svg)
![Gemini AI](https://img.shields.io/badge/AI-Powered%20by%20Gemini-orange)

An intelligent, AI-driven tool that automatically analyzes GitHub Pull Requests, provides insightful code reviews, and instantly alerts your team on Slack if critical issues are detected.

---

## 🚀 Features

*   **🧠 deeply Smart Analysis**: Uses Google's **Gemini AI** to understand code context, logic, and security implications.
*   **⚡ Automated Reviews**: Posts constructive, formatted comments directly on your GitHub PRs.
*   **🛡️ Critical Issue Detection**: specifically looks for:
    *   Security Vulnerabilities (SQLi, XSS, Hardcoded Secrets)
    *   Performance Bottlenecks
    *   Logic Errors & Race Conditions
    *   Code Quality Issues
*   **🔔 Slack Integration**: Sends real-time alerts to your Slack channel ONLY when major issues are found, reducing noise.
*   **🔄 Smart Skipping**: Automatically detects if a PR has already been reviewed to avoid duplicate comments.

---

## 🛠️ Architecture

The tool is built with a modular design for easy extensibility:

```mermaid
graph LR
    A[GitHub PR] --> B(GitHub Client)
    B --> C{Main Logic}
    C --> D[Gemini AI Client]
    D -- Analysis --> C
    C -- Code Review --> B
    C -- Critical Alert --> E[Slack Client]
```

## 📦 Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/azmatsiddique/Automatic-PR-Review.git
    cd Automatic-PR-Review
    ```

2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Configure Environment:**
    Copy the example environment file and add your keys:
    ```bash
    cp .env.example .env
    ```
    
    Update `.env` with your credentials:
    *   `GEMINI_API_KEY`: [Get it here](https://aistudio.google.com/)
    *   `GITHUB_TOKEN`: GitHub Personal Access Token
    *   `SLACK_WEBHOOK_URL`: Slack Incoming Webhook URL

## 🚦 Usage

### Analyze a Specific Repo
Run the tool against any public (or private, with token) repository. It will scan all **OPEN** Pull Requests.

```bash
python main.py owner/repository-name
```
*Example:* `python main.py azmatsiddique/Automatic-PR-Review`

### Dry Run Mode
Test the analysis without posting comments or sending alerts. Perfect for testing.

```bash
python main.py owner/repository-name --dry-run
```

## 📂 Project Structure

*   `src/gemini_client.py`: Handles interaction with Google Gemini API.
*   `src/github_client.py`: Manages GitHub API calls (fetching diffs, posting comments).
*   `src/slack_client.py`: Sends notifications to Slack.
*   `main.py`: The entry point and orchestrator.

## 🤝 Contributing

Contributions are welcome! Please open an issue or submit a Pull Request.

1.  Fork the Project
2.  Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3.  Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4.  Push to the Branch (`git push origin feature/AmazingFeature`)
5.  Open a Pull Request

## 📄 License

Distributed under the MIT License. See `LICENSE` for more information.
