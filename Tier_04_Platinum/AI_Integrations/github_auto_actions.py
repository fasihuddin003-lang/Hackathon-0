import requests

class GitHubAutoActions:
    def __init__(self, token, repo_owner, repo_name):
        self.headers = {"Authorization": f"token {token}"}
        self.base_url = f"https://api.github.com/repos/{repo_owner}/{repo_name}"

    def auto_comment_on_issue(self, issue_number, comment):
        url = f"{self.base_url}/issues/{issue_number}/comments"
        response = requests.post(url, headers=self.headers, json={"body": comment})
        return response.status_code == 201

    def auto_merge_pr(self, pr_number):
        url = f"{self.base_url}/pulls/{pr_number}/merge"
        response = requests.put(url, headers=self.headers)
        return response.status_code == 200
