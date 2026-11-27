"""Reproduce the bounded staircase discovery search, not a proof of absence.

From the repository root, run with uv run --no-sync python at this path.
The search writes candidates and finite counts to ignored output/staircase.json.
The accepted witnesses are checked independently by main.py.
"""

from util import staircase

if __name__ == '__main__':
    staircase.OUT.parent.mkdir(exist_ok=True)
    staircase.main()
