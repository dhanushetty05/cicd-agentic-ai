"""
Commit Agent
============
Simplified version - Just logs fixes, no actual commits.
"""

import os


class CommitAgent:
    """Logs fixed files without git commits."""

    def __init__(self, repo_path: str):
        self.repo_path = repo_path
        self.commit_log = []

    def commit(self, message: str) -> bool:
        """Log the fix message without actual git commit."""
        try:
            self.commit_log.append(message)
            print(f"[Fix Applied] {message}")
            return True
        except Exception as e:
            print(f"[Fix] Exception: {e}")
            return False
    
    def get_commit_log(self) -> list:
        """Return all logged fixes."""
        return self.commit_log
