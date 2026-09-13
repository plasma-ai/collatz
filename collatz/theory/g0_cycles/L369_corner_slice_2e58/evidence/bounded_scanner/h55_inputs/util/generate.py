"""h55 discovery, atomic pair publication, and explicit incomplete custody."""

import gzip
import hashlib
import json
import os
import shlex
import shutil
import signal
import subprocess
import sys
import tempfile
from pathlib import Path

from census import compare_streams, zero_classes
from checker import load_json
from execution import Execution
from inputs import (F, H, HOME, MAX_CANDIDATES, ODDS, band_candidates,
                    band_rows, input_record, require, scanner_input)


def incomplete(directory, inputs, reason):
    """Record exact expected/unprocessed occupancy; raw rows are not accepted.

    A syntactically complete ordered prefix is counted for continuation custody.
    D/B claims in this prefix have not thereby been replayed, so its entire
    candidate population remains unaccepted. Incomplete final lines are ignored.
    """
    count = 0
    raw_path = directory / 'case_2e55.tsv'
    if inputs is not None and raw_path.exists():
        expected = iter(band_candidates(band_rows(inputs['constants'])))
        with raw_path.open('rb') as stream:
            stream.readline(1024)
            for line in stream:
                if not line.endswith(b'\n') or len(line) >= 128:
                    break
                fields = line[:-1].split(b'\t')
                if len(fields) != 3 or not fields[0].isdigit():
                    break
                if int(fields[0]) + F != next(expected, None):
                    break
                count += 1
    expected_count = None if inputs is None else inputs['expected_candidates']
    document = {
        'complete_input': False, 'reason': str(reason), 'inputs': inputs,
        'expected_candidates': expected_count, 'recognized_ordered_raw_prefix': count,
        'unprocessed_candidate_occupancy': None if inputs is None else expected_count - count,
        'unaccepted_candidate_occupancy': expected_count,
        'whole_slice_odd_count': str(ODDS),
        'pinch_occupancy': None if inputs is None else str(ODDS - expected_count),
        'raw_prefix_has_not_been_accepted': True,
    }
    (directory / 'incomplete.json').write_text(json.dumps(document, indent=2) + '\n')
    return document


def incomplete_summary(status):
    return {key: value for key, value in status.items() if key != 'inputs'}


def generate(destination, cap, timeout, pilot_records=0):
    destination = Path(destination).resolve()
    require(not destination.exists(), 'destination already exists; choose a fresh directory')
    require(type(pilot_records) is int and 0 <= pilot_records <= MAX_CANDIDATES,
            'pilot record limit outside resource bound')
    require(type(timeout) is int and 1 <= timeout <= 3600, 'timeout must be 1..3600 seconds')
    inputs = input_record(cap)
    output = HOME / 'output'
    output.mkdir(exist_ok=True)
    directory = Path(tempfile.mkdtemp(prefix='generation_', dir=output))
    execution = Execution(directory, timeout)
    print(f'Work files: {directory}', flush=True)

    def expired(_signum, _frame):
        raise TimeoutError('generation deadline; no completed input published')

    def interrupted(_signum, _frame):
        # Let the active subprocess's finally block close its process group.
        signal.signal(signal.SIGTERM, signal.SIG_IGN)
        signal.signal(signal.SIGINT, signal.SIG_IGN)
        raise InterruptedError('generation interrupted; input incomplete')

    old_handler = signal.signal(signal.SIGALRM, expired)
    old_term = signal.signal(signal.SIGTERM, interrupted)
    old_int = signal.signal(signal.SIGINT, interrupted)
    signal.alarm(timeout)
    try:
        rows = zero_classes(inputs)
        require(inputs['expected_candidates'] <= MAX_CANDIDATES, 'candidate resource limit')
        require(not pilot_records or pilot_records < inputs['expected_candidates'],
                'a pilot must stop before the complete census')
        census = compare_streams(band_candidates(band_rows(inputs['constants'])), rows, F)
        (directory / 'preflight.json').write_text(json.dumps({
            'input': inputs, 'census': census, 'zero_classes': rows,
        }, indent=2) + '\n')
        print('Exact preflight: ' + json.dumps(census, sort_keys=True), flush=True)
        scanner_input(directory / 'input.txt', inputs)
        flags_code, flags = execution.run('gmp_flags', ['pkg-config', '--cflags', '--libs', 'gmp'],
                                         ceiling=30)
        require(flags_code == 0, 'GMP flags unavailable')
        compiler = shlex.split(os.environ.get('CC', 'cc'))
        executable = directory / 'scanner'
        execution.run('build', [*compiler, '-O3', '-std=c11', '-Wall', '-Wextra', '-Werror',
                      HOME / 'util/scanner.c', '-o', executable, *shlex.split(flags)], ceiling=60)
        raw_path = directory / 'case_2e55.tsv'
        accounting_path = directory / 'accounting.json'
        code, _ = execution.run('scan', [executable, H, cap, directory / 'input.txt',
                                raw_path, accounting_path, pilot_records], allowed=(0, 3, 4))
        if code == 4:
            status = incomplete(directory, inputs, 'bounded pilot stopped before census exhaustion')
            print('INCOMPLETE ' + json.dumps(incomplete_summary(status), sort_keys=True), flush=True)
            return 4
        ready = directory / 'ready'
        ready.mkdir()
        metadata, witnesses = ready / 'case_2e55.json', ready / 'case_2e55.tsv.gz'
        document = {'format': 'L369_BOUNDED_V2', 'input': inputs,
                    'accounting': load_json(accounting_path)}
        metadata.write_text(json.dumps(document, indent=2) + '\n')
        with raw_path.open('rb') as source, witnesses.open('wb') as target:
            with gzip.GzipFile(filename='', fileobj=target, mode='wb', mtime=0) as zipped:
                shutil.copyfileobj(source, zipped)
        replay_code, replay_text = execution.run('replay', [sys.executable, '-B',
            HOME / 'util/checker.py', '--manifest', metadata, '--certificates', witnesses,
            '--timeout', execution.remaining()], allowed=(0, 3))
        require(replay_code == code, 'discovery and replay completion status differ')
        replay = json.loads(replay_text)
        require(replay['candidate_offsets_sha256'] == census['candidate_offsets_sha256'],
                'replayed offsets differ from complete preflight')
        identity = {path.name: {'bytes': path.stat().st_size,
                               'sha256': hashlib.sha256(path.read_bytes()).hexdigest()}
                    for path in (metadata, witnesses)}
        (directory / 'delivery.json').write_text(json.dumps({
            'result': replay, 'identity': identity,
        }, indent=2) + '\n')
        execution.save()
        execution.remaining()
        destination.parent.mkdir(parents=True, exist_ok=True)
        # Never replace an old retained pair. A single same-filesystem rename
        # publishes both files only after exact replay; earlier failures leave
        # useful bytes in the original output work directory.
        require(not destination.exists(), 'destination appeared during generation')
        os.rename(ready, destination)
        signal.alarm(0)
        print(json.dumps({'published': str(destination), 'result': replay,
                          'identity': identity}, sort_keys=True), flush=True)
        return replay_code
    except (ValueError, OSError, EOFError, subprocess.SubprocessError, TypeError, KeyError) as error:
        signal.alarm(0)
        status = incomplete(directory, inputs, error)
        print('INCOMPLETE ' + json.dumps(incomplete_summary(status), sort_keys=True), file=sys.stderr)
        return 2
    finally:
        signal.alarm(0)
        signal.signal(signal.SIGALRM, old_handler)
        signal.signal(signal.SIGTERM, old_term)
        signal.signal(signal.SIGINT, old_int)
