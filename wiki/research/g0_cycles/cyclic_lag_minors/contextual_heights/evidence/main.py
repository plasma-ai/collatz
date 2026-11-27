"""Replay paid contexts, closed block heights and their scoped failures.

Run from the repository root with uv run --no-sync python followed by this
path. Exact integer/Fraction decisions are separated from exploratory float
pair scores. All required witness inputs are retained in assets; previous
output is never an input. The written proofs supply universal reductions.
No global minimum bound is reverified here. --quick has identical coverage.
"""
import contextlib
import importlib
import io
from pathlib import Path
import sys
import tempfile
import time
from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))
import paths

MODULES = [
    'affine_guard', 'refined_and_signed', 'boundary_check', 'pairs_corrected',
    'closed_bridge', 'mixed_bridge', 'ifs_tail', 'replay_ifs_literal', 'controls',
    'tail_rigidity', 'gap_automaton', 'one_run_blocks', 'two_run_blocks',
    'all_blocks', 'macro_minimum', 'adaptive_macro', 'sharp_run_height',
    'parse_controls', 'context_compression', 'check_parsing_and_bridge',
]


def main():
    evidence_parser(__doc__).parse_args()
    paths.OUTPUT.mkdir(exist_ok=True)
    paths.OUTPUT = Path(tempfile.mkdtemp(prefix='check-', dir=paths.OUTPUT))
    checker = Checker()
    for name in MODULES:
        print('Checking ' + name + ' ...', flush=True)
        started = time.monotonic()
        transcript = io.StringIO()
        try:
            with contextlib.redirect_stdout(transcript):
                importlib.import_module(name).main()
        except Exception as error:
            checker.check(name, False, str(error))
            print(transcript.getvalue())
            break
        else:
            checker.check(name, True)
            (paths.OUTPUT / (name + '.txt')).write_text(transcript.getvalue())
            print('Elapsed %.2f s' % (time.monotonic() - started), flush=True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
