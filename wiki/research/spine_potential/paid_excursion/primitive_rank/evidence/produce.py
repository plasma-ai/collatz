"""Optional discovery searches; output is never treated as verification.

Use --mode digits for the digit-feature search (sources through 2^24),
--mode clock-free for the floating polynomial-price scan (sources below
2^24), or --mode exponents for the floating, early-stopped exponent scan
64<=n<10^8. The last mode can take minutes. Each process is single-threaded.
All artifacts go under output/. main.py independently checks retained exact
witnesses; none of these success summaries proves an asymptotic statement.
"""

import argparse
import importlib.util
import json
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--mode', choices=('digits', 'clock-free', 'exponents'), required=True)
    args = parser.parse_args()
    spec = importlib.util.spec_from_file_location('rank_evidence', HERE/'main.py')
    if spec is None or spec.loader is None:
        raise RuntimeError('Cannot load the local compiler helper')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.OUT.mkdir(exist_ok=True)
    inputs = json.loads((HERE/'assets/parameters.json').read_text())
    names = {'digits': 'digit_potential', 'clock-free': 'pa_scan', 'exponents': 'run_scan'}
    executable = module.compile_c(names[args.mode])
    if args.mode == 'exponents':
        p = inputs['discovery_exponents']
        argv = [str(p[key]) for key in ('start', 'stop', 'threshold', 'stopgap')]
    else:
        argv = [str(inputs['full_rank_limit'])]
    destination = module.OUT/f'discovery_{args.mode}.txt'
    with destination.open('w') as output:
        subprocess.run([str(executable), *argv], check=True, text=True, stdout=output)
    print('Discovery output:', destination)


if __name__ == '__main__':
    main()
