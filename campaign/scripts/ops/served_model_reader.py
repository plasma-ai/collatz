#!/usr/bin/env python3
"""The served model, the requested effort and the turn counts of a node's
Claude steps, read from the session transcripts the harness writes for the
node worktree (campaign/guides/captain.md "Records and closeout", the receipt
contract: the steps that ran with observed agent, model and effort).

The configured model of a step is what the commission asked for; the served
model is what answered (campaign/guides/operations.md "Observation and
resources": configured and served models are different facts). This script
reads them apart for any node worktree.

Where the transcripts are: the harness keeps one folder per working
directory under `~/.claude/projects/`, named after the absolute path of that
directory with every character that is not a letter or a digit replaced by a
dash, and one `.jsonl` transcript per session in it. The folder name is
computed from the path given, so a node whose clone has since been retired
is still readable. The path itself need not exist.

What is read, per transcript: the first and last row timestamps (the session
start and end), the number of assistant turns, the served model of each
assistant turn (`message.model`), the requested effort (`effort`, with
`perTurnEffort` kept in the JSON output), the turns that belong to a
subagent (`isSidechain`), and the harness version. Totals follow the table.
When the node directory holds a `.session` file, the session it names is
marked `*`: that is the transcript of the node's current or last Claude
step. A transcript whose rows record a different working directory is called
out under the table.

Nothing under `~/.claude/` is written, created or renamed: every file there
is opened for reading only. Nothing machine-specific is written into this
file: the home directory comes from the environment and the worktree and
projects directory are arguments.

Usage: served_model_reader.py <node worktree path> [<claude projects dir>] [--json]

Exit codes:
  0  at least one transcript was read
  2  bad arguments, or the projects directory cannot be listed
  3  no project folder for this worktree, or the folder holds no transcript
"""

import argparse
import collections
import glob
import json
import os
import re
import sys

HOME = os.path.expanduser('~')

parser = argparse.ArgumentParser(add_help=True)
parser.add_argument('worktree', help='the node worktree path (it need not exist)')
parser.add_argument(
    'projects',
    nargs='?',
    default=os.path.join(HOME, '.claude', 'projects'),
    help='the harness projects directory (default ~/.claude/projects)',
)
parser.add_argument('--json', action='store_true', dest='as_json')
args = parser.parse_args()


def tilde(path):
    """The path with the home directory written as ~, for printed output."""
    if path == HOME:
        return '~'
    if path.startswith(HOME + os.sep):
        return '~' + path[len(HOME) :]
    return path


def short(stamp):
    """An ISO timestamp cut to whole seconds, for the table."""
    if not stamp:
        return '-'
    text = str(stamp)
    return text[:19] + 'Z' if len(text) >= 19 else text


def counted(counter):
    """A counter as `name (n)` pairs, the largest first."""
    if not counter:
        return '-'
    return ', '.join('%s (%d)' % (name, count) for name, count in counter.most_common())


def read_transcript(path):
    """One transcript's rows, reading the file once."""
    seen = collections.Counter()
    models = collections.Counter()
    efforts = collections.Counter()
    per_turn = collections.Counter()
    versions = collections.Counter()
    stamps = []
    assistant_stamps = []
    rows = 0
    unparsed = 0
    turns = 0
    sidechain = 0
    cwd = None
    branch = None
    with open(path, errors='replace') as handle:
        for line in handle:
            line = line.strip()
            if not line:
                continue
            rows += 1
            try:
                record = json.loads(line)
            except ValueError:
                unparsed += 1
                continue
            if not isinstance(record, dict):
                unparsed += 1
                continue
            seen[str(record.get('type'))] += 1
            stamp = record.get('timestamp')
            if stamp:
                stamps.append(str(stamp))
            if record.get('version'):
                versions[str(record['version'])] += 1
            cwd = record.get('cwd') or cwd
            branch = record.get('gitBranch') or branch
            if record.get('type') != 'assistant':
                continue
            turns += 1
            message = record.get('message')
            message = message if isinstance(message, dict) else {}
            models[str(message.get('model') or 'model not named')] += 1
            efforts[str(record.get('effort') or 'no effort recorded')] += 1
            per_turn[str(record.get('perTurnEffort') or 'no effort recorded')] += 1
            if record.get('isSidechain'):
                sidechain += 1
            if stamp:
                assistant_stamps.append(str(stamp))
    return {
        'session': os.path.basename(path)[: -len('.jsonl')],
        'file': tilde(path),
        'rows': rows,
        'unparsed_rows': unparsed,
        'row_types': dict(seen),
        'start': min(stamps) if stamps else None,
        'end': max(stamps) if stamps else None,
        'assistant_turns': turns,
        'subagent_turns': sidechain,
        'first_assistant': min(assistant_stamps) if assistant_stamps else None,
        'last_assistant': max(assistant_stamps) if assistant_stamps else None,
        'models': dict(models),
        'effort': dict(efforts),
        'per_turn_effort': dict(per_turn),
        'cli_versions': sorted(versions),
        'cwd': tilde(cwd) if cwd else None,
        'branch': branch,
    }


