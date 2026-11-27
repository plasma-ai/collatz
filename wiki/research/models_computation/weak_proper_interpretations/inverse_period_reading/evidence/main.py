# evidence: manual
"""Run the independent finite checks in isolated no-site mode.

From the repository root:
env -u PYTHONPATH uv run --no-sync python -I -S \
    wiki/research/models_computation/weak_proper_interpretations/\
inverse_period_reading/evidence/main.py

Standard library only; seconds of runtime. No asymptotic proof is automated.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path


def main() -> None:
    """Run both named local checks and propagate every failure."""
    root = Path.cwd().resolve()
    if not (sys.flags.isolated and sys.flags.no_site):
        raise RuntimeError('run with python -I -S')
    if any(not p or Path(p).resolve().is_relative_to(root) for p in sys.path):
        raise RuntimeError('checkout must be absent from sys.path')
    verify = Path(__file__).resolve().parent / 'verify'
    for name in ('arithmetic_checks.py', 'entrance_checks.py'):
        subprocess.run(  # noqa: S603 -- fixed local checker names, no shell.
            [sys.executable, '-I', '-S', str(verify / name)], check=True
        )
    print('Independent finite checks passed; asymptotic scope is in the report.')


if __name__ == '__main__':
    main()
