"""Exact finite evidence for the admission analysis and L9017/L9018.

Run from the repository root with uv run --no-sync python -O and this path.
Full and --quick have identical coverage: all A/B words through ten blocks,
all AB/BA words through eleven pairs, all binary words through length fourteen,
the complete primitive graph through 8192, and least-source searches through
thirty blocks. Python integers/Fractions only, plus tools.Checker. Expected
runtime is seconds to a minute, under 4 GiB. No infinite price is certified.
"""
import importlib.util
import json
import sys
from pathlib import Path
from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent

def load(name):
    spec = importlib.util.spec_from_file_location(name, HERE / 'util' / f'{name}.py')
    if spec is None or spec.loader is None:
        raise RuntimeError(name)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

def main():
    evidence_parser(__doc__).parse_args()
    (HERE / 'output').mkdir(exist_ok=True)
    check = Checker()
    for name in ('two_branch', 'ancestry', 'pairs', 'factorization'):
        load(name)
        check.check(f'{name}: every exact finite obligation completed', True)
    least = load('least_sources').run()
    check.check('complete least-source and endpoint searches through thirty blocks',
                all(len(x['records']) == 31 for x in least.values()))
    (HERE / 'output' / 'least_sources.json').write_text(json.dumps(least, indent=2)+'\n')
    return check.finish()

if __name__ == '__main__':
    sys.exit(main())
