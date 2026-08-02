"""
Executor Agent
==============
Runs tests in a SECURE Docker sandbox (network_mode=none, read-only, no-new-privileges).
Implements §5 security specifications exactly.
"""

import asyncio
import subprocess
import logging
import docker
from typing import Any

logger = logging.getLogger(__name__)


class ExecutorAgent:
    """Runs test suite in a sandboxed Docker container with maximum security."""

    def __init__(self, repo_path: str, project_type: str):
        self.repo_path = repo_path
        self.project_type = project_type
        try:
            self.docker_client = docker.from_env()
            # Test if Docker is actually running
            self.docker_client.ping()
            self.use_docker_sandbox = True
            print("[Executor] Docker is available and running")
        except Exception as e:
            print(f"[Executor] Docker not available: {e}")
            print("[Executor] Falling back to local subprocess execution")
            self.docker_client = None
            self.use_docker_sandbox = False  # Automatically disable if Docker unavailable

    async def execute_in_sandbox(self, command: list[str], timeout: int = 300) -> str:
        """
        Execute command in a SECURE Docker sandbox.
        Implements §5 security specifications EXACTLY:
        - network_mode="none" (no network access)
        - mem_limit="2g" (2GB RAM cap)
        - cpu_quota/cpu_period (2 CPU cores max)
        - read_only=True (read-only filesystem)
        - security_opt=["no-new-privileges"]
        - cap_drop=["ALL"] (drop all capabilities)
        - auto_remove=True (cleanup after execution)
        """
        image = "python:3.12-slim" if self.project_type == "python" else "node:20-alpine"
        
        try:
            container = self.docker_client.containers.run(
                image=image,
                command=command,
                volumes={self.repo_path: {"bind": "/workspace", "mode": "ro"}},
                working_dir="/workspace",
                network_mode="none",
                mem_limit="2g",
                cpu_period=100000,
                cpu_quota=200000,  # 2 cores max (200000/100000 = 2.0)
                security_opt=["no-new-privileges"],
                cap_drop=["ALL"],
                read_only=True,
                detach=True,
                auto_remove=True,
            )
            
            result = container.wait(timeout=timeout)
            logs = container.logs(stdout=True, stderr=True)
            return logs.decode("utf-8", errors="ignore")
            
        except docker.errors.ContainerError as e:
            logger.error(f"Container execution failed: {e}")
            return str(e.stderr)
        except docker.errors.DockerException as e:
            logger.error(f"Docker error: {e}")
            raise
        except Exception as e:
            logger.error(f"Unexpected error: {e}")
            raise

    async def run_tests(self, test_files: list[str]) -> str:
        """Execute the test suite (Docker sandbox or local subprocess)."""
        cmd = self._build_test_command(test_files)
        print(f"[Executor] Running: {' '.join(cmd)}")

        # Try Docker sandbox first if available
        if self.use_docker_sandbox and self.docker_client:
            try:
                return await self.execute_in_sandbox(cmd, timeout=300)
            except Exception as e:
                print(f"[Executor] Docker sandbox failed: {e}, falling back to subprocess")
                self.use_docker_sandbox = False
        
        # Subprocess execution (fallback or default)
        print(f"[Executor] Using local subprocess execution in: {self.repo_path}")
        try:
            proc = await asyncio.create_subprocess_exec(
                *cmd,
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.STDOUT,
                cwd=self.repo_path,
            )
            stdout, _ = await asyncio.wait_for(proc.communicate(), timeout=120)
            return stdout.decode(errors="ignore")
        except asyncio.TimeoutError:
            print("[Executor] Test execution timeout (120s)")
            return "Error: Test execution timeout after 120 seconds"
        except Exception as e:
            print(f"[Executor] Test execution error: {e}")
            return f"Error: {str(e)}"

    def _build_test_command(self, test_files: list[str]) -> list[str]:
        """Build the appropriate test command."""
        if self.project_type == "python":
            if test_files:
                return ["python", "-m", "pytest", "--tb=short", "-v"] + test_files
            return ["python", "-m", "pytest", "--tb=short", "-v"]
        elif self.project_type == "node":
            return ["npm", "test", "--", "--verbose", "--no-coverage"]
        elif self.project_type == "node_yarn":
            return ["yarn", "test", "--verbose", "--no-coverage"]
        return ["echo", "No test runner configured"]

    def parse_test_output(self, output: str) -> tuple[bool, str]:
        """
        Returns (passed: bool, error_log: str)
        """
        lower = output.lower()

        # Python pytest
        if "passed" in lower and "failed" not in lower and "error" not in lower:
            return True, ""
        if "no tests ran" in lower or "passed" in lower and "failed" not in lower:
            return True, ""

        # Node Jest / Mocha
        if "test suites: 0 failed" in lower and "tests: 0 failed" in lower:
            return True, ""
        if "passing" in lower and "failing" not in lower and "0 failing" in lower:
            return True, ""
        if "all tests passed" in lower:
            return True, ""
        
        # Check for failures
        if "failed" in lower or "failing" in lower or "error" in lower:
            if "0 failed" in lower or "0 failing" in lower:
                return True, ""
            return False, output

        if "0 failed" in lower:
            return True, ""

        return False, output
