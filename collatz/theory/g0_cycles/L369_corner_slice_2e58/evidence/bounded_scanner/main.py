#!/usr/bin/env python3
"""Complete bounded L369 evidence, with no 2^58 or 2^60 candidate scan.

Default: compile C/GMP; freshly scan and separately check all 332 + 581,384
candidates at heights 2^50 and 2^54; run the supplied reference main.py --full;
compare exact candidate streams; exercise planted faults and cap refusal.
--quick: the same operations for the COMPLETE 2^50 case only (332 candidates).
--replay: replay retained assets for both cases (only 2^50 with --quick), plus
checker fault controls; no compiler, scanner discovery, or reference kill run.

Expected cost: seconds for --quick, a few minutes for default or full replay.
Each child has a 1200-second ceiling; the whole driver has a 1700-second
deadline. All computations use one core at a time. Timings are diagnostics;
acceptance uses exact integers and fresh computations, never saved PASS output.
"""

import argparse
import gzip
import hashlib
import importlib.util
import json
import os
import platform
import shlex
import shutil
import signal
import subprocess
import sys
import time
from pathlib import Path

from tools import Checker

PRODUCT = Path(__file__).resolve().parent
sys.path.insert(0, str(PRODUCT / 'util'))
from certified import EXPECTED, FLOOR, input_record, require, write_scanner_input
from checker import load_json
from controls import checker_controls


class Execution:
    """Bound subprocesses and optionally retain private measurement records."""

    def __init__(self, output, metrics):
        self.output, self.metrics = output, metrics
        self.started = time.monotonic()
        self.events = []
        source_paths = [PRODUCT / 'main.py', *sorted((PRODUCT / 'util').glob('*.py')),
                        PRODUCT / 'util' / 'scanner.c', PRODUCT.parent / 'main.py',
                        PRODUCT.parent / 'util' / 'corner_kernel.py',
                        PRODUCT.parents[1] / '_proof.md',
                        PRODUCT.parents[5] / 'tools' / 'core' / 'maps.py',
                        PRODUCT.parents[5] / 'tools' / 'core' / 'dyadic.py']
        self.provenance = {
            str(path.relative_to(PRODUCT.parents[5])): hashlib.sha256(path.read_bytes()).hexdigest()
            for path in source_paths
        }
        self.environment = os.environ.copy()
        for key in ('VIRTUAL_ENV', 'UV_PROJECT', 'UV_PROJECT_ENVIRONMENT',
                    'UV_WORKING_DIR', 'UV_NO_PROJECT'):
            self.environment.pop(key, None)
        self.environment['PYTHONPATH'] = str(PRODUCT.parents[5])
        self.output.mkdir(parents=True, exist_ok=True)

    def save(self):
        if self.metrics:
            self.metrics.parent.mkdir(parents=True, exist_ok=True)
            self.metrics.write_text(json.dumps({
                'elapsed_seconds': time.monotonic() - self.started,
                'parallel_workers': 1, 'platform': platform.platform(),
                'logical_cpus_available': os.cpu_count(),
                'source_sha256': self.provenance, 'events': self.events,
            }, indent=2) + '\n')

    def run(self, name, command, allowed=(0,)):
        remaining = 1700 - (time.monotonic() - self.started)
        require(remaining > 1, 'driver deadline exhausted')
        started = time.monotonic()
        command = ['nice', '-n', '10', *map(str, command)]
        print(f'Running {name} (one core).', file=sys.stderr, flush=True)
        try:
            result = subprocess.run(command, capture_output=True, text=True,
                                    env=self.environment, timeout=min(1200, remaining))
        except subprocess.TimeoutExpired:
            self.events.append({'name': name, 'wall_seconds': time.monotonic() - started,
                                'cores': 1, 'command': command, 'timeout': True})
            self.save()
            raise ValueError(f'{name} timed out; no completed result') from None
        event = {'name': name, 'wall_seconds': time.monotonic() - started,
                 'cores': 1, 'returncode': result.returncode, 'command': command}
        self.events.append(event)
        for label, content in (('stdout', result.stdout), ('stderr', result.stderr)):
            if content:
                (self.output / f'{name}.{label}.txt').write_text(content)
        self.save()
        require(result.returncode in allowed,
                f'{name} exited {result.returncode}: {result.stderr[-2000:]}')
        print(f'{name}: {event["wall_seconds"]:.3f} s.', file=sys.stderr, flush=True)
        return result, event


