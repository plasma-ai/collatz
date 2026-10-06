"""Behavior tests for the ledger row writer over a private captain folder."""

from __future__ import annotations

import json
import pathlib
import subprocess
import sys

import pytest

__all__ = [
    'test_rows_are_inserted_above_the_end_marker_in_order',
    'test_a_bad_input_is_refused_and_the_ledger_is_left_alone',
]

_ROOT = pathlib.Path(__file__).resolve().parents[1]
_LEDGER_ROW = _ROOT / 'campaign' / 'scripts' / 'ops' / 'ledger_row.py'
_MARKER = '<!-- ledger rows end -->'
_CELLS = ['E0001-root', 'run 1', '$40 / $4', '', '', '', '$12', '$188', 'armed']


def _run(captain: pathlib.Path, cells: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [
            sys.executable,
            '-B',
            str(_LEDGER_ROW),
            str(captain),
            json.dumps(cells),
            json.dumps({'kind': 'arm', 'node': cells[0]}),
        ],
        capture_output=True,
        text=True,
        check=False,
    )


def test_rows_are_inserted_above_the_end_marker_in_order(
    tmp_path: pathlib.Path,
) -> None:
    """The first call creates the ledger; every row lands above the marker, oldest first."""
    first = _run(tmp_path, _CELLS)
    second = _run(tmp_path, [*_CELLS[:1], 'run 1 end', *_CELLS[2:]])
    assert (first.returncode, second.returncode) == (0, 0), first.stderr + second.stderr
    text = (tmp_path / 'ledger' / 'LEDGER.md').read_text(encoding='utf-8')
    head, tail = text.split(_MARKER)
    rows = [line for line in head.splitlines() if line.startswith('| 20')]
    assert [row.split(' | ')[2] for row in rows] == ['run 1', 'run 1 end']
    assert tail.startswith('\n\n## Candidate')
    events = (tmp_path / 'ledger' / 'ledger.jsonl').read_text(encoding='utf-8')
    assert [json.loads(line)['kind'] for line in events.splitlines()] == ['arm', 'arm']
    assert all('t' in json.loads(line) for line in events.splitlines())


@pytest.mark.parametrize(
    ('cells', 'markers', 'message'),
    [
        (_CELLS[:8], 1, 'ledger_row: 9 cells expected after the UTC stamp, got 8'),
        (_CELLS, 2, 'needs exactly one end marker, found 2'),
    ],
)
def test_a_bad_input_is_refused_and_the_ledger_is_left_alone(
    tmp_path: pathlib.Path,
    cells: list[str],
    markers: int,
    message: str,
) -> None:
    """A wrong cell count or a ledger without exactly one marker exits 2 and writes nothing."""
    ledger = tmp_path / 'ledger' / 'LEDGER.md'
    ledger.parent.mkdir()
    before = '# ledger\n\n| UTC |\n| --- |\n' + f'{_MARKER}\n' * markers
    ledger.write_text(before, encoding='utf-8')
    result = _run(tmp_path, cells)
    assert result.returncode == 2, result.stdout + result.stderr
    assert result.stdout == ''
    assert result.stderr.count('\n') == 1
    assert message in result.stderr
    assert ledger.read_text(encoding='utf-8') == before
    assert not (tmp_path / 'ledger' / 'ledger.jsonl').exists()
