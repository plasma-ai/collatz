#!/usr/bin/env python3
"""Bounded process controls; no numerical inputs, census or orbit computation.

Run this file directly. Optional --legacy-source PATH compares the post-spawn
receipt failure with a supplied historical execution.py. The outer test guard
always reaps its own fixtures, including the deliberately exposed old leak.
--report PATH retains source hashes, actual child identities and test outcomes.
"""

import argparse
import builtins
import hashlib
import importlib.util
import json
import os
import signal
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

SOURCE = Path(__file__).resolve().parent / 'util/execution.py'
LEGACY = None
OBSERVATIONS = []


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Execution


Execution = load(SOURCE, '_tested_execution')


def group_exists(pgid):
    try:
        os.killpg(pgid, 0)
    except ProcessLookupError:
        return False
    return True


class ExecutionTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory(prefix='h55_execution_control_')
        self.directory = Path(self.temporary.name)
        self.children = []
        self.record = {'test': self.id().split('.')[-1], 'children': []}
        self.real_popen = subprocess.Popen

    def spawn(self, *args, **kwargs):
        child = self.real_popen(*args, **kwargs)
        self.children.append(child)
        self.record['children'].append({'pid': child.pid, 'process_group': child.pid,
                                       'observed_unix_seconds': time.time()})
        return child

    def tearDown(self):
        try:
            # Deliberately independent from the runner being tested. The old
            # source and the injected cleanup failure may leave our fixture.
            for child, identity in zip(self.children, self.record['children']):
                try:
                    os.killpg(child.pid, signal.SIGKILL)
                except ProcessLookupError:
                    pass
                child.wait(timeout=2)
                deadline = time.monotonic() + 2
                while group_exists(child.pid) and time.monotonic() < deadline:
                    time.sleep(0.01)
                identity.update(returncode=child.returncode,
                                group_absent=not group_exists(child.pid))
                self.assertTrue(identity['group_absent'], 'test fixture group remains')
        finally:
            OBSERVATIONS.append(self.record)
            self.temporary.cleanup()

    def running_command(self):
        return [sys.executable, '-B', '-c', 'import time; time.sleep(8)']

    def assert_closed(self, execution):
        self.assertEqual(len(self.children), 1)
        child = self.children[0]
        self.assertIsNotNone(child.poll(), 'runner failed to reap its child')
        self.assertFalse(group_exists(child.pid), 'runner left its process group')
        self.assertTrue(execution.events[-1]['closed'])
        self.assertEqual(execution.events[-1]['custody'], 'closed')
        self.record['event'] = dict(execution.events[-1])

    def receipt_failure(self, execution_class, persistent=False):
        execution = execution_class(self.directory, 15)
        real_save = execution.save
        fired = False

        def save():
            nonlocal fired
            if execution.events and execution.events[-1].get('pid') is not None:
                if persistent or not fired:
                    fired = True
                    raise OSError('injected post-spawn receipt failure')
            real_save()

        with mock.patch.object(subprocess, 'Popen', self.spawn), \
                mock.patch.object(execution, 'save', save):
            with self.assertRaisesRegex(OSError, 'injected post-spawn'):
                execution.run('receipt_failure', self.running_command(), ceiling=3)
        self.assertTrue(fired)
        return execution

    def test_post_spawn_receipt_failure(self):
        self.assert_closed(self.receipt_failure(Execution))

    def test_persistent_receipt_failure(self):
        execution = self.receipt_failure(Execution, persistent=True)
        self.assert_closed(execution)
        stored = json.loads((self.directory / 'execution.json').read_text())['events'][-1]
        self.assertFalse(stored['closed'])
        self.assertEqual(stored['custody'], 'unknown')
        self.record['unwritable_final_receipt'] = stored

    def test_post_spawn_print_failure(self):
        execution = Execution(self.directory, 15)
        with mock.patch.object(subprocess, 'Popen', self.spawn), \
                mock.patch.object(builtins, 'print', side_effect=BrokenPipeError('injected print')):
            with self.assertRaisesRegex(BrokenPipeError, 'injected print'):
                execution.run('print_failure', self.running_command(), ceiling=3)
        self.assert_closed(execution)

    def test_post_spawn_signal_handler_exception(self):
        execution = Execution(self.directory, 15)
        real_save = execution.save
        fired = False

        def interrupted(_number, _frame):
            raise InterruptedError('injected post-spawn signal')

        def save():
            nonlocal fired
            if execution.events and execution.events[-1].get('pid') and not fired:
                fired = True
                os.kill(os.getpid(), signal.SIGTERM)
            real_save()

        old_handler = signal.signal(signal.SIGTERM, interrupted)
        try:
            with mock.patch.object(subprocess, 'Popen', self.spawn), \
                    mock.patch.object(execution, 'save', save):
                with self.assertRaisesRegex(InterruptedError, 'injected post-spawn signal'):
                    execution.run('signal_failure', self.running_command(), ceiling=3)
        finally:
            signal.signal(signal.SIGTERM, old_handler)
        self.assertTrue(fired)
        self.assert_closed(execution)

    def test_mask_failure_does_not_bypass_cleanup(self):
        execution = Execution(self.directory, 15)
        with mock.patch.object(subprocess, 'Popen', self.spawn), \
                mock.patch.object(builtins, 'print', side_effect=BrokenPipeError('injected print')), \
                mock.patch.object(signal, 'pthread_sigmask', side_effect=OSError('injected mask')):
            with self.assertRaisesRegex(OSError, 'injected mask'):
                execution.run('mask_failure', self.running_command(), ceiling=3)
        self.assert_closed(execution)

    def test_creation_failure_remains_unknown(self):
        execution = Execution(self.directory, 15)
        with mock.patch.object(subprocess, 'Popen', side_effect=OSError('injected creation')):
            with self.assertRaisesRegex(OSError, 'injected creation'):
                execution.run('creation_failure', self.running_command(), ceiling=3)
        event = json.loads((self.directory / 'execution.json').read_text())['events'][-1]
        self.assertIsNone(event['pid'])
        self.assertFalse(event['closed'])
        self.assertEqual(event['custody'], 'unknown')
        self.record['event'] = event

    def test_cleanup_failure_remains_unknown(self):
        execution = Execution(self.directory, 15)
        with mock.patch.object(subprocess, 'Popen', self.spawn), \
                mock.patch.object(execution, 'close_group', side_effect=OSError('injected custody')):
            with self.assertRaisesRegex(OSError, 'injected custody'):
                execution.run('custody_failure', [sys.executable, '-B', '-c', 'pass'], ceiling=3)
        event = json.loads((self.directory / 'execution.json').read_text())['events'][-1]
        self.assertFalse(event['closed'])
        self.assertEqual(event['custody'], 'unknown')
        self.assertIn('injected custody', event['cleanup_error'])
        self.record['event'] = event

    def test_exited_leader_with_live_group_member(self):
        execution = Execution(self.directory, 15)
        script = '''import os, signal, time
read_fd, write_fd = os.pipe()
if os.fork() == 0:
    os.close(read_fd)
    signal.signal(signal.SIGTERM, signal.SIG_IGN)
    os.write(write_fd, b'r')
    os.close(write_fd)
    time.sleep(8)
    os._exit(0)
os.close(write_fd)
os.read(read_fd, 1)
os._exit(0)
'''
        with mock.patch.object(subprocess, 'Popen', self.spawn):
            code, _ = execution.run('exited_leader', [sys.executable, '-B', '-c', script], ceiling=3)
        self.assertEqual(code, 0)
        self.assert_closed(execution)

    def test_successful_api_and_allowed_exit(self):
        execution = Execution(self.directory, 15)
        with mock.patch.object(subprocess, 'Popen', self.spawn):
            code, text = execution.run('allowed_exit', [sys.executable, '-B', '-c',
                'print("fixture output"); raise SystemExit(2)'], allowed=(2,), ceiling=3)
        self.assertEqual((code, text), (2, 'fixture output\n'))
        self.assert_closed(execution)

    def test_legacy_gap_witness(self):
        if LEGACY is None:
            self.skipTest('no historical source supplied')
        execution = self.receipt_failure(load(LEGACY, '_legacy_execution'))
        self.assertEqual(len(self.children), 1)
        child = self.children[0]
        self.assertIsNone(child.poll(), 'historical source no longer distinguishes the gap')
        self.assertTrue(group_exists(child.pid))
        self.record['gap_observed_before_test_guard_cleanup'] = True
        self.record['event'] = dict(execution.events[-1])


def main():
    global LEGACY
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--legacy-source', type=Path)
    parser.add_argument('--report', type=Path)
    args = parser.parse_args()
    LEGACY = args.legacy_source
    started = time.monotonic()
    result = unittest.TextTestRunner(verbosity=2).run(
        unittest.defaultTestLoader.loadTestsFromTestCase(ExecutionTests))
    report = {'scope': 'non-mathematical process/custody controls',
              'source_sha256': hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
              'legacy_source_sha256': hashlib.sha256(LEGACY.read_bytes()).hexdigest() if LEGACY else None,
              'tests': result.testsRun, 'skipped': len(result.skipped),
              'failures': len(result.failures), 'errors': len(result.errors),
              'wall_seconds': time.monotonic() - started, 'observations': OBSERVATIONS}
    if args.report:
        args.report.write_text(json.dumps(report, sort_keys=True, indent=2) + '\n')
    print(json.dumps(report, sort_keys=True))
    return 0 if result.wasSuccessful() else 1


if __name__ == '__main__':
    sys.exit(main())
