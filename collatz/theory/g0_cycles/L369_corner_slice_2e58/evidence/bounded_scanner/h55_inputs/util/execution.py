"""Bound one subprocess group and retain its identity and actual disposition.

Every post-spawn operation is inside the cleanup boundary. ``closed`` means
the direct child was reaped and its dedicated process group was observed
absent. Failed creation/custody or unobserved group closure stays unknown.
Cleanup allows two seconds for TERM and two more for KILL, beyond the job
deadline. A failed receipt write cannot bypass cleanup or certify closure.
"""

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

    @staticmethod
    def group_exists(process_group):
        try:
            os.killpg(process_group, 0)
        except ProcessLookupError:
            return False
        return True

    @classmethod
    def close_group(cls, process):
        # A leader that already exited may have left live group members.
        for signum in (signal.SIGTERM, signal.SIGKILL):
            try:
                os.killpg(process.pid, signum)
            except ProcessLookupError:
                pass
            deadline = time.monotonic() + 2
            while True:
                reaped = process.poll() is not None
                if reaped and not cls.group_exists(process.pid):
                    return
                if time.monotonic() >= deadline:
                    break
                time.sleep(0.01)
        raise TimeoutError('child/process-group closure unobserved after TERM/KILL')

    def run(self, name, command, allowed=(0,), ceiling=3600):
        seconds = min(self.remaining(), ceiling)
        command = ['nice', '-n', '10', *map(str, command)]
        stdout_path = self.directory / f'{name}.stdout.txt'
        stderr_path = self.directory / f'{name}.stderr.txt'
        started = time.monotonic()
        with stdout_path.open('w') as stdout, stderr_path.open('w') as stderr:
            event = {'name': name, 'pid': None, 'process_group': None,
                     'launched_unix_seconds': time.time(), 'timeout_seconds': seconds,
                     'command': command, 'returncode': None, 'closed': False,
                     'custody': 'unknown'}
            self.events.append(event)
            # Persist an honest unknown before attempting creation. If Popen
            # raises without returning a handle, custody cannot be established.
            self.save()
            process = None
            try:
                process = subprocess.Popen(command, stdout=stdout, stderr=stderr,
                                           env=self.environment, start_new_session=True)
                event.update(pid=process.pid, process_group=process.pid)
                self.save()
                print(f'{name}: PID {process.pid}, timeout {seconds}s', flush=True)
                code = process.wait(timeout=seconds)
            except BaseException as error:
                event['error'] = f'{type(error).__name__}: {error}'
                raise
            finally:
                # Delay installed TERM/INT/ALRM exceptions until bounded
                # cleanup and the final receipt attempt have completed.
                previous_mask = None
                try:
                    previous_mask = signal.pthread_sigmask(
                        signal.SIG_BLOCK, {signal.SIGTERM, signal.SIGINT, signal.SIGALRM})
                finally:
                    try:
                        try:
                            if process is not None:
                                self.close_group(process)
                                event.update(pid=process.pid, process_group=process.pid,
                                             returncode=process.returncode, closed=True,
                                             custody='closed')
                        except BaseException as error:
                            event['cleanup_error'] = f'{type(error).__name__}: {error}'
                            raise
                        finally:
                            event['elapsed_seconds'] = time.monotonic() - started
                            self.save()
                    finally:
                        if previous_mask is not None:
                            signal.pthread_sigmask(signal.SIG_SETMASK, previous_mask)
        if code not in allowed:
            raise ValueError(f'{name} exited {code}: {stderr_path.read_text()[-2000:]}')
        print(f'{name}: exit {code}, {event["elapsed_seconds"]:.3f}s', flush=True)
        return code, stdout_path.read_text()
