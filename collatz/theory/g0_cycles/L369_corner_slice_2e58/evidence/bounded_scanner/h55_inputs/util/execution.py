"""Bound one subprocess at a time and retain its identity and actual return."""

import json
import os
import signal
import subprocess
import time
from pathlib import Path


class Execution:
    def __init__(self, directory, seconds):
        self.directory = Path(directory)
        self.directory.mkdir(parents=True, exist_ok=True)
        self.started = time.monotonic()
        self.launched_unix_seconds = time.time()
        self.timeout_seconds = seconds
        self.deadline = self.started + seconds
        self.events = []
        self.environment = os.environ.copy()
        for key in ('VIRTUAL_ENV', 'UV_PROJECT', 'UV_PROJECT_ENVIRONMENT',
                    'UV_WORKING_DIR', 'UV_NO_PROJECT'):
            self.environment.pop(key, None)
        self.save()

    def remaining(self):
        seconds = int(self.deadline - time.monotonic())
        if seconds < 1:
            raise TimeoutError('execution deadline exhausted')
        return min(seconds, 3600)

    def save(self):
        (self.directory / 'execution.json').write_text(json.dumps({
            'supervisor_pid': os.getpid(), 'parallel_workers': 1,
            'launched_unix_seconds': self.launched_unix_seconds,
            'timeout_seconds': self.timeout_seconds,
            'elapsed_seconds': time.monotonic() - self.started, 'events': self.events,
        }, indent=2) + '\n')

    def run(self, name, command, allowed=(0,), ceiling=3600):
        seconds = min(self.remaining(), ceiling)
        command = ['nice', '-n', '10', *map(str, command)]
        stdout_path = self.directory / f'{name}.stdout.txt'
        stderr_path = self.directory / f'{name}.stderr.txt'
        started = time.monotonic()
        with stdout_path.open('w') as stdout, stderr_path.open('w') as stderr:
            process = subprocess.Popen(command, stdout=stdout, stderr=stderr,
                                       env=self.environment, start_new_session=True)
            event = {'name': name, 'pid': process.pid, 'process_group': process.pid,
                     'launched_unix_seconds': time.time(), 'timeout_seconds': seconds,
                     'command': command, 'returncode': None, 'closed': False}
            self.events.append(event)
            self.save()
            print(f'{name}: PID {process.pid}, timeout {seconds}s', flush=True)
            try:
                code = process.wait(timeout=seconds)
            finally:
                if process.poll() is None:
                    try:
                        os.killpg(process.pid, signal.SIGTERM)
                    except ProcessLookupError:
                        pass
                    try:
                        process.wait(timeout=2)
                    except subprocess.TimeoutExpired:
                        os.killpg(process.pid, signal.SIGKILL)
                        process.wait()
                event.update({'returncode': process.returncode,
                              'elapsed_seconds': time.monotonic() - started,
                              'closed': process.poll() is not None})
                self.save()
        if code not in allowed:
            raise ValueError(f'{name} exited {code}: {stderr_path.read_text()[-2000:]}')
        print(f'{name}: exit {code}, {event["elapsed_seconds"]:.3f}s', flush=True)
        return code, stdout_path.read_text()