def build(execution):
    flags = subprocess.run(['pkg-config', '--cflags', '--libs', 'gmp'],
                           capture_output=True, text=True, timeout=30, check=True)
    compiler = shlex.split(os.environ.get('CC', 'cc'))
    target = execution.output / 'scanner'
    execution.run('build', [*compiler, '-O3', '-std=c11', '-Wall', '-Wextra', '-Werror',
                           PRODUCT / 'util' / 'scanner.c', '-o', target,
                           *shlex.split(flags.stdout)])
    return target


def scan(execution, scanner, h, cap=3000, expected_exit=0):
    stem = f'case_2e{h}' if cap == 3000 else f'case_2e{h}_cap{cap}'
    inputs = input_record(h, cap)
    input_path = execution.output / f'{stem}.input.txt'
    raw_path = execution.output / f'{stem}.tsv'
    account_path = execution.output / f'{stem}.accounting.json'
    manifest_path = execution.output / f'{stem}.json'
    certificate_path = execution.output / f'{stem}.tsv.gz'
    write_scanner_input(input_path, inputs)
    _, event = execution.run(stem + '_scan',
                            [scanner, h, cap, input_path, raw_path, account_path],
                            allowed=(expected_exit,))
    accounting = load_json(account_path)
    document = {'format': 'L369_BOUNDED_V1', 'input': inputs, 'accounting': accounting}
    manifest_path.write_text(json.dumps(document, indent=2) + '\n')
    with raw_path.open('rb') as source, certificate_path.open('wb') as raw:
        with gzip.GzipFile(filename='', mode='wb', fileobj=raw, mtime=0) as zipped:
            shutil.copyfileobj(source, zipped)
    event.update({'candidates': accounting['candidate_count'],
                  'candidates_per_second': accounting['candidate_count'] / event['wall_seconds'],
                  'certificate_uncompressed_bytes': raw_path.stat().st_size,
                  'certificate_compressed_bytes': certificate_path.stat().st_size,
                  'manifest_bytes': manifest_path.stat().st_size,
                  'inputs': inputs})
    execution.save()
    return manifest_path, certificate_path


def check(execution, h, manifest, certificates, name=None, optimized=False,
          allowed=(0,), rejection=None):
    command = [sys.executable, '-B']
    if optimized:
        command.append('-O')
    command += [PRODUCT / 'util' / 'checker.py', '--height-log2', str(h),
                '--manifest', manifest, '--certificates', certificates]
    result, event = execution.run(name or f'case_2e{h}_check', command, allowed=allowed)
    if result.returncode:
        require('REJECTED:' in result.stderr and
                (rejection is None or rejection in result.stderr),
                'checker failed without the expected mathematical refusal')
        return None
    checked = json.loads(result.stdout)
    event.update(checked)
    event['candidates_per_second'] = checked['candidates'] / event['wall_seconds']
    execution.save()
    return checked


