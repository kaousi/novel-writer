#!/usr/bin/env python3
from common import run
import sys

# Note: powershell version file name differs (generate-tasks.ps1)
if __name__ == "__main__":
    sys.exit(run("tasks-story.sh", "generate-tasks.ps1"))
