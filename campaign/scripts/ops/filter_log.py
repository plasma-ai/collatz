#!/usr/bin/env python3
"""Rewrite machine paths, the committer address and the account name in a
captured log in place (campaign/guides/captain.md "Records and closeout",
hygiene).

Tool-written JSON receipts are kept as the tool wrote them; only hand-captured
logs and stdout/stderr captures pass through here. The path rules run first,
the longest path first, so that a captain's folder under the clone becomes
`<captain folder>` before the clone rule reaches it and the clone becomes
`<clone>` before the home directory becomes `~`; the other-worktree rule
follows the path rules, and the home, committer and account rules come last,
the account name replaced only as a whole token.

Nothing machine-specific is written into this file: every pattern is derived
from the arguments and the environment. The home directory comes from
`os.path.expanduser`; the login account token is the home directory's last
component; the committer address is read from the clone's git config; the
clone, captain's folder and working checkout come from `--clone`, `--captain`
and `--repo` or the environment variables `RUN_CLONE`, `RUN_CAPTAIN` and
`RUN_REPO`. An empty value means the rule does not apply: without a clone path
no clone or committer rule applies, without a captain's folder path no
captain's-folder rule applies, and the working checkout is optional.

Any other directory beside the clone (another checkout under the clone's
parent directory, such as a process-table row of another campaign's node
would carry) becomes `<other worktree>`: the pattern is the clone's parent
directory followed by one path component, derived from the clone path given,
never written here. The rule is skipped when the clone sits directly under
the home directory, whose other children are the account's own folders and
not checkouts.

Usage: filter_log.py [--clone <path>] [--captain <path>] [--repo <path>] <file> [<file>...]
"""

import os
import re
import subprocess
import sys

HOME = os.path.expanduser('~')
ACCOUNT = os.path.basename(HOME)

args = sys.argv[1:]
clone = os.environ.get('RUN_CLONE', '')
captain = os.environ.get('RUN_CAPTAIN', '')
repo = os.environ.get('RUN_REPO', '')
while args[:1] in (['--clone'], ['--captain'], ['--repo']):
    if args[0] == '--clone':
        clone = args[1]
    elif args[0] == '--captain':
        captain = args[1]
    else:
        repo = args[1]
    args = args[2:]
# A leading option this script does not know is refused loudly rather than read
# as a file name, which would also drop every option after it (a stale
# `--campaign` from before the captain's-folder rename is the case in point).
if args and args[0].startswith('--'):
    print(
        f'filter_log.py: unknown option {args[0]}; the options are --clone, --captain and --repo',
        file=sys.stderr,
    )
    sys.exit(2)

PATHS = []
committer = ''
other_worktree = None
if clone:
    clone = os.path.abspath(clone.rstrip('/'))
    PATHS.append((clone, '<clone>'))
    committer = subprocess.run(
        ['git', '-C', clone, 'config', 'user.email'], capture_output=True, text=True
    ).stdout.strip()
    # Any other checkout beside the clone: the pattern is derived from the
    # clone's parent directory; the clone itself is replaced by the path rules
    # first. Skipped for a clone directly under the home directory.
    if os.path.dirname(clone) != HOME:
        other_worktree = re.compile(
            re.escape(os.path.dirname(clone) + '/') + r'[^/\s"\']+'
        )
if captain:
    PATHS.append((os.path.abspath(captain.rstrip('/')), '<captain folder>'))
if repo:
    PATHS.append((os.path.abspath(repo.rstrip('/')), '<repo>'))
# The longest path first, so a folder nested under another is named before
# the enclosing rule reaches it.
PATHS.sort(key=lambda sub: len(sub[0]), reverse=True)
TAIL = [(HOME, '~')]
if committer:
    TAIL.append((committer, '<committer address>'))
# `ls -la` and `ps` captures carry the login account name bare; after the
# path rules above, any occurrence left is that token. It is replaced only as
# a whole token, bounded by whitespace, quotes, slashes or punctuation other
# than the characters that extend a name, so an account name that spells a
# placeholder's or another word's letters never corrupts it.
ACCOUNT_TOKEN = re.compile(r'(?<![\w<>~.-])' + re.escape(ACCOUNT) + r'(?![\w<>~.-])')

for path in args:
    # A caller may pass an optional product or an unmatched glob; skip it.
    if not os.path.isfile(path):
        print(f'{path.rsplit("/", 1)[-1]}: not a file, skipped')
        continue
    with open(path, 'rb') as fh:
        data = fh.read()
    text = data.decode('utf-8', errors='surrogateescape')
    hits = {}
    for old, new in PATHS:
        n = text.count(old)
        if n:
            hits[new] = n
            text = text.replace(old, new)
    if other_worktree is not None:
        text, n = other_worktree.subn('<other worktree>', text)
        if n:
            hits['<other worktree>'] = n
    for old, new in TAIL:
        n = text.count(old)
        if n:
            hits[new] = n
            text = text.replace(old, new)
    text, n = ACCOUNT_TOKEN.subn('<account>', text)
    if n:
        hits['<account>'] = n
    with open(path, 'wb') as fh:
        fh.write(text.encode('utf-8', errors='surrogateescape'))
    print(f'{path.rsplit("/", 1)[-1]}: {hits if hits else "no machine path found"}')
