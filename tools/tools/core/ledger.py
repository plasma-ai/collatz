"""Implements the claim ledger generator.

``collatz/lemmas.md`` is a generated view: one row per claim, read from
each claim folder's ``_index.md`` frontmatter. Sources are
hand-written, views are generated, and the gate is
regenerate-and-diff-empty -- so generation preserves the existing
file's wiki frontmatter and rewrites only the body below it.
"""

from __future__ import annotations

import dataclasses
import os
import pathlib
import re
from typing import Optional

from wiki.core import format

from tools.constants import (
    CLAIM_DIR_PATTERN,
    CLAIM_INDEX,
    LADDER_DIRS,
    LEDGER_FILE,
    STANDINGS,
    STATUSES,
    THEORY_DIR,
    TIERS,
)
from tools.typing import PathLike

__all__ = [
    'Claim',
    'scan_claims',
    'render_ledger',
    'generate_ledger',
    'write_ledger',
]

#: frontmatter seeded onto a ledger generated from scratch (stampless;
#: the next wiki update adds its wiki-owned stamps)
_LEDGER_FRONTMATTER = """\
---
name: lemmas
desc: |
  The claim ledger: one generated row per claim (id, statement, area,
  status, tier, lean, link). Regenerated only by `tools ledger`;
  hand edits are overwritten.
tags: []
sources: []
---
"""

#: introduction paragraph rendered above the ledger table
_LEDGER_INTRO = (
    'One row per claim, generated from claim `_index.md` frontmatter.'
    ' Regenerate with `tools ledger`; hand edits are overwritten.'
)


@dataclasses.dataclass(frozen=True)
class Claim:
    """One claim's ledger-relevant metadata, read from its ``_index.md``."""

    # L-number, immutable and never reused
    id: int
    # claim folder name (L<id>_<slug>)
    name: str
    # area folder directly under theory/
    area: str
    # exact statement prose, folded to one line
    statement: str
    # lifecycle status (open | proved | refuted)
    status: str
    # exceptional standing (stale), absent for normal standing
    standing: Optional[str]
    # scrutiny tier, absent while open
    tier: Optional[int]
    # fully qualified Lean declaration, when formalized
    lean: Optional[str]
    # claim folder path relative to the math root (posix)
    path: str
    # depends_on claim ids ('L<n>' strings), empty when absent
    depends_on: tuple[str, ...] = ()


def scan_claims(root: PathLike) -> list[Claim]:
    """Scan the corpus's theory tree for claim folders and read frontmatter.

    A claim folder is any directory named ``L<id>_<slug>`` holding an
    ``_index.md`` under ``theory/``; ``evidence/`` subtrees and dot
    directories are never descended into. Library and research pages never
    mint claims, even when a folder resembles a claim. Claims live at claim homes
    only: a claim-shaped directory under a ladder folder (``leads/``,
    ``routes/``, ``doors/``) or inside another claim aggregates as an
    issue, never a row. Problems aggregate before raising, so one pass
    reports every offending file.

    Returns:
        Claims sorted by id.

    Raises:
        ValueError: If any claim frontmatter is malformed (missing or
            mismatched id, missing statement, invalid status, standing,
            or tier, tier 2 without a lean declaration, duplicate ids)
            or any claim-shaped folder sits outside a legal claim home;
            the message carries one ``path: problem`` line per issue.

    """
    # normalize the root
    root = pathlib.Path(root).expanduser().resolve()
    # walk the tree for claim folders, pruning non-claim subtrees
    pattern = re.compile(CLAIM_DIR_PATTERN)
    claims = []
    issues = []
    for dirpath, dirnames, _ in os.walk(root / THEORY_DIR):
        dirnames[:] = sorted(
            name
            for name in dirnames
            if not name.startswith('.') and name not in ('evidence', 'library')
        )
        for name in dirnames:
            if not pattern.match(name):
                continue
            folder = pathlib.Path(dirpath) / name
            index = folder / CLAIM_INDEX
            relative = folder.relative_to(root).as_posix()
            # a claim-shaped folder outside a legal claim home is an
            # issue, never a row (the nearest offending ancestor names it)
            ancestry = relative.split('/')[:-1]
            illegal = next(
                (
                    part
                    for part in reversed(ancestry)
                    if part in LADDER_DIRS or pattern.match(part)
                ),
                None,
            )
            if illegal is not None:
                issues.append(
                    f'{relative}: claim-shaped folder under {illegal}/'
                    f' (claims never nest inside ladders or other claims)'
                )
                continue
            # a claim folder without its index is itself an issue
            if not index.is_file():
                issues.append(f'{relative}: claim folder is missing {CLAIM_INDEX}')
                continue
            claim, problems = _read_claim(index, name=name, relative=relative)
            if problems:
                issues.extend(problems)
            else:
                claims.append(claim)
    # reject duplicate ids (ids are immutable and never reused)
    seen: dict[int, str] = {}
    for claim in sorted(claims, key=lambda claim: claim.path):
        if claim.id in seen:
            issues.append(
                f'{claim.path}/{CLAIM_INDEX}: duplicate id L{claim.id}'
                f' (also used by {seen[claim.id]})'
            )
        else:
            seen[claim.id] = claim.path
    # aggregate every problem into one failure
    if issues:
        raise ValueError('\n'.join(issues))
    # return the claims in ledger order
    return sorted(claims, key=lambda claim: claim.id)


