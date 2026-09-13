#!/usr/bin/env python3
"""Check the complete retained h55 input, or regenerate it in a fresh directory.

Default: replay every retained D/B witness and complete exact-z/band coverage,
then run input faults and literal regressions against both legacy prefixes.
--quick: freshly derive constants and compare all candidate offsets, then run
the short rejection controls; it does NOT replay the complete witness stream.
--generate: fresh exact census, GMP discovery, independent replay, and atomic
publication; --pilot-records deliberately stops incomplete with nonzero exit.

Exit 0: promised scope passed; 3: complete census with unresolved S records;
4: incomplete bounded pilot; 2: invalid/incomplete work. Default replay takes
about a minute; generation takes a few minutes. The whole invocation has a
timeout of at most 3600 seconds. This is author evidence, not a tier audit.
"""

import argparse
import json
import signal
import subprocess
import sys
import tempfile
import zlib
from pathlib import Path

HOME = Path(__file__).resolve().parent
sys.path.insert(0, str(HOME / 'util'))

from census import compare_streams, zero_classes
from controls import checker_controls, legacy_prefixes
from execution import Execution
from generate import generate
from inputs import F, band_candidates, band_rows, input_record, require


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument('--generate', action='store_true')
    modes.add_argument('--quick', action='store_true')
    parser.add_argument('--output-dir', type=Path,
                        help='fresh pair directory for generation; default output/regenerated')
    parser.add_argument('--cap', type=int, default=3000, help='generation depth cap, 1..3000')
    parser.add_argument('--pilot-records', type=int, default=0,
                        help='generation only; stop incomplete after this many records')
    parser.add_argument('--timeout', type=int, default=3600)
    args = parser.parse_args()
    if not 1 <= args.timeout <= 3600:
        parser.error('--timeout must be 1..3600 seconds')
    if not args.generate and (args.output_dir or args.cap != 3000 or args.pilot_records):
        parser.error('output directory, cap and pilot settings require --generate')
    try:
        if args.generate:
            return generate(args.output_dir or HOME / 'output/regenerated', args.cap,
                            args.timeout, args.pilot_records)
        (HOME / 'output').mkdir(exist_ok=True)
        directory = Path(tempfile.mkdtemp(prefix='checks_', dir=HOME / 'output'))
        execution = Execution(directory, args.timeout)

        def expired(_signum, _frame):
            raise TimeoutError('evidence deadline; requested scope incomplete')

        def interrupted(_signum, _frame):
            signal.signal(signal.SIGTERM, signal.SIG_IGN)
            signal.signal(signal.SIGINT, signal.SIG_IGN)
            raise InterruptedError('evidence interrupted; requested scope incomplete')

        signal.signal(signal.SIGALRM, expired)
        signal.signal(signal.SIGTERM, interrupted)
        signal.signal(signal.SIGINT, interrupted)
        signal.alarm(args.timeout)
        metadata = HOME / 'assets/case_2e55.json'
        witnesses = HOME / 'assets/case_2e55.tsv.gz'
        if args.quick:
            inputs = input_record()
            census = compare_streams(band_candidates(band_rows(inputs['constants'])),
                                     zero_classes(inputs), F)
            print('QUICK: exact complete candidate census; no full witness replay: '
                  + json.dumps(census, sort_keys=True), flush=True)
        else:
            code, output = execution.run('complete_replay', [sys.executable, '-B',
                HOME / 'util/checker.py', '--manifest', metadata, '--certificates', witnesses,
                '--timeout', execution.remaining()], allowed=(0, 3))
            print(output.rstrip(), flush=True)
            if code == 3:
                return 3
        findings = checker_controls(metadata, witnesses, directory / 'controls')
        require(len(findings) == 28, 'control suite did not complete')
        code, _ = execution.run('optimized_refusal', [sys.executable, '-B', '-O',
            HOME / 'util/checker.py', '--manifest', metadata, '--certificates',
            directory / 'controls/forged_budget.tsv.gz', '--timeout', execution.remaining()],
            allowed=(2,))
        require(code == 2 and 'forged BUDGET' in
                (directory / 'optimized_refusal.stderr.txt').read_text(),
                'optimized checker did not reject the forged budget')
        regressions = [] if args.quick else legacy_prefixes(witnesses)
        execution.save()
        print(json.dumps({'scope': 'quick census and faults' if args.quick else 'full input replay',
                          'faults_rejected': len(findings), 'optimized_refusal': True,
                          'legacy_prefix_regressions': regressions}, sort_keys=True))
        return 0
    except (ValueError, OSError, EOFError, TypeError, KeyError, subprocess.SubprocessError,
            zlib.error) as error:
        print(f'INCOMPLETE OR INVALID: {error}', file=sys.stderr)
        return 2
    finally:
        signal.alarm(0)


if __name__ == '__main__':
    sys.exit(main())
