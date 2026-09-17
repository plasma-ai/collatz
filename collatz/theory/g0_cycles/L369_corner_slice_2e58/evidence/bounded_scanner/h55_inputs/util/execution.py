"""Run one subprocess group and retain its identity and actual disposition.

Every post-spawn operation is inside the cleanup boundary. ``closed`` means
the direct child was reaped and its dedicated process group was observed
absent. Failed creation/custody or unobserved group closure stays unknown.
Cleanup allows two seconds for TERM and two more for KILL. A failed receipt
write cannot bypass cleanup or certify closure. A stop file that exists before
a launch stops the run there; the interrupted work stays incomplete.
"""

import json
import os
import signal
import subprocess
import time
from pathlib import Path


class Execution:
    def __init__(self, directory, stop_file=None):
        self.directory = Path(directory)
        self.directory.mkdir(parents=True, exist_ok=True)
        self.started = time.monotonic()
        self.launched_unix_seconds = time.time()
        self.stop_file = None if stop_file is None else Path(stop_file)
        self.stopped = False
        self.events = []
        self.environment = os.environ.copy()
        for key in ('VIRTUAL_ENV', 'UV_PROJECT', 'UV_PROJECT_ENVIRONMENT',
                    'UV_WORKING_DIR', 'UV_NO_PROJECT'):
            self.environment.pop(key, None)
        self.save()

    def save(self):
        (self.directory / 'execution.json').write_text(json.dumps({
            'supervisor_pid': os.getpid(), 'parallel_workers': 1,
            'launched_unix_seconds': self.launched_unix_seconds,
            'stop_file': None if self.stop_file is None else str(self.stop_file),
            'stopped': self.stopped,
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
        # Closure grace after a stop or an abnormal exit; it bounds no mathematics.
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

    def run(self, name, command, allowed=(0,)):
        if self.stop_file is not None and self.stop_file.exists():
            self.stopped = True
            self.save()
            raise InterruptedError('stop-file')
        command = ['nice', '-n', '10', *map(str, command)]
        stdout_path = self.directory / f'{name}.stdout.txt'
        stderr_path = self.directory / f'{name}.stderr.txt'
        started = time.monotonic()
        with stdout_path.open('w') as stdout, stderr_path.open('w') as stderr:
            event = {'name': name, 'pid': None, 'process_group': None,
                     'launched_unix_seconds': time.time(),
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
                print(f'{name}: PID {process.pid}', flush=True)
                code = process.wait()
            except BaseException as error:
                event['error'] = f'{type(error).__name__}: {error}'
                raise
            finally:
                # Delay installed TERM/INT exceptions until bounded cleanup
                # and the final receipt attempt have completed.
                previous_mask = None
                try:
                    previous_mask = signal.pthread_sigmask(
                        signal.SIG_BLOCK, {signal.SIGTERM, signal.SIGINT})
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
