"""
Git Helper Utilities
====================
Simplified version - Clone only, no push operations.
"""

import os
import subprocess
from typing import Optional


def clone_repo(repo_url: str, work_dir: str, branch_name: str = "main") -> str:
    """
    Clone the repository into work_dir.
    Returns the path to the cloned repo.
    No branch creation or push operations.
    """
    repo_path = os.path.join(work_dir, "repo")

    # Clone (shallow for speed)
    result = subprocess.run(
        ["git", "clone", "--depth=1", repo_url, repo_path],
        capture_output=True, text=True, timeout=120
    )
    if result.returncode != 0:
        raise RuntimeError(f"git clone failed: {result.stderr}")

    print(f"[Git] Cloned to {repo_path}")
    return repo_path


def push_branch(repo_path: str, branch_name: str, repo_url: str = "") -> bool:
    """
    Disabled - No push operations.
    Returns True to maintain compatibility.
    """
    print(f"[Git] Push disabled - fixes saved locally in {repo_path}")
    return True


def get_current_commit(repo_path: str) -> Optional[str]:
    """Return the current HEAD commit SHA."""
    try:
        result = subprocess.run(
            ["git", "rev-parse", "HEAD"],
            cwd=repo_path, capture_output=True, text=True, timeout=5
        )
        return result.stdout.strip() if result.returncode == 0 else None
    except:
        return None
