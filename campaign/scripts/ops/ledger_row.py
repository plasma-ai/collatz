#!/usr/bin/env python3
"""Append one row to LEDGER.md's run table and one event to ledger.jsonl,
both stamped with a `date -u` the script runs itself (campaign/guides/
captain.md "Spend rules": the row is entered before the paid command and
completed afterwards with a second row or an edit in place).

Usage: ledger_row.py <captain folder> <row cells as JSON list of 9 strings> <event JSON object>

The captain's folder is the private folder the captain keeps the run's records
in (outside the clone); the ledger lives at <captain folder>/ledger/LEDGER.md
and ledger.jsonl beside it. When LEDGER.md does not exist it is created with
the header, the columns of the spend rules and the end marker; rows are
inserted above the marker. The row's first cell
(the full UTC stamp, `%Y-%m-%dT%H:%M:%SZ`; a run lasting weeks makes a
time-only cell ambiguous) is filled in by the script; pass the nine cells
after it:
node, run, armed, spent, overshoot, preflight, cumulative, headroom, notes.
There is no provider-reading cell: the spend record is the engine's estimates
alone and no billing reading is taken. The event object gets a "t" field.
Exit 2 names a wrong cell count or a ledger without exactly one end marker
on stderr.
"""

import json
import os
import subprocess
import sys

MARKER = '<!-- ledger rows end -->'
HEADER = (
    """# Campaign ledger (private; nothing here enters the repository)

Procedure: `campaign/guides/captain.md`. Times are UTC from `date -u` at the
moment of the record. Every dollar figure is the engine's or the harness's
token-price estimate, never a billed figure, and no provider billing reading
is taken; startup preflights are unknown, not zero, and excluded from every
total. Paths: `<clone>` is the run clone, `<captain folder>` is this folder.

## Runs and probes

| UTC | node | run | armed max-cost / reserve | spent (run end row) | overshoot | preflight | cumulative | headroom against the campaign cap | notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
"""
    + MARKER
    + """

## Candidate

## Preconditions

## Environment record

## Findings log

## Closeout
"""
)

captain, cells_json, event_json = sys.argv[1:4]
cells = json.loads(cells_json)
event = json.loads(event_json)
if len(cells) != 9:
    print(
        f'ledger_row: 9 cells expected after the UTC stamp, got {len(cells)}',
        file=sys.stderr,
    )
    sys.exit(2)

stamp = subprocess.run(
    ['date', '-u', '+%Y-%m-%dT%H:%M:%SZ'], capture_output=True, text=True
).stdout.strip()
row = '| ' + ' | '.join([stamp, *cells]) + ' |\n'

ledger_dir = os.path.join(captain, 'ledger')
os.makedirs(ledger_dir, exist_ok=True)
path = os.path.join(ledger_dir, 'LEDGER.md')
if not os.path.exists(path):
    with open(path, 'w') as fh:
        fh.write(HEADER)
with open(path) as fh:
    text = fh.read()
if text.count(MARKER) != 1:
    print(
        f'ledger_row: {path} needs exactly one end marker, found {text.count(MARKER)}',
        file=sys.stderr,
    )
    sys.exit(2)
head, tail = text.split(MARKER)
head = head.rstrip('\n') + '\n' + row
with open(path, 'w') as fh:
    fh.write(head + MARKER + tail)

event = {'t': stamp, **event}
with open(os.path.join(ledger_dir, 'ledger.jsonl'), 'a') as fh:
    fh.write(json.dumps(event) + '\n')
print(f'ledger row at {stamp}: {cells[0]} | {cells[1]} | {cells[2]}')
