"""
Fix Generator Agent
===================
Uses Google Gemini AI or OpenAI GPT-4 to generate minimal code fixes.
Falls back to rule-based fixes when LLM is unavailable.
"""

import os
import re
import ast
import textwrap
from typing import Any, Optional

# Try Google Gemini first (FREE!)
try:
    import google.genai as genai
    from google.genai import types
    GEMINI_AVAILABLE = True
    GEMINI_API_KEY = os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY")
    if GEMINI_AVAILABLE and GEMINI_API_KEY:
        genai.configure(api_key=GEMINI_API_KEY)
        print("[FixGen] Using Google Gemini ✓")
except ImportError:
    # Fallback to old package
    try:
        import google.generativeai as genai
        GEMINI_AVAILABLE = True
        GEMINI_API_KEY = os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY")
        if GEMINI_AVAILABLE and GEMINI_API_KEY:
            genai.configure(api_key=GEMINI_API_KEY)
            print("[FixGen] Using Google Gemini (legacy) ✓")
    except ImportError:
        GEMINI_AVAILABLE = False
        print("[FixGen] Google Gemini not available")

# Try OpenAI as fallback
try:
    from openai import AsyncOpenAI
    OPENAI_AVAILABLE = True
except ImportError:
    OPENAI_AVAILABLE = False


class FixGeneratorAgent:
    """Generates minimal diffs to fix a classified bug."""

    def __init__(self):
        self.gemini_model = None
        self.openai_client = None
        
        # Priority: Gemini (free) > OpenAI (paid)
        if GEMINI_AVAILABLE and GEMINI_API_KEY:
            try:
                self.gemini_model = genai.GenerativeModel('gemini-pro')
                print("[FixGen] Gemini model initialized")
            except Exception as e:
                print(f"[FixGen] Gemini init failed: {e}")
        
        if OPENAI_AVAILABLE and os.getenv("OPENAI_API_KEY"):
            self.openai_client = AsyncOpenAI(api_key=os.getenv("OPENAI_API_KEY"))
            print("[FixGen] OpenAI client initialized")

    async def generate_fix(
        self, failure: dict[str, Any], bug_type: str, repo_path: str
    ) -> Optional[dict[str, Any]]:
        """Generate a fix for the given failure."""
        file_path = failure.get("file", "")
        line_num = failure.get("line", 0)
        error_context = failure.get("error_context", "")

        # Try to read the actual file
        full_path = os.path.join(repo_path, file_path)
        if not os.path.exists(full_path):
            full_path = self._find_file(repo_path, file_path)
            if not full_path:
                return None

        with open(full_path, "r", errors="ignore") as f:
            content = f.read()

        # Try Gemini first (free), then OpenAI, then rule-based
        fixed = None
        
        if self.gemini_model:
            fixed = await self._gemini_fix(content, error_context, bug_type, line_num)
        elif self.openai_client:
            fixed = await self._openai_fix(content, error_context, bug_type, line_num)
        
        if fixed and fixed != content:
            return {
                "file": file_path,
                "full_path": full_path,
                "line": line_num,
                "original_content": content,
                "fixed_content": fixed,
            }

        # Rule-based fallback
        fixed = self._rule_based_fix(content, bug_type, line_num, error_context)
        if fixed and fixed != content:
            return {
                "file": file_path,
                "full_path": full_path,
                "line": line_num,
                "original_content": content,
                "fixed_content": fixed,
            }

        return None

    async def _gemini_fix(
        self, content: str, error_context: str, bug_type: str, line_num: int
    ) -> Optional[str]:
        """Use Google Gemini to generate a minimal fix."""
        prompt = f"""You are an expert code repair agent. Fix the following {bug_type} bug.

ERROR CONTEXT:
{error_context}

FILE CONTENT (around line {line_num}):
{content[:3000]}

Return ONLY the complete fixed file content. No explanations. No markdown code blocks.
The fix should be minimal - change only what's necessary to fix the {bug_type} error."""

        try:
            response = self.gemini_model.generate_content(prompt)
            return response.text.strip()
        except Exception as e:
            print(f"[Gemini] Error: {e}")
            return None

    async def _openai_fix(
        self, content: str, error_context: str, bug_type: str, line_num: int
    ) -> Optional[str]:
        """Use OpenAI GPT-4 to generate a minimal fix."""
        prompt = f"""You are an expert code repair agent. Fix the following {bug_type} bug.

ERROR CONTEXT:
{error_context}

FILE CONTENT (around line {line_num}):
{content[:3000]}

Return ONLY the complete fixed file content. No explanations. No markdown code blocks.
The fix should be minimal - change only what's necessary to fix the {bug_type} error."""

        try:
            response = await self.openai_client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.1,
                max_tokens=4000,
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            print(f"[OpenAI] Error: {e}")
            return None

    def _rule_based_fix(
        self, content: str, bug_type: str, line_num: int, error_context: str
    ) -> Optional[str]:
        """Apply heuristic fixes based on bug type."""
        lines = content.splitlines(keepends=True)

        if bug_type == "INDENTATION" and 0 < line_num <= len(lines):
            # Auto-fix indentation using 4 spaces
            fixed_lines = []
            for line in lines:
                if line.startswith("\t"):
                    line = line.replace("\t", "    ")
                fixed_lines.append(line)
            return "".join(fixed_lines)

        if bug_type == "SYNTAX" and 0 < line_num <= len(lines):
            # Try common syntax fixes: missing colon, unclosed bracket
            target = lines[line_num - 1].rstrip()
            if re.match(r"^\s*(if|else|elif|for|while|def|class|try|except|finally|with)\b", target):
                if not target.endswith(":"):
                    lines[line_num - 1] = target + ":\n"
                    return "".join(lines)

        if bug_type == "IMPORT":
            # Add missing __init__.py or fix relative imports
            if "relative import" in error_context.lower():
                return content.replace("from .", "from ")

        if bug_type == "LINTING":
            # Remove trailing whitespace
            fixed = "\n".join(line.rstrip() for line in content.splitlines())
            if fixed != content.rstrip():
                return fixed + "\n"

        return None

    def apply_fix(self, fix: dict[str, Any], repo_path: str) -> bool:
        """Write the fixed content to disk."""
        try:
            with open(fix["full_path"], "w") as f:
                f.write(fix["fixed_content"])
            return True
        except Exception as e:
            print(f"[FixGen] Failed to apply fix: {e}")
            return False

    def _find_file(self, repo_path: str, file_path: str) -> Optional[str]:
        """Search for a file by name in the repo."""
        filename = os.path.basename(file_path)
        for root, _, files in os.walk(repo_path):
            if filename in files:
                return os.path.join(root, filename)
        return None
