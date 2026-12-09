"""Implements the claim ledger generator.

``wiki/lemmas.md`` (the ledger) and ``wiki/standing.md`` (the
compact standing table) are generated views: one row per claim, read
from each claim folder's ``_index.md`` frontmatter in a single scan.
Sources are hand-written, views are generated, and the gate is
regenerate-and-diff-empty -- so generation preserves each existing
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
    ASSUMPTIONS,
    CLAIM_DIR_PATTERN,
    CLAIM_INDEX,
    LADDER_DIRS,
    LEDGER_FILE,
    STANDING_FILE,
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
    'render_standing',
    'generate_views',
    'stale_views',
    'write_views',
]

#: frontmatter seeded onto a ledger generated from scratch (stampless;
#: the next wiki update adds its wiki-owned stamps)
_LEDGER_FRONTMATTER = """\
---
name: lemmas
desc: |
  The claim ledger: one generated row per claim (id, statement, area,
  status, tier, lean, link). Regenerated only by `collatz ledger`;
  hand edits are overwritten.
tags: []
sources: []
---
"""

#: introduction paragraph rendered above the ledger table
_LEDGER_INTRO = (
    'One row per claim, generated from claim `_index.md` frontmatter.'
    ' Regenerate with `collatz ledger`; hand edits are overwritten.'
)

#: frontmatter seeded onto a standing view generated from scratch
#: (stampless; the next wiki update adds its wiki-owned stamps)
_STANDING_FRONTMATTER = """\
---
name: standing
desc: |
  The compact claim standing table: one generated row per claim with a
  readable name, area, status, tier and Lean declaration. Regenerated
  only by `collatz ledger`; hand edits are overwritten.
