#!/usr/bin/env python3
import os
import sys
import subprocess
import shutil
from pathlib import Path


def _scripts_root() -> Path:
    return Path(__file__).resolve().parent.parent


def _bash_path(script_name: str) -> Path:
    return _scripts_root() / "bash" / script_name


def _ps_path(script_name: str) -> Path:
    return _scripts_root() / "powershell" / script_name


def _on_windows() -> bool:
    return os.name == "nt"


def _run_bash(script: Path, args: list[str]) -> int:
    cmd = ["bash", str(script), *args]
    proc = subprocess.run(cmd)
    return proc.returncode


def _run_powershell(script: Path, args: list[str]) -> int:
    # Prefer pwsh if available, otherwise fall back to Windows PowerShell
    pwsh = shutil.which("pwsh")
    if pwsh:
        cmd = [pwsh, "-NoProfile", "-File", str(script), *args]
    else:
        cmd = ["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(script), *args]
    proc = subprocess.run(cmd)
    return proc.returncode


def run(script_bash: str, script_ps: str, args: list[str] | None = None) -> int:
    """
    Run the corresponding Bash or PowerShell script depending on the OS.

    script_bash: file name in scripts/bash (e.g., "constitution.sh")
    script_ps:   file name in scripts/powershell (e.g., "constitution.ps1")
    args:        arguments to pass through
    """
    if args is None:
        args = sys.argv[1:]

    if _on_windows():
        script = _ps_path(script_ps)
        if not script.exists():
            # Fallback to bash if PS script is missing
            script = _bash_path(script_bash)
            if not script.exists():
                print(f"Error: underlying script not found: {script_ps} or {script_bash}", file=sys.stderr)
                return 1
            return _run_bash(script, args)
        return _run_powershell(script, args)
    else:
        script = _bash_path(script_bash)
        if not script.exists():
            # Fallback to powershell if bash script is missing
            script = _ps_path(script_ps)
            if not script.exists():
                print(f"Error: underlying script not found: {script_bash} or {script_ps}", file=sys.stderr)
                return 1
            return _run_powershell(script, args)
        return _run_bash(script, args)


if __name__ == "__main__":
    print("This is a helper module. Use the specific command wrappers (e.g., constitution.py)")