def reference_stream(h, inputs, certificate_path):
    """Fresh reference enumeration for exact ordered-stream comparison."""
    spec = importlib.util.spec_from_file_location(
        '_l369_reference_enumeration', PRODUCT.parent / 'util' / 'corner_kernel.py')
    reference = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(reference)
    values = sorted(reference.slice_candidates(int(inputs['constants']['T_lo_2e400']),
                                              FLOOR, FLOOR + (1 << h)))
    digest = hashlib.sha256()
    previous = FLOOR
    with gzip.open(certificate_path, 'rt', encoding='ascii') as stream:
        stream.readline()  # The standalone checker has validated the exact header.
        for x in values:
            require(x > previous, 'reference enumeration contains duplicates')
            previous = x
            line = stream.readline()
            require(line and int(line.split('\t')[0]) == x - FLOOR,
                    'reference and scanner candidate streams differ')
            digest.update(f'{x - FLOOR}\n'.encode('ascii'))
        require(stream.readline() == '', 'scanner stream extends past reference census')
    return len(values), digest.hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--quick', action='store_true')
    parser.add_argument('--replay', action='store_true')
    parser.add_argument('--output-dir', type=Path, default=PRODUCT / 'output')
    parser.add_argument('--metrics', type=Path, help='optional private measurement JSON')
    args = parser.parse_args()
    execution = Execution(args.output_dir.resolve(), args.metrics)
    # Unix is already required by nice and the C/GMP build. A real timer also
    # covers in-process reference enumeration and fault controls.
    def deadline(_signal, _frame):
        raise TimeoutError('1700-second driver deadline exhausted')
    old_handler = signal.signal(signal.SIGALRM, deadline)
    signal.setitimer(signal.ITIMER_REAL, 1700)
    harness = Checker()
    heights = (50,) if args.quick else (50, 54)
    print(f'Scope: complete slices {heights}; mode={"witness replay" if args.replay else "fresh scan + reference"}.',
          flush=True)
    try:
        scanner = None if args.replay else build(execution)
        checked_cases, artifacts = {}, {}
        for h in heights:
            if args.replay:
                manifest = PRODUCT / 'assets' / f'case_2e{h}.json'
                certificates = PRODUCT / 'assets' / f'case_2e{h}.tsv.gz'
            else:
                manifest, certificates = scan(execution, scanner, h)
            checked = check(execution, h, manifest, certificates)
            checked_cases[h], artifacts[h] = checked, (manifest, certificates)
            harness.check(f'complete 2^{h}: exact coverage, {EXPECTED[h]} certificates, zero survivors',
                          checked['candidates'] == EXPECTED[h] and checked['survivors'] == 0)
        manifest, certificates = artifacts[50]
        findings = checker_controls(manifest, certificates, execution.output / 'controls')
        (execution.output / 'checker_controls.json').write_text(json.dumps(findings, indent=2) + '\n')
        harness.check('all 14 planted checker faults rejected', len(findings) == 14)
        check(execution, 50, manifest, execution.output / 'controls' / 'forged_budget.tsv.gz',
              name='optimized_checker_refusal', optimized=True, allowed=(1,),
              rejection='forged BUDGET')
        harness.check('standalone checker rejects forgery under python -O', True)
        if not args.replay:
            cap_manifest, cap_certs = scan(execution, scanner, 50, cap=2, expected_exit=3)
            capped = load_json(cap_manifest)['accounting']
            harness.check('cap exhaustion remains unresolved with a complete candidate census',
                          capped['candidate_count'] == EXPECTED[50] and capped['survivors'] > 0)
            check(execution, 50, cap_manifest, cap_certs, name='cap_survivor_refusal',
                  allowed=(1,), rejection='unresolved survivor')
            for h, cap in ((58, 3000), (60, 3000), (50, 0), (50, 3001)):
                refused, _ = execution.run(f'unsupported_h{h}_cap{cap}',
                                          [scanner, h, cap, 'unused', 'unused2', 'unused3'],
                                          allowed=(2,))
                expected_reason = ('only complete 2^50 and 2^54 slices are supported'
                                   if h not in EXPECTED else 'cap must be from 1 through 3000')
                require(expected_reason in refused.stderr, 'wrong scanner range/cap refusal')
            harness.check('scanner refuses unsupported ranges and invalid caps before opening inputs', True)
            input_lines = (execution.output / 'case_2e50.input.txt').read_text().splitlines()
            bad_inputs = {
                'missing_edge': input_lines[:-1],
                'extra_token': [*input_lines, '7'],
                'nondecimal': [*input_lines[:3], 'not_an_integer', *input_lines[4:]],
                'oversized_token': [*input_lines[:3], '1' * 1024, *input_lines[4:]],
                'excessive_census': [*input_lines[:7], str(FLOOR + (1 << 50)),
                                     *([str(FLOOR)] * 199)],
            }
            for name, lines in bad_inputs.items():
                bad_input = execution.output / f'{name}.input.txt'
                bad_input.write_text('\n'.join(lines) + '\n')
                execution.run(name + '_refusal', [scanner, 50, 3000, bad_input,
                              execution.output / 'rejected.tsv',
                              execution.output / 'rejected.json'], allowed=(2,))
            harness.check('scanner refuses malformed inputs and excessive census before scanning', True)
            reference_command = [sys.executable, '-B', PRODUCT.parent / 'main.py']
            if not args.quick:
                reference_command.append('--full')
            result, reference_event = execution.run('reference', reference_command)
            reference_event['inputs'] = [input_record(h) for h in heights]
            execution.save()
            for h in heights:
                require(f'2^{h} slice killed outright:' in result.stdout,
                        'reference run did not report the promised kill scope')
                count, digest = reference_stream(h, load_json(artifacts[h][0])['input'],
                                                 artifacts[h][1])
                harness.check(f'2^{h}: newly run reference agrees on the entire candidate stream',
                              count == checked_cases[h]['candidates'] and
                              digest == checked_cases[h]['candidate_offsets_sha256'])
            harness.check('reference engine and its positive/mutation controls passed', True)
        return harness.finish()
    except (ValueError, OSError, subprocess.SubprocessError, EOFError) as error:
        harness.check(f'requested scope failed: {error}', False)
        return harness.finish()
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.signal(signal.SIGALRM, old_handler)
        execution.save()


if __name__ == '__main__':
    sys.exit(main())
