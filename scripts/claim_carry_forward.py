"""Check clause (b) of the tier-2 carry-forward rule for one claim between two trees.

The rule of ``wiki/verification.md``: a tier-2 warrant carries forward over a
later change to the Lean build inputs, with no fresh non-author clean gate,
when on the new tree (a) the ordinary gate passes and (b) the claim's
statement is unchanged in meaning. This script checks (b) mechanically,
without Lean, between a base revision (the tree the warrant was bound to, or
the last tree it carried forward to) and a head revision (the working tree by
default):

- the claim's row in ``lean/Manifest.json`` is unchanged (declarations, roles,
  axioms, statement digests and, once recorded, the surface fingerprint);
- the ``statement:`` field of the claim's card is unchanged;
- the toolchain pin, the Lake configuration and the Lake manifest are
  unchanged (a pin change falls back to the full re-check);
- every changed module in the claim's import closure (followed from the
  module the claim's manifest row records, ``lean/<module path>.lean``,
  through ``import`` lines, within ``lean/``) differs only in its comments
  (``scripts/lean_comment_only.py``).

With the ordinary gate passing on the head tree, a clean report means the
warrant carries forward; any listed reason ends coverage of the new tree
until the claim is re-graded. Exit 0 when (b) holds, 1 when it does not, 2 on
a usage error.

Usage, from the repository root:

    python3 scripts/claim_carry_forward.py L315 <base-revision> [<head-revision>]
"""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import subprocess
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from lean_comment_only import comment_only  # noqa: E402

__all__ = ['check_carry_forward']

_PIN_FILES = ('lean/lean-toolchain', 'lean/lakefile.toml', 'lean/lake-manifest.json')
_IMPORT = re.compile(r'^import\s+([A-Za-z0-9_.«»]+)', re.M)


def _git(root: pathlib.Path, *args: str) -> str:
    return subprocess.run(
        ['git', *args], cwd=root, capture_output=True, text=True, check=True
    ).stdout


def _text_at(root: pathlib.Path, revision: str | None, path: str) -> str | None:
    if revision is None:
        file = root / path
        return file.read_text(encoding='utf-8') if file.exists() else None
    try:
        return _git(root, 'show', f'{revision}:{path}')
    except subprocess.CalledProcessError:
        return None


def _tracked_at(root: pathlib.Path, revision: str | None, prefix: str) -> set[str]:
    if revision is None:
        out = _git(root, 'ls-files', '--', prefix)
    else:
        out = _git(root, 'ls-tree', '-r', '--name-only', revision, '--', prefix)
    return {line for line in out.split('\n') if line}


def _manifest_row(text: str | None, claim: str) -> dict | None:
    if text is None:
        return None
    for row in json.loads(text).get('claims', []):
        if row.get('id') == claim:
            return row
    return None


def _claim_module(root: pathlib.Path, revision: str | None, claim: str) -> str | None:
    """The module the claim's manifest row records, such as ``Collatz.G0Cycles.L1_CycleBijection.Statement``."""
    row = _manifest_row(_text_at(root, revision, 'lean/Manifest.json'), claim)
    return row.get('module') if row else None


def _card_path(root: pathlib.Path, revision: str | None, claim: str) -> str | None:
    """The claim's card, one or more folder levels under ``collatz/theory/``."""
    pattern = re.compile(rf'^collatz/theory/(?:[^/]+/)+{re.escape(claim)}_[^/]+/_index\.md$')
    matches = sorted(p for p in _tracked_at(root, revision, 'collatz/theory') if pattern.match(p))
    return matches[0] if matches else None


def _statement_field(card: str | None) -> str | None:
    if card is None:
        return None
    match = re.search(r'^statement:(.*)$', card, re.M)
    if not match:
        return None
    lines = card.split('\n')
    start = card[: match.start()].count('\n')
    first = match.group(1).strip()
    if first and first != '|' and not first.startswith('>'):
        return first
    block = []
    for line in lines[start + 1 :]:
        if line.startswith('  ') or not line.strip():
            block.append(line[2:] if line.startswith('  ') else '')
        else:
            break
    return '\n'.join(block).strip()


