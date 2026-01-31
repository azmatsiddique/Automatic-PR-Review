import os
from github import Github
from github import Auth

class GitHubClient:
    def __init__(self, token=None, repo_name=None):
        self.token = token or os.getenv("GITHUB_TOKEN")
        if not self.token:
            raise ValueError("GITHUB_TOKEN is not set")
        
        self.github = Github(auth=Auth.Token(self.token))
        if repo_name:
            self.repo = self.github.get_repo(repo_name)
        else:
            self.repo = None

    def get_pr_diff(self, pr_number):
        """
        Fetches the diff of a Pull Request.
        """
        if not self.repo:
            raise ValueError("Repository not set")
        
        pr = self.repo.get_pull(pr_number)
        # getting the diff via requests or using the files
        diff_str = ""
        for file in pr.get_files():
            diff_str += f"\n--- File: {file.filename} ---\n"
            if file.patch:
                 diff_str += file.patch
            else:
                 diff_str += "(Binary file or large change not shown)\n"
        
        return diff_str
    
    def post_comment(self, pr_number, body):
        """
        Posts a general comment on the PR.
        """
        if not self.repo:
            raise ValueError("Repository not set")
        
        pr = self.repo.get_pull(pr_number)
        pr.create_issue_comment(body)

    def set_repo(self, repo_name):
        self.repo = self.github.get_repo(repo_name)

    def get_open_prs(self):
        """
        Returns a paginated list of open Pull Requests.
        """
        if not self.repo:
            raise ValueError("Repository not set")
        return self.repo.get_pulls(state='open', sort='created', direction='desc')

    def has_bot_commented(self, pr_number, bot_signature="## 🤖 AI Code Review"):
        """
        Checks if the bot has already commented on this PR to avoid duplicates.
        """
        if not self.repo:
            raise ValueError("Repository not set")
        
        pr = self.repo.get_pull(pr_number)
        # Check issue comments (general comments)
        for comment in pr.get_issue_comments():
            if bot_signature in comment.body:
                return True
        return False
