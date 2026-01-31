# Installation & Setup Guide

## Prerequisites

Before running the tool, ensure you have:
*   **Python 3.8** or higher installed.
*   A **GitHub Account**.
*   A **Google Cloud Account** (for Gemini) or access to Google AI Studio.

## Step 1: Clone the Repository

```bash
git clone https://github.com/azmatsiddique/Automatic-PR-Review.git
cd Automatic-PR-Review
```

## Step 2: Install Dependencies

It is recommended to use a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

Install the required packages:
```bash
pip install -r requirements.txt
```

## Step 3: API Key Configuration

You need to set up three key environment variables in a `.env` file.

### 1. Google Gemini API Key
*   Go to [Google AI Studio](https://aistudio.google.com/).
*   Click **"Get API key"**.
*   Create a new key (it's free for reasonable usage).
*   Add to `.env`: `GEMINI_API_KEY=your_key_here`

### 2. GitHub Personal Access Token
*   Go to GitHub Settings -> **Developer settings** -> **Personal access tokens** -> **Tokens (classic)**.
*   Generate a new token.
*   **Scopes needed**: `repo` (Full control of private repositories) or `public_repo` (for public ones).
*   Add to `.env`: `GITHUB_TOKEN=ghp_your_token_here`

### 3. Slack Webhook (Optional)
*   Go to [Slack API: Incoming Webhooks](https://api.slack.com/messaging/webhooks).
*   Create a new App or select an existing one.
*   Enable **Incoming Webhooks**.
*   Click **"Add New Webhook to Workspace"** and select the channel (e.g., `#dev-alerts`).
*   Copy the URL.
*   Add to `.env`: `SLACK_WEBHOOK_URL=https://hooks.slack.com/...`

## Step 4: Run the Tool

```bash
# General Usage
python main.py owner/repo_name

# Dry Run (No comments posted)
python main.py owner/repo_name --dry-run
```