def _module_path(module: str) -> str:
    return 'lean/' + module.replace('.', '/') + '.lean'


def _import_closure(root: pathlib.Path, revision: str | None, module: str | None) -> list[str]:
    """The paths of the claim's module and every module it imports, transitively, within lean/."""
    seen: list[str] = []
    stack = [module] if module else []
    while stack:
        current = stack.pop()
        path = _module_path(current)
        if path in seen:
            continue
        text = _text_at(root, revision, path)
        if text is None:
            continue  # outside lean/: Mathlib, Lean core, Batteries
        seen.append(path)
        stack.extend(_IMPORT.findall(text))
    return sorted(seen)


def check_carry_forward(root: pathlib.Path, claim: str, base: str, head: str | None) -> list[str]:
    """The reasons clause (b) fails between ``base`` and ``head``; empty when it holds."""
    reasons: list[str] = []
    row_base = _manifest_row(_text_at(root, base, 'lean/Manifest.json'), claim)
    row_head = _manifest_row(_text_at(root, head, 'lean/Manifest.json'), claim)
    if row_base is None or row_head is None:
        reasons.append(f'{claim}: no manifest row at {"base" if row_base is None else "head"}')
    elif row_base != row_head:
        changed = sorted(k for k in set(row_base) | set(row_head) if row_base.get(k) != row_head.get(k))
        reasons.append(f'{claim}: manifest row changed in {", ".join(changed)}')
    card_base = _card_path(root, base, claim)
    card_head = _card_path(root, head, claim)
    field_base = _statement_field(_text_at(root, base, card_base) if card_base else None)
    field_head = _statement_field(_text_at(root, head, card_head) if card_head else None)
    if field_base is None or field_head is None:
        reasons.append(f'{claim}: no card statement field at {"base" if field_base is None else "head"}')
    elif field_base != field_head:
        reasons.append(f'{claim}: the card\'s statement field changed ({card_head})')
    diff_args = ['diff', '--name-only', base] + ([head] if head else []) + ['--', 'lean']
    changed_paths = {line for line in _git(root, *diff_args).split('\n') if line}
    pins = sorted(p for p in _PIN_FILES if p in changed_paths)
    if pins:
        reasons.append(f'pin change ({", ".join(pins)}): the full re-check applies')
    closure = _import_closure(root, head, _claim_module(root, head, claim))
    for path in closure:
        if path in changed_paths:
            before = _text_at(root, base, path) or ''
            after = _text_at(root, head, path) or ''
            if not comment_only(before, after):
                reasons.append(f'{path}: code changed inside the import closure')
    return reasons


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    parser.add_argument('claim', help='the claim id, such as L315')
    parser.add_argument('base', help='the revision the warrant is bound to')
    parser.add_argument('head', nargs='?', help='the revision to check (default: the working tree)')
    parser.add_argument('--root', default='.', help='the repository root (default: the current directory)')
    args = parser.parse_args(argv)
    root = pathlib.Path(args.root).resolve()
    if not re.fullmatch(r'L\d+', args.claim):
        print('the claim id has the form L<digits>', file=sys.stderr)
        return 2
    try:
        reasons = check_carry_forward(root, args.claim, args.base, args.head)
    except subprocess.CalledProcessError as error:
        print(error.stderr.strip() or 'git failed', file=sys.stderr)
        return 2
    closure = _import_closure(root, args.head, _claim_module(root, args.head, args.claim))
    print(f'{args.claim}: import closure of {len(closure)} modules under lean/')
    if reasons:
        for reason in reasons:
            print(reason)
        print(f'{args.claim}: clause (b) does not hold; coverage of the new tree ends until the claim is re-graded')
        return 1
    print(f'{args.claim}: clause (b) holds (manifest row, card statement field, pins and import closure unchanged in meaning); with the ordinary gate passing, the warrant carries forward')
    return 0


if __name__ == '__main__':
    sys.exit(main())
