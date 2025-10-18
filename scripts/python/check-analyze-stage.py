#!/usr/bin/env python3
import sys
from pathlib import Path
from common import run, _scripts_root

if __name__ == "__main__":
    # Prefer specific check-analyze-stage script if present; otherwise fall back to analyze-story
    bash_primary = "check-analyze-stage.sh"
    ps_primary = "check-analyze-stage.ps1"
    bash_fallback = "analyze-story.sh"
    ps_fallback = "analyze-story.ps1"

    root = _scripts_root()
    if (root / "bash" / bash_primary).exists() or (root / "powershell" / ps_primary).exists():
        sys.exit(run(bash_primary, ps_primary))
    else:
        sys.exit(run(bash_fallback, ps_fallback))
