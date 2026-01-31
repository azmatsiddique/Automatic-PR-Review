import os
import argparse
import re
from dotenv import load_dotenv
from src.gemini_client import GeminiClient
from src.github_client import GitHubClient
from src.slack_client import SlackClient

# Load environment variables
load_dotenv()

# Load environment variables
load_dotenv()

def parse_repo_name(input_str):
    """
    Extracts 'owner/repo' from a URL or checks if it's already in 'owner/repo' format.
    """
    if "github.com" in input_str:
        # Try to extract from URL
        parts = input_str.split("github.com/")
        if len(parts) > 1:
            return "/".join(parts[1].split("/")[:2]).replace(".git", "")
    elif "/" in input_str:
        return input_str
    
    return None

def process_pr(gh_client, gemini_client, slack_client, repo_name, pr, dry_run=False):
    """
    Analyzes a single PR.
    """
    pr_number = pr.number
    pr_title = pr.title
    pr_url = pr.html_url
    
    print(f"\n>>> Processing PR #{pr_number}: {pr_title}")

    # Check if already addressed
    if gh_client.has_bot_commented(pr_number):
        print(f"Skipping PR #{pr_number} - Already reviewed by AI.")
        return

    # 1. Get PR Diff
    try:
        print("Fetched PR metadata. Getting diff...")
        diff_text = gh_client.get_pr_diff(pr_number)
        if not diff_text.strip():
            print("PR diff is empty or invalid. Skipping.")
            return
        if len(diff_text) > 30000:
            print(f"Diff is large ({len(diff_text)} chars). Truncating for AI analysis.")
    except Exception as e:
        print(f"Error fetching PR diff: {e}")
        return

    # 2. Analyze with Gemini
    print("Sending to Gemini for analysis...")
    analysis = gemini_client.analyze_pr_diff(diff_text)
    if not analysis:
        print("Analysis failed.")
        return

    print("Analysis complete.")
    
    # Construct Review Message
    review_body = "## 🤖 AI Code Review\n\n"
    review_body += f"**Summary:** {analysis.get('summary', 'No summary provided.')}\n\n"
    
    if analysis.get('major_issues_found'):
        review_body += "### 🚨 Major Issues Detected\n"
    else:
        review_body += "### ✅ No Major Issues Detected\n"

    review_body += "\n| File | Type | Comment |\n|---|---|---|\n"
    for comment in analysis.get('comments', []):
        file_name = comment.get('file', 'N/A')
        c_type = comment.get('type', 'info')
        content = comment.get('content', '')
        # Simple markdown table row
        icon = "🔴" if c_type == "issue" else "💡" if c_type == "suggestion" else "👍"
        review_body += f"| {file_name} | {icon} {c_type} | {content} |\n"

    print("--- Review Summary ---")
    print(f"Major Issues: {analysis.get('major_issues_found')}")
    
    if dry_run:
        print("Dry run enabled. Skipping comment and alert.")
        return

    # 3. Post to GitHub
    try:
        print("Posting comment to GitHub...")
        gh_client.post_comment(pr_number, review_body)
        print("Comment posted!")
    except Exception as e:
        print(f"Error posting to GitHub: {e}")

    # 4. Slack Alert
    if analysis.get('major_issues_found', False) and analysis.get('slack_alert_needed', False):
        print("Major issues found. Sending Slack alert...")
        slack_msg = f"🚨 *Critical Issue in PR #{pr_number} ({repo_name})*\n\n"
        slack_msg += f"Title: {pr_title}\n"
        slack_msg += f"URL: {pr_url}\n\n"
        slack_msg += f"AI Note: {analysis.get('slack_message', 'Check PR immediately.')}"
        
        if slack_client.send_alert(slack_msg):
            print("Slack alert sent.")
        else:
            print("Failed to send Slack alert.")
    else:
        print("No Slack alert needed.")


def main():
    parser = argparse.ArgumentParser(description="AI PR Analyzer & Reviewer")
    parser.add_argument("repo", help="The GitHub repository (e.g., 'owner/repo' or full URL)")
    parser.add_argument("--dry-run", action="store_true", help="Run analysis but do not post comments or alerts")
    
    args = parser.parse_args()
    
    repo_name = parse_repo_name(args.repo)
    if not repo_name:
        print("Invalid repository format. Please use 'owner/repo' or a valid GitHub URL.")
        return

    print(f"Target Repository: {repo_name}")

    # Initialize Clients
    try:
        gh_client = GitHubClient(repo_name=repo_name)
        gemini_client = GeminiClient()
        slack_client = SlackClient()
    except Exception as e:
        print(f"Initialization Error: {e}")
        return

    # Fetch Open PRs
    try:
        print("Fetching open PRs...")
        open_prs = list(gh_client.get_open_prs())
        print(f"Found {len(open_prs)} open PRs.")
    except Exception as e:
        print(f"Error fetching PRs list: {e}")
        return

    # Process each PR
    for pr in open_prs:
        process_pr(gh_client, gemini_client, slack_client, repo_name, pr, dry_run=args.dry_run)

if __name__ == "__main__":
    main()
