"""Check that changed Lean files differ only in their comments.

The coverage rule of ``wiki/verification.md`` treats an edit to a ``.lean`` file
that changes only its comments as mechanical maintenance. This script verifies
such an edit: it strips the comments from each changed file at two revisions
(line comments, block comments and doc comments, nested blocks included; string
and character literals are left alone) and compares what remains, ignoring
trailing whitespace and blank lines. The ordinary gate's rebuild confirms the
rest.

Usage, from the repository root:

    python3 scripts/lean_comment_only.py <base-revision> [<head-revision>]

``<head-revision>`` defaults to the working tree. Every changed ``.lean`` file
is printed with ``comment-only`` or ``code changed``; the exit status is 0 when
every changed Lean file is comment-only, 1 otherwise, 2 on a usage error.
"""

from __future__ import annotations

import argparse
import pathlib
import subprocess
import sys

__all__ = ['strip_lean_comments', 'code_lines', 'comment_only']

_IDENT_CHARS = set('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_.?!')


def strip_lean_comments(text: str) -> str:
    """Return ``text`` with its Lean comments removed and everything else kept.

    Line comments run from ``--`` to the end of the line; block comments run
    from ``/-`` (``/--`` and ``/-!`` included) to the matching ``-/`` and nest.
    Comment markers inside string literals and character literals are text.
    """
    out: list[str] = []
    i = 0
    n = len(text)
    depth = 0
    while i < n:
        c = text[i]
        if depth:
            if text.startswith('/-', i):
                depth += 1
                i += 2
            elif text.startswith('-/', i):
                depth -= 1
                i += 2
            else:
                if c == '\n':
                    out.append('\n')
                i += 1
            continue
        if text.startswith('/-', i):
            depth = 1
            i += 2
            continue
        if text.startswith('--', i):
            end = text.find('\n', i)
            i = n if end < 0 else end
            continue
        if c == '"':
            j = i + 1
            while j < n and text[j] != '"':
                j += 2 if text[j] == '\\' else 1
            out.append(text[i : min(j + 1, n)])
            i = j + 1
            continue
        if c == "'" and (i == 0 or text[i - 1] not in _IDENT_CHARS):
            # a character literal: 'x' or an escape such as '\n' or '\x41'
            j = i + 1
            if j < n and text[j] == '\\':
                j += 2
                while j < n and text[j] != "'" and text[j] != '\n':
                    j += 1
            else:
                j += 1
            if j < n and text[j] == "'":
                out.append(text[i : j + 1])
                i = j + 1
                continue
        out.append(c)
        i += 1
    return ''.join(out)


def code_lines(text: str) -> list[str]:
    """The comment-free lines of ``text``, right-stripped, blank lines dropped."""
    return [line.rstrip() for line in strip_lean_comments(text).split('\n') if line.strip()]


def comment_only(before: str, after: str) -> bool:
    """True when ``before`` and ``after`` differ only in comments."""
    return code_lines(before) == code_lines(after)


def _git(root: pathlib.Path, *args: str) -> str:
    return subprocess.run(
        ['git', *args], cwd=root, capture_output=True, text=True, check=True
    ).stdout


def _changed_lean_files(root: pathlib.Path, base: str, head: str | None) -> list[str]:
    args = ['diff', '--name-only', base] + ([head] if head else []) + ['--', '*.lean']
    return [line for line in _git(root, *args).split('\n') if line]


def _text_at(root: pathlib.Path, revision: str | None, path: str) -> str:
    if revision is None:
        file = root / path
        return file.read_text(encoding='utf-8') if file.exists() else ''
    try:
        return _git(root, 'show', f'{revision}:{path}')
    except subprocess.CalledProcessError:
        return ''


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    parser.add_argument('base', help='the revision the change starts from')
    parser.add_argument('head', nargs='?', help='the revision to compare (default: the working tree)')
    parser.add_argument(
        '--root', default='.', help='the repository root (default: the current directory)'
    )
    args = parser.parse_args(argv)
    root = pathlib.Path(args.root).resolve()
    try:
        files = _changed_lean_files(root, args.base, args.head)
    except subprocess.CalledProcessError as error:
        print(error.stderr.strip() or 'git diff failed', file=sys.stderr)
        return 2
    verdict = 0
    for path in files:
        before = _text_at(root, args.base, path)
        after = _text_at(root, args.head, path)
        if comment_only(before, after):
            print(f'{path}: comment-only')
        else:
            print(f'{path}: code changed')
            verdict = 1
    if not files:
        print('no .lean file changed')
    return verdict


if __name__ == '__main__':
    sys.exit(main())