tags: []
sources: []
---
"""

#: introduction paragraph rendered above the standing table
_STANDING_INTRO = (
    'One row per claim, generated from claim `_index.md` frontmatter.'
    ' The ledger `lemmas.md` carries the exact statements; look up one'
    " row with `grep '^| L527 |' wiki/lemmas.md`."
    ' Regenerate with `collatz ledger`; hand edits are overwritten.'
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
    # recorded proof assumption (compiler), absent for a kernel-only proof
    assumes: Optional[str]
    # fully qualified Lean declaration, when formalized
    lean: Optional[str]
    # claim folder path relative to the mathematics root (posix)
    path: str
    # depends_on claim ids ('L<n>' strings), empty when absent
    depends_on: tuple[str, ...] = ()


def scan_claims(root: PathLike) -> list[Claim]:
    """Scan the corpus's theory tree for claim folders and read frontmatter.

    A claim folder is any directory named ``L<id>_<slug>`` holding an
    ``_index.md`` under ``theory/``; ``evidence/`` subtrees and dot
    directories are never descended into. Library and research pages never
    mint claims, even when a folder resembles a claim. Claims live at claim homes
    only: a claim-shaped directory directly under ``theory/`` (outside every
    area), under a ladder folder (``leads/``, ``routes/``, ``doors/``) or
    inside another claim aggregates as an issue, never a row, and so does a
    claim-shaped directory at a legal home that holds no ``_index.md``.
    Problems aggregate before raising, so one pass reports every offending
    file.

    Returns:
        Claims sorted by id.

    Raises:
        ValueError: If any claim frontmatter is malformed (missing or
            mismatched id, missing statement, invalid status, standing,
            tier, or assumes, a closed claim without an explicit tier,
            tier 2 without a lean declaration, a lean declaration that is
            not one of the claim's own triple, assumes without the claim's
            own proof declaration, duplicate ids), any claim-shaped folder
            sits outside a legal claim home, or any claim-shaped folder
            lacks its ``_index.md``; the message carries one
            ``path: problem`` line per issue.

    """
    # normalize the root
    root = pathlib.Path(root).expanduser().resolve()
    # walk the tree for claim folders, pruning non-claim subtrees
    pattern = re.compile(CLAIM_DIR_PATTERN)
    claims = []
    issues = []
    for dirpath, dirnames, _ in os.walk(root / THEORY_DIR):
        dirnames[:] = sorted(
            name for name in dirnames if not name.startswith('.') and name != 'evidence'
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
            # a claim folder sits under an area, never directly under theory/
            if len(ancestry) == 1:
                issues.append(f'{relative}: claim needs an area folder')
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
        status, tier, lean = _standing_cells(claim)
        link = f'[{claim.name}]({claim.path}/{CLAIM_INDEX})'
        lines.append(
            f'| L{claim.id} | {statement} | {claim.area} | {status}'
            f' | {tier} | {lean} | {link} |'
        )
    # return the assembled body
    return '\n'.join(lines) + '\n'


def render_standing(claims: list[Claim]) -> str:
    """Render the standing body (heading, intro, and one table row per claim).

    The claim cell links the claim's readable name -- its folder slug
    with the underscores spaced -- to its ``_index.md``; the status,
    tier, and lean cells render exactly as the ledger's do.
    """
    # render the fixed heading and table header
    lines = [
        '# standing',
        '',
        _STANDING_INTRO,
        '',
        '| id | claim | area | status | tier | lean |',
        '| --- | --- | --- | --- | --- | --- |',
    ]
    # render one row per claim
    for claim in claims:
        title = claim.name.split('_', 1)[1].replace('_', ' ')
        link = f'[{title}]({claim.path}/{CLAIM_INDEX})'
        status, tier, lean = _standing_cells(claim)
        lines.append(
            f'| L{claim.id} | {link} | {claim.area} | {status} | {tier} | {lean} |'
        )
    # return the assembled body
    return '\n'.join(lines) + '\n'


def generate_views(root: PathLike) -> dict[str, str]:
    """Return every generated view's file content, keyed by filename.

    One scan feeds both views: the ledger (``lemmas.md``) and the
    standing table (``standing.md``). Each body is regenerated from the
    scanned claims; the frontmatter of an existing file is preserved
    byte-for-byte (its ``created:``/``updated:`` stamps are wiki-owned),
    and a view generated from scratch is seeded with stampless
    frontmatter for the next wiki sweep to complete.

    Raises:
        ValueError: If any claim frontmatter is malformed (see
            :func:`scan_claims`).

    """
    # scan the corpus once for both views
    root = pathlib.Path(root).expanduser().resolve()
    claims = scan_claims(root)
    # return each view's frontmatter over its regenerated body
    ledger = _view_frontmatter(root / LEDGER_FILE, _LEDGER_FRONTMATTER)
    standing = _view_frontmatter(root / STANDING_FILE, _STANDING_FRONTMATTER)
    return {
        LEDGER_FILE: f'{ledger}\n{render_ledger(claims)}',
        STANDING_FILE: f'{standing}\n{render_standing(claims)}',
    }


def stale_views(root: PathLike) -> list[str]:
    """Return the generated views at the mathematics root that are missing or stale.

    A view is stale when its file differs from regeneration
    byte-for-byte; a missing file counts as stale. An empty list means
    every view is current.

    Raises:
        ValueError: If any claim frontmatter is malformed (see
            :func:`scan_claims`).

    """
    # compare each view against its regeneration
    root = pathlib.Path(root).expanduser().resolve()
    result = []
    for name, content in generate_views(root).items():
        path = root / name
        if not (path.is_file() and path.read_bytes() == content.encode('utf-8')):
            result.append(name)
    # return the stale filenames in view order
    return result


def write_views(root: PathLike) -> list[str]:
    """Regenerate the views at the mathematics root; return the names rewritten.

    One scan feeds both views. Only a view whose content differs is
    rewritten, so a current file keeps its modification time; an empty
    list means every view was already current.

    Raises:
        ValueError: If any claim frontmatter is malformed (see
            :func:`scan_claims`).

    """
    # generate the target content
    root = pathlib.Path(root).expanduser().resolve()
    result = []
    for name, content in generate_views(root).items():
        path = root / name
        # skip the write when the view is already current
        if path.is_file() and path.read_bytes() == content.encode('utf-8'):
            continue
        # rewrite the view
        path.write_text(content, encoding='utf-8')
        result.append(name)
    # return the names rewritten, in view order
    return result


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
    mathematics root.
    """
    # extract the frontmatter block
    where = f'{relative}/{CLAIM_INDEX}'
    try:
        text = index.read_text(encoding='utf-8')
    except UnicodeDecodeError as e:
        return None, [f'{where}: not UTF-8 text ({e.reason})']
    frontmatter, _ = format.extract_frontmatter(text.split('\n'))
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
    if (status in ('proved', 'refuted')) and (tier_value is None):
        problems.append(f'{where}: closed claims require an explicit tier of 0, 1 or 2')
    lean = format.read_frontmatter_field(frontmatter, 'lean')
    if (tier == 2) and not lean:
        problems.append(f'{where}: tier 2 requires a lean declaration')
    # every present pin names one of the claim's own triple declarations
    triple = tuple(
        f'Collatz.L{folder_id}.{role}' for role in ('statement', 'claim', 'refutation')
    )
    if lean and (lean not in triple):
        problems.append(f'{where}: lean must name one of its own triple declarations')
    # the compiler assumption rides the claim's own proof declaration
    assumes = format.read_frontmatter_field(frontmatter, 'assumes')
    proofs = (f'Collatz.L{folder_id}.claim', f'Collatz.L{folder_id}.refutation')
    if (assumes is not None) and (assumes not in ASSUMPTIONS):
        options = ' | '.join(ASSUMPTIONS)
        problems.append(
            f'{where}: invalid assumes {assumes!r} (expected {options} or absent)'
        )
    elif (assumes is not None) and (lean not in proofs):
        problems.append(
            f"{where}: assumes: compiler requires lean to name the claim's own"
            ' proof declaration'
        )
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
        assumes=assumes,
        lean=lean,
        path=relative,
        depends_on=depends_on,
    )
    return claim, []


def _view_frontmatter(path: pathlib.Path, seed: str) -> str:
    """Return the frontmatter block an existing view at ``path`` carries, else ``seed``.

    Either form ends with the closing ``---`` line and its newline, so
    the caller separates it from the body with one blank line.
    """
    # preserve the existing block byte-for-byte
    if path.is_file():
        try:
            text = path.read_text(encoding='utf-8')
        except UnicodeDecodeError:
            return seed
        existing, _ = format.extract_frontmatter(text.split('\n'))
        if existing:
            return existing + '\n'
    # seed a view generated from scratch
    return seed


def _standing_cells(claim: Claim) -> tuple[str, str, str]:
    """Render the status, tier, and lean cells both views share.

    A stale standing marks the status cell (``proved (stale)``), the
    tier cell is empty while open, and the lean cell is the backticked
    declaration or empty, with a recorded assumption marked after the
    declaration (``(compiler)``).
    """
    status = (
        claim.status if claim.standing is None else f'{claim.status} ({claim.standing})'
    )
    tier = '' if claim.tier is None else f'{claim.tier}'
    lean = '' if claim.lean is None else f'`{claim.lean}`'
    if claim.assumes is not None:
        lean = f'{lean} ({claim.assumes})'
    return status, tier, lean


def _fold(text: str) -> str:
    """Fold multi-line text to one space-joined line."""
    return ' '.join(part.strip() for part in text.splitlines() if part.strip())


def _cell(text: str) -> str:
    """Escape ``text`` for a one-line markdown table cell."""
    return _fold(text).replace('|', '\\|')
