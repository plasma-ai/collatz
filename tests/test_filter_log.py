"""Behavior tests for the captured-log filter's placeholder rules."""

from __future__ import annotations

import os
import pathlib
import subprocess
import sys

__all__ = ['test_account_name_is_replaced_only_as_a_whole_token']

_ROOT = pathlib.Path(__file__).resolve().parents[1]
_FILTER_LOG = _ROOT / 'campaign' / 'scripts' / 'ops' / 'filter_log.py'


def test_account_name_is_replaced_only_as_a_whole_token(
    tmp_path: pathlib.Path,
) -> None:
    """A bare account token becomes its placeholder; words that merely contain it stay."""
    # the account name is the home directory's last component; make it spell a
    # placeholder's letters so a careless replacement would corrupt the token
    home = tmp_path / 'home' / 'clone'
    home.mkdir(parents=True)
    log = tmp_path / 'capture.log'
    log.write_text(
        'drwxr-xr-x  5 clone staff 160 Oct  2 12:00 notes\n'
        'the checkout path became <clone> and the folder <campaign folder>\n'
        'clone_notes/clone-archive/clone.bak keep their names\n'
        '/private/var/clone/scratch is a path component\n'
        f'{home}/paper.pdf sits under the home directory\n',
        encoding='utf-8',
    )
    env = {**os.environ, 'HOME': str(home)}
    result = subprocess.run(
        [sys.executable, '-B', str(_FILTER_LOG), str(log)],
        capture_output=True,
        text=True,
        env=env,
        check=True,
    )
    assert "'<account>': 2" in result.stdout, result.stdout
    assert log.read_text(encoding='utf-8') == (
        'drwxr-xr-x  5 <account> staff 160 Oct  2 12:00 notes\n'
        'the checkout path became <clone> and the folder <campaign folder>\n'
        'clone_notes/clone-archive/clone.bak keep their names\n'
        '/private/var/<account>/scratch is a path component\n'
        '~/paper.pdf sits under the home directory\n'
    )
