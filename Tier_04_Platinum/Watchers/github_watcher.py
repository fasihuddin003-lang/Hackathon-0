import requests
import time
import os
from datetime import datetime

class GitHubWatcher:
    def __init__(self, repo_owner, repo_name, token=None, poll_interval=60):
        self.repo_owner = repo_owner
        self.repo_name = repo_name
        self.token = token or os.getenv("GITHUB_TOKEN")
        self.headers = {"Authorization": f"token {self.token}"} if self.token else {}
        self.poll_interval = poll_interval
        self.last_commit_sha = None
        self.last_issue_id = None

    def fetch_latest_commit(self):
        url = f"https://api.github.com/repos/{self.repo_owner}/{self.repo_name}/commits"
        response = requests.get(url, headers=self.headers)
        response.raise_for_status()
        commit = response.json()[0]
        return commit["sha"], commit["commit"]["message"], commit["commit"]["author"]["date"]

    def fetch_latest_issue(self):
        url = f"https://api.github.com/repos/{self.repo_owner}/{self.repo_name}/issues?state=open&sort=created&direction=desc"
        response = requests.get(url, headers=self.headers)
        response.raise_for_status()
        issues = response.json()
        if not issues:
            return None
        latest = issues[0]
        return latest["id"], latest["title"], latest["created_at"]

    def watch(self):
        print(f"Starting GitHub watcher for {self.repo_owner}/{self.repo_name}...")
        while True:
            try:
                commit_sha, commit_msg, commit_date = self.fetch_latest_commit()
                if self.last_commit_sha != commit_sha:
                    print(f"[NEW COMMIT] {commit_date} - {commit_msg} ({commit_sha})")
                    self.last_commit_sha = commit_sha

                issue = self.fetch_latest_issue()
                if issue:
                    issue_id, issue_title, issue_date = issue
                    if self.last_issue_id != issue_id:
                        print(f"[NEW ISSUE] {issue_date} - {issue_title} (ID: {issue_id})")
                        self.last_issue_id = issue_id

                time.sleep(self.poll_interval)
            except requests.RequestException as e:
                print(f"Error fetching GitHub data: {e}")
                time.sleep(self.poll_interval)
            except KeyboardInterrupt:
                print("Stopping GitHub watcher...")
                break

if __name__ == "__main__":
    watcher = GitHubWatcher(repo_owner="your-username", repo_name="your-repo")
    watcher.watch()