worktree = os.path.normpath(os.path.abspath(args.worktree))
folder = os.path.join(args.projects, re.sub(r'[^A-Za-z0-9]', '-', worktree))
report = {
    'worktree': tilde(worktree),
    'worktree_on_disk': os.path.isdir(worktree),
    'project_folder': tilde(folder),
    'dot_session': None,
    'current_session': None,
    'transcripts': [],
    'totals': {},
}

if not os.path.isdir(args.projects):
    print(
        'no projects directory at %s' % tilde(os.path.abspath(args.projects)),
        file=sys.stderr,
    )
    sys.exit(2)

# The node directory's .session file names the node's Claude session; it is
# read as text, so any shape that carries the id marks the transcript.
node_dir = os.path.join(worktree, '.fractal', os.path.basename(worktree))
dot_session = os.path.join(node_dir, '.session')
dot_text = ''
if os.path.isfile(dot_session):
    report['dot_session'] = tilde(dot_session)
    with open(dot_session, errors='replace') as handle:
        dot_text = handle.read()

transcripts = []
for path in sorted(glob.glob(os.path.join(folder, '*.jsonl'))):
    entry = read_transcript(path)
    entry['current'] = bool(dot_text) and entry['session'] in dot_text
    if entry['current']:
        report['current_session'] = entry['session']
    transcripts.append(entry)
transcripts.sort(key=lambda entry: (entry['start'] or '', entry['session']))
report['transcripts'] = transcripts

totals_models = collections.Counter()
totals_effort = collections.Counter()
for entry in transcripts:
    totals_models.update(entry['models'])
    totals_effort.update(entry['effort'])
report['totals'] = {
    'transcripts': len(transcripts),
    'assistant_turns': sum(entry['assistant_turns'] for entry in transcripts),
    'subagent_turns': sum(entry['subagent_turns'] for entry in transcripts),
    'models': dict(totals_models),
    'effort': dict(totals_effort),
}

if args.as_json:
    print(json.dumps(report, indent=2, sort_keys=True))
    sys.exit(0 if transcripts else 3)

print(
    'node worktree:  %s%s'
    % (report['worktree'], '' if report['worktree_on_disk'] else ' (not on disk)')
)
print(
    'project folder: %s%s'
    % (report['project_folder'], '' if os.path.isdir(folder) else ' (no such folder)')
)
if report['dot_session']:
    print(
        'session file:   %s names %s'
        % (report['dot_session'], report['current_session'] or 'no transcript here')
    )
if not transcripts:
    print('no transcript for this worktree')
    sys.exit(3)

header = (
    'session',
    'start (UTC)',
    'end (UTC)',
    'turns',
    'sub',
    'served model (turns)',
    'effort (turns)',
    'harness',
)
table = [header]
for entry in transcripts:
    table.append(
        (
            entry['session'] + (' *' if entry['current'] else ''),
            short(entry['start']),
            short(entry['end']),
            str(entry['assistant_turns']),
            str(entry['subagent_turns']),
            counted(collections.Counter(entry['models'])),
            counted(collections.Counter(entry['effort'])),
            ', '.join(entry['cli_versions']) or '-',
        )
    )
table.append(
    (
        'totals (%d)' % report['totals']['transcripts'],
        '',
        '',
        str(report['totals']['assistant_turns']),
        str(report['totals']['subagent_turns']),
        counted(totals_models),
        counted(totals_effort),
        '',
    )
)
widths = [max(len(row[column]) for row in table) for column in range(len(header))]
for index, row in enumerate(table):
    print(
        '  '.join(
            cell.ljust(widths[column]) for column, cell in enumerate(row)
        ).rstrip()
    )
    if index == 0:
        print('  '.join('-' * width for width in widths))
if report['current_session']:
    print("* the session the node's .session file names")
for entry in transcripts:
    if entry['cwd'] and entry['cwd'] != report['worktree']:
        print(
            'note: session %s records the working directory %s, not the worktree given'
            % (entry['session'], entry['cwd'])
        )
    if entry['unparsed_rows']:
        print(
            'note: session %s has %d rows that are not JSON objects; they were skipped'
            % (entry['session'], entry['unparsed_rows'])
        )
sys.exit(0)
