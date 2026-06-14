"""
Autonomous CI/CD Healing Agent Controller
==========================================
Production-ready implementation following 7-phase protocol.
"""

import os
import shutil
import tempfile
import subprocess
import time
import glob
from datetime import datetime
from typing import Any

from .analyzer_agent import AnalyzerAgent
from .classifier_agent import ClassifierAgent
from .fix_generator_agent import FixGeneratorAgent
from .executor_agent import ExecutorAgent
from .commit_agent import CommitAgent
from .ci_tracker_agent import CITrackerAgent
from utils.git_helper import clone_repo
from utils.project_detector import detect_project_type, install_dependencies, discover_test_files
from utils.scoring import calculate_score


MAX_ITERATIONS = 3


class AgentController:
    def __init__(self, repo_url: str, branch_name: str, team_name: str, leader_name: str):
        self.repo_url = repo_url
        self.branch_name = branch_name
        self.team_name = team_name
        self.leader_name = leader_name
        self.work_dir: str = ""
        self.fixes: list = []
        self.timeline: list = []
        self.total_failures = 0
        self.total_fixes = 0

    async def run(self) -> dict[str, Any]:
        """Execute the 7-phase autonomous healing protocol."""
        self.work_dir = tempfile.mkdtemp(prefix="ci_healer_")
        start_time = time.time()

        try:
            # PHASE 1: Repository Ingestion
            print(f"\n{'='*60}")
            print("PHASE 1: REPOSITORY INGESTION")
            print('='*60)
            print(f"[1.1] Cloning {self.repo_url}...")
            
            try:
                repo_path = clone_repo(self.repo_url, self.work_dir, self.branch_name)
                print(f"[1.1] ✓ Cloned to: {repo_path}")
            except Exception as e:
                print(f"[1.1] ✗ Clone failed: {e}")
                raise
            
            print(f"[1.2] Detecting tech stack...")
            project_type = detect_project_type(repo_path)
            print(f"[1.2] ✓ Tech stack: {project_type}")

            # PHASE 2: Pipeline Execution
            print(f"\n{'='*60}")
            print("PHASE 2: PIPELINE EXECUTION")
            print('='*60)
            print(f"[2.1] Installing dependencies...")
            
            try:
                install_dependencies(repo_path, project_type)
                print(f"[2.1] ✓ Dependencies installed")
            except Exception as e:
                print(f"[2.1] ⚠ Warning: {e}")

            print(f"[2.2] Discovering test files...")
            test_files = discover_test_files(repo_path, project_type)
            print(f"[2.2] ✓ Found {len(test_files)} test files")
            
            if test_files:
                for tf in test_files[:5]:
                    print(f"[2.2]   - {tf}")
                if len(test_files) > 5:
                    print(f"[2.2]   ... and {len(test_files) - 5} more")

            # Initialize agents
            analyzer = AnalyzerAgent()
            classifier = ClassifierAgent()
            fix_gen = FixGeneratorAgent()
            executor = ExecutorAgent(repo_path, project_type)
            commit_agent = CommitAgent(repo_path)
            tracker = CITrackerAgent()

            # PHASE 3-6: Healing loop
            print(f"\n{'='*60}")
            print("PHASE 3-6: ANALYSIS & HEALING LOOP")
            print('='*60)
            
            if test_files:
                print(f"[Mode] Test-driven healing ({len(test_files)} test files)")
                result = await self._healing_loop(
                    repo_path, test_files, analyzer, classifier,
                    fix_gen, executor, commit_agent, tracker, start_time
                )
            else:
                print(f"[Mode] Static analysis mode (no test files)")
                result = await self._static_analysis_mode(
                    repo_path, project_type, analyzer, classifier,
                    fix_gen, commit_agent, start_time
                )

            # PHASE 7: Output
            print(f"\n{'='*60}")
            print("PHASE 7: RESULTS")
            print('='*60)
            print(f"[7.1] Status: {result['ci_status']}")
            print(f"[7.2] Failures: {result['total_failures']}")
            print(f"[7.3] Fixes: {result['total_fixes']}")
            print(f"[7.4] Iterations: {result['iterations_used']}")
            print(f"[7.5] Score: {result['score']['final_score']}")
            
            return result

        except Exception as e:
            print(f"\n{'='*60}")
            print("CRITICAL ERROR")
            print('='*60)
            print(f"[ERROR] {str(e)}")
            import traceback
            traceback.print_exc()
            return self._error_result(f"Pipeline error: {str(e)}", start_time)
        finally:
            try:
                if os.path.exists(self.work_dir):
                    shutil.rmtree(self.work_dir, ignore_errors=True)
            except:
                pass

    async def _healing_loop(self, repo_path, test_files, analyzer, classifier,
                           fix_gen, executor, commit_agent, tracker, start_time) -> dict:
        """PHASE 3-6: Analyze, fix, validate loop."""
        
        for iteration in range(1, MAX_ITERATIONS + 1):
            timestamp = datetime.utcnow().isoformat()
            print(f"\n{'='*60}")
            print(f"ITERATION {iteration}/{MAX_ITERATIONS}")
            print('='*60)

            # Run tests
            print(f"[{iteration}.1] Running tests...")
            test_output = await executor.run_tests(test_files)
            passed, error_log = executor.parse_test_output(test_output)
            print(f"[{iteration}.1] Tests passed: {passed}")

            if passed:
                print(f"[{iteration}.2] ✓ ALL TESTS PASSED!")
                self.timeline.append({"iteration": iteration, "status": "PASS", "timestamp": timestamp})
                tracker.record(iteration, "PASS")
                
                time_elapsed = time.time() - start_time
                score = calculate_score("PASSED", iteration, time_elapsed, self.total_failures, self.total_fixes)
                
                return {
                    "ci_status": "PASSED",
                    "total_failures": self.total_failures,
                    "total_fixes": self.total_fixes,
                    "iterations_used": iteration,
                    "fixes": self.fixes,
                    "timeline": self.timeline,
                    "score": score,
                    "time_elapsed": time_elapsed,
                }

            # Tests failed
            print(f"[{iteration}.2] ✗ Tests failed")
            self.timeline.append({"iteration": iteration, "status": "FAIL", "timestamp": timestamp})
            tracker.record(iteration, "FAIL")

            # PHASE 3: Analyze failures
            print(f"[{iteration}.3] Analyzing error logs...")
            failures = analyzer.analyze(error_log)
            print(f"[{iteration}.3] ✓ Identified {len(failures)} failures")
            
            self.total_failures = max(self.total_failures, len(failures))

            if not failures:
                print(f"[{iteration}.3] ✗ Could not parse failures")
                break

            # PHASE 4-5: Classify and fix
            print(f"[{iteration}.4] Generating fixes...")
            
            for idx, failure in enumerate(failures[:5], 1):
                try:
                    bug_type = classifier.classify(failure)
                    print(f"[{iteration}.4]   Fix {idx}: {bug_type} in {failure.get('file', 'unknown')}")
                    
                    fix = await fix_gen.generate_fix(failure, bug_type, repo_path)
                    
                    if fix:
                        applied = fix_gen.apply_fix(fix, repo_path)
                        commit_msg = f"[AI-AGENT] Fixed {bug_type} in {fix['file']} line {fix['line']}"
                        
                        fix_record = {
                            "file": fix["file"],
                            "bug_type": bug_type,
                            "line": fix["line"],
                            "commit_message": commit_msg,
                            "status": "Fixed" if applied else "Failed",
                        }
                        self.fixes.append(fix_record)
                        
                        if applied:
                            commit_agent.commit(commit_msg)
                            self.total_fixes += 1
                            print(f"[{iteration}.5]     ✓ Applied")
                        else:
                            print(f"[{iteration}.5]     ✗ Failed")
                    else:
                        print(f"[{iteration}.5]     ✗ No fix generated")
                
                except Exception as e:
                    print(f"[{iteration}.5]     ✗ Error: {e}")
                    continue

        # Max iterations reached
        print(f"\n[FINAL] Max iterations ({MAX_ITERATIONS}) reached - FAILED")
        time_elapsed = time.time() - start_time
        score = calculate_score("FAILED", MAX_ITERATIONS, time_elapsed, self.total_failures, self.total_fixes)
        
        return {
            "ci_status": "FAILED",
            "total_failures": self.total_failures,
            "total_fixes": self.total_fixes,
            "iterations_used": MAX_ITERATIONS,
            "fixes": self.fixes,
            "timeline": self.timeline,
            "score": score,
            "time_elapsed": time_elapsed,
        }

    async def _static_analysis_mode(self, repo_path, project_type, analyzer,
                                    classifier, fix_gen, commit_agent, start_time) -> dict:
        """Alternative mode when no tests exist - run static analysis."""
        print("\n[PHASE 2] No tests - Running comprehensive static analysis")
        
        issues = []
        
        # Try linters first
        print("[PHASE 3.1] Running linters...")
        try:
            if project_type == "python":
                linter_issues = await self._run_python_linters(repo_path, analyzer)
                issues.extend(linter_issues)
            elif project_type in ("node", "node_yarn"):
                linter_issues = await self._run_node_linters(repo_path, analyzer)
                issues.extend(linter_issues)
        except Exception as e:
            print(f"[PHASE 3.1] Linter error: {e}")
        
        # Then run deep code analysis
        print("[PHASE 3.2] Running deep code analysis...")
        try:
            if project_type == "python":
                scan_issues = await self._deep_python_scan(repo_path)
                issues.extend(scan_issues)
            elif project_type in ("node", "node_yarn"):
                scan_issues = await self._deep_node_scan(repo_path)
                issues.extend(scan_issues)
            else:
                print(f"[PHASE 3.2] Unknown project type: {project_type}")
        except Exception as e:
            print(f"[PHASE 3.2] Deep scan error: {e}")
            import traceback
            traceback.print_exc()
        
        print(f"[PHASE 3] Found {len(issues)} total potential issues")
        self.total_failures = len(issues)
        
        # PHASE 4-5: Classify and Fix issues
        if issues:
            print(f"\n[PHASE 4-5] Generating and applying fixes...")
            for idx, issue in enumerate(issues[:10], 1):  # Increased from 5 to 10
                try:
                    print(f"[PHASE 4] Fix {idx}/{min(len(issues), 10)}: Analyzing {issue.get('file', 'unknown')}:{issue.get('line', '?')}")
                    bug_type = classifier.classify(issue)
                    print(f"[PHASE 4]   Classified as: {bug_type}")
                    
                    # Generate fix
                    fix = await fix_gen.generate_fix(issue, bug_type, repo_path)
                    
                    if fix:
                        print(f"[PHASE 5]   Applying fix...")
                        applied = fix_gen.apply_fix(fix, repo_path)
                        commit_msg = f"[AI-AGENT] Fixed {bug_type} in {fix['file']} line {fix['line']}"
                        
                        fix_record = {
                            "file": fix["file"],
                            "bug_type": bug_type,
                            "line": fix["line"],
                            "commit_message": commit_msg,
                            "status": "Fixed" if applied else "Failed",
                        }
                        self.fixes.append(fix_record)
                        
                        if applied:
                            commit_agent.commit(commit_msg)
                            self.total_fixes += 1
                            print(f"[PHASE 5]   ✓ Fix applied and committed")
                        else:
                            print(f"[PHASE 5]   ✗ Fix failed to apply")
                    else:
                        print(f"[PHASE 5]   ✗ No fix generated")
                        # Still record the failure
                        fix_record = {
                            "file": issue.get('file', 'unknown'),
                            "bug_type": bug_type,
                            "line": issue.get('line', 0),
                            "commit_message": f"[AI-AGENT] Detected {bug_type} in {issue.get('file', 'unknown')}",
                            "status": "Detected",
                        }
                        self.fixes.append(fix_record)
                
                except Exception as e:
                    print(f"[PHASE 5]   ✗ Error: {e}")
                    import traceback
                    traceback.print_exc()
                    continue
        
        # Determine final status
        if self.total_failures == 0:
            status = "NO_ISSUES"
        elif self.total_fixes > 0:
            status = "PASSED"
        else:
            status = "FAILED"
        
        print(f"\n[PHASE 6] Final Status: {status}")
        print(f"[PHASE 6] Total Failures Detected: {self.total_failures}")
        print(f"[PHASE 6] Total Fixes Applied: {self.total_fixes}")
        
        time_elapsed = time.time() - start_time
        score = calculate_score(status, 1, time_elapsed, self.total_failures, self.total_fixes)
        
        return {
            "ci_status": status,
            "total_failures": self.total_failures,
            "total_fixes": self.total_fixes,
            "iterations_used": 1,
            "fixes": self.fixes,
            "timeline": [{"iteration": 1, "status": "PASS" if self.total_fixes > 0 else "NO_ISSUES", "timestamp": datetime.utcnow().isoformat()}],
            "score": score,
            "time_elapsed": time_elapsed,
        }

    async def _run_python_linters(self, repo_path, analyzer) -> list:
        """Run Python linters to find real issues."""
        issues = []
        print("[Linter] Running flake8...")
        
        try:
            result = subprocess.run(
                ["python", "-m", "flake8", ".", "--exit-zero", "--max-line-length=120"],
                cwd=repo_path, 
                capture_output=True, 
                timeout=60, 
                text=True
            )
            if result.stdout:
                print(f"[Linter] Flake8 output ({len(result.stdout)} chars)")
                flake_issues = analyzer.analyze(result.stdout)
                issues.extend(flake_issues)
                print(f"[Linter] Flake8 found {len(flake_issues)} issues")
        except subprocess.TimeoutExpired:
            print("[Linter] Flake8 timeout")
        except Exception as e:
            print(f"[Linter] Flake8 error: {e}")
        
        return issues

    async def _run_node_linters(self, repo_path, analyzer) -> list:
        """Run Node.js linters."""
        try:
            result = subprocess.run(
                ["npx", "eslint", ".", "--format=compact"],
                cwd=repo_path, capture_output=True, timeout=60, text=True
            )
            if result.stdout:
                return analyzer.analyze(result.stdout)
        except:
            pass
        return []

    async def _deep_python_scan(self, repo_path) -> list:
        """Deep Python code scan - finds actual code issues."""
        issues = []
        print("[Deep Scan] Scanning Python files...")
        
        try:
            py_files = glob.glob(os.path.join(repo_path, "**/*.py"), recursive=True)
            print(f"[Deep Scan] Found {len(py_files)} Python files")
            
            scanned = 0
            for file_path in py_files[:50]:  # Increased scan limit
                # Skip virtual environments and cache
                if any(x in file_path for x in ["venv", "__pycache__", "node_modules", ".git", "site-packages"]):
                    continue
                
                try:
                    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                        lines = f.readlines()
                    
                    rel_path = os.path.relpath(file_path, repo_path)
                    scanned += 1
                    
                    for i, line in enumerate(lines, 1):
                        # Debug print statements
                        if "print(" in line and not line.strip().startswith("#"):
                            # Check if it's not in a comment
                            code_before_hash = line.split('#')[0]
                            if "print(" in code_before_hash:
                                issues.append({
                                    "file": rel_path,
                                    "line": i,
                                    "error_context": f"Debug print statement: {line.strip()[:80]}",
                                    "raw_log": f"Line {i}: {line.strip()}"
                                })
                                print(f"[Deep Scan]   Found print() in {rel_path}:{i}")
                        
                        # Bare except clauses
                        if line.strip() == "except:" or line.strip() == "except :":
                            issues.append({
                                "file": rel_path,
                                "line": i,
                                "error_context": "Bare except clause (should specify exception type)",
                                "raw_log": f"Line {i}: {line.strip()}"
                            })
                            print(f"[Deep Scan]   Found bare except in {rel_path}:{i}")
                        
                        # Missing return statements
                        stripped = line.strip()
                        if stripped.startswith("def ") and ":" in stripped:
                            func_name = stripped.split("(")[0].replace("def ", "")
                            # Check if function has no return (simple heuristic)
                            if i < len(lines) - 1:
                                next_lines = lines[i:i+10]
                                has_return = any("return" in l for l in next_lines)
                                if not has_return and func_name not in ["__init__", "setUp", "tearDown"]:
                                    issues.append({
                                        "file": rel_path,
                                        "line": i,
                                        "error_context": f"Function '{func_name}' may be missing return statement",
                                        "raw_log": f"Line {i}: {line.strip()}"
                                    })
                                    print(f"[Deep Scan]   Potential missing return in {rel_path}:{i}")
                        
                        # Unused imports (simple check)
                        if line.strip().startswith("import ") or line.strip().startswith("from "):
                            import_name = line.strip().split()[1].split(".")[0]
                            # Check if used in file
                            file_content = ''.join(lines)
                            if file_content.count(import_name) == 1:  # Only appears once (the import itself)
                                issues.append({
                                    "file": rel_path,
                                    "line": i,
                                    "error_context": f"Potentially unused import: {import_name}",
                                    "raw_log": f"Line {i}: {line.strip()}"
                                })
                                print(f"[Deep Scan]   Unused import in {rel_path}:{i}")
                
                except Exception as e:
                    print(f"[Deep Scan]   Error reading {file_path}: {e}")
                    continue
            
            print(f"[Deep Scan] Scanned {scanned} files, found {len(issues)} issues")
        except Exception as e:
            print(f"[Deep Scan] Error: {e}")
            import traceback
            traceback.print_exc()
        
        return issues[:20]  # Return top 20 issues

    async def _deep_node_scan(self, repo_path) -> list:
        """Deep Node.js code scan."""
        issues = []
        print("[Deep Scan] Scanning Node.js files...")
        
        try:
            patterns = ["**/*.js", "**/*.jsx", "**/*.ts", "**/*.tsx"]
            js_files = []
            for pattern in patterns:
                js_files.extend(glob.glob(os.path.join(repo_path, pattern), recursive=True))
            
            print(f"[Deep Scan] Found {len(js_files)} JavaScript/TypeScript files")
            
            scanned = 0
            for file_path in js_files[:30]:
                if any(x in file_path for x in ["node_modules", ".min.", "dist", "build"]):
                    continue
                
                try:
                    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                        lines = f.readlines()
                    
                    rel_path = os.path.relpath(file_path, repo_path)
                    scanned += 1
                    
                    for i, line in enumerate(lines, 1):
                        # Find console.log
                        if "console.log(" in line and "//" not in line[:line.find("console.log")] if "console.log" in line else True:
                            issues.append({
                                "file": rel_path,
                                "line": i,
                                "error_context": f"Debug console.log found",
                                "raw_log": line.strip()[:100]
                            })
                            print(f"[Deep Scan]   Found console.log in {rel_path}:{i}")
                        
                        # Find var usage
                        if line.strip().startswith("var "):
                            issues.append({
                                "file": rel_path,
                                "line": i,
                                "error_context": "Use let/const instead of var (ES6)",
                                "raw_log": line.strip()[:100]
                            })
                            print(f"[Deep Scan]   Found var usage in {rel_path}:{i}")
                        
                        # Find == usage
                        if " == " in line and "===" not in line:
                            issues.append({
                                "file": rel_path,
                                "line": i,
                                "error_context": "Use === instead of == for strict equality",
                                "raw_log": line.strip()[:100]
                            })
                            print(f"[Deep Scan]   Found == usage in {rel_path}:{i}")
                except Exception as e:
                    print(f"[Deep Scan]   Error reading {file_path}: {e}")
                    continue
            
            print(f"[Deep Scan] Scanned {scanned} files, found {len(issues)} issues")
        except Exception as e:
            print(f"[Deep Scan] Error: {e}")
            import traceback
            traceback.print_exc()
        
        return issues[:15]

    def _error_result(self, error_msg: str, start_time: float) -> dict:
        """Return error result."""
        time_elapsed = time.time() - start_time
        return {
            "ci_status": "ERROR",
            "total_failures": 0,
            "total_fixes": 0,
            "iterations_used": 0,
            "fixes": [],
            "timeline": [],
            "score": {"base": 100, "speed_bonus": 0, "efficiency_bonus": 0, "quality_bonus": 0, "efficiency_penalty": 0, "final_score": 0},
            "time_elapsed": time_elapsed,
            "error": error_msg,
        }