def render_ledger(claims: list[Claim]) -> str:
    """Render the ledger body (heading, intro, and one table row per claim)."""
    # render the fixed heading and table header
    lines = [
        '# lemmas',
        '',
        _LEDGER_INTRO,
        '',
        '| id | statement | area | status | tier | lean | link |',
        '| --- | --- | --- | --- | --- | --- | --- |',
    ]
    # render one row per claim
    for claim in claims:
        statement = _cell(claim.statement)
        status = (
            claim.status
            if claim.standing is None
            else f'{claim.status} ({claim.standing})'
        )
        tier = '' if claim.tier is None else f'{claim.tier}'
        lean = '' if claim.lean is None else f'`{claim.lean}`'
        link = f'[{claim.name}]({claim.path}/{CLAIM_INDEX})'
        lines.append(
            f'| L{claim.id} | {statement} | {claim.area} | {status}'
            f' | {tier} | {lean} | {link} |'
        )
    # return the assembled body
    return '\n'.join(lines) + '\n'


def generate_ledger(root: PathLike) -> str:
    """Return the full ledger file content for the math tree at ``root``.

    The body is regenerated from the scanned claims; the frontmatter
    of an existing ``lemmas.md`` is preserved byte-for-byte (its
    ``created:``/``updated:`` stamps are wiki-owned), and a ledger
    generated from scratch is seeded with stampless frontmatter for
    the next wiki sweep to complete.

    Raises:
        ValueError: If any claim frontmatter is malformed (see
            :func:`scan_claims`).

    """
    # scan the corpus
    root = pathlib.Path(root).expanduser().resolve()
    claims = scan_claims(root)
    # preserve the existing frontmatter block, seeding one from scratch
    path = root / LEDGER_FILE
    frontmatter = _LEDGER_FRONTMATTER
    if path.is_file():
        existing, _ = format.extract_frontmatter(
            path.read_text(encoding='utf-8').split('\n')
        )
        if existing:
            frontmatter = existing + '\n'
    # return frontmatter over the regenerated body
    body = render_ledger(claims)
    return f'{frontmatter}\n{body}'


def write_ledger(root: PathLike) -> bool:
    """Regenerate ``lemmas.md`` at the math root; return whether it changed.

    Raises:
        ValueError: If any claim frontmatter is malformed (see
            :func:`scan_claims`).

    """
    # generate the target content
    root = pathlib.Path(root).expanduser().resolve()
    content = generate_ledger(root)
    # skip the write when the ledger is already current
    path = root / LEDGER_FILE
    if path.is_file() and path.read_text(encoding='utf-8') == content:
        return False
    # rewrite the ledger
    path.write_text(content, encoding='utf-8')
    return True


# ------ helper functions


def _read_claim(
    index: pathlib.Path,
    *,
    name: str,
    relative: str,
) -> tuple[Optional[Claim], list[str]]:
    """Read one claim's frontmatter into a ``Claim``.

    Returns ``(claim, [])`` on success and ``(None, problems)`` when
    the frontmatter is missing fields or carries invalid values; every
    problem line is prefixed with the index's path relative to the
    math root.
    """
    # extract the frontmatter block
    text = index.read_text(encoding='utf-8')
    frontmatter, _ = format.extract_frontmatter(text.split('\n'))
    where = f'{relative}/{CLAIM_INDEX}'
    if not frontmatter:
        return None, [f'{where}: missing frontmatter']
    # read and validate each ledger field
    problems = []
    folder_id = int(name.split('_', 1)[0][1:])
    id_value = format.read_frontmatter_field(frontmatter, 'id')
    if id_value is None:
        problems.append(f'{where}: missing id')
    elif id_value != f'L{folder_id}':
        problems.append(
            f'{where}: id {id_value!r} does not match folder id {f"L{folder_id}"!r}'
        )
    statement = format.read_frontmatter_field(frontmatter, 'statement')
    if statement is None or not statement.strip():
        problems.append(f'{where}: missing statement')
    status = format.read_frontmatter_field(frontmatter, 'status')
    if status not in STATUSES:
        options = ' | '.join(STATUSES)
        problems.append(f'{where}: invalid status {status!r} (expected {options})')
    standing = format.read_frontmatter_field(frontmatter, 'standing')
    if (standing is not None) and (standing not in STANDINGS):
        options = ' | '.join(STANDINGS)
        problems.append(
            f'{where}: invalid standing {standing!r} (expected {options} or absent)'
        )
    tier_value = format.read_frontmatter_field(frontmatter, 'tier')
    tier: Optional[int] = None
    if tier_value is not None:
        if tier_value.isdigit() and int(tier_value) in TIERS:
            tier = int(tier_value)
        else:
            options = '/'.join(f'{value}' for value in TIERS)
            problems.append(
                f'{where}: invalid tier {tier_value!r} (expected {options})'
            )
    if (status == 'open') and (tier is not None):
        problems.append(f'{where}: tier must be absent while status is open')
    lean = format.read_frontmatter_field(frontmatter, 'lean')
    if (tier == 2) and not lean:
        problems.append(f'{where}: tier 2 requires a lean declaration')
    depends_value = format.read_frontmatter_field(frontmatter, 'depends_on')
    depends_on = tuple(re.findall(r'L\d+', depends_value or ''))
    # theory is the first component; the area is its direct child
    area = relative.split('/')[1]
    if problems:
        return None, problems
    # return the assembled claim
    claim = Claim(
        id=folder_id,
        name=name,
        area=area,
        statement=_fold(statement or ''),
        status=status or '',
        standing=standing,
        tier=tier,
        lean=lean,
        path=relative,
        depends_on=depends_on,
    )
    return claim, []


def _fold(text: str) -> str:
    """Fold multi-line text to one space-joined line."""
    return ' '.join(part.strip() for part in text.splitlines() if part.strip())


def _cell(text: str) -> str:
    """Escape ``text`` for a one-line markdown table cell."""
    return _fold(text).replace('|', '\\|')
