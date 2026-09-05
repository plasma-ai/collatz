"""Shared scratch-tree builders for the ``tools`` suite."""

from __future__ import annotations

import pathlib
from typing import Optional

from tools.constants import AREAS

__all__ = [
    'write_claim',
    'write_page',
]


def write_claim(
    math_root: pathlib.Path,
    area: str,
    claim_id: int,
    slug: str,
    *,
    statement: str = 'Every positive integer reaches 1 under the charter map.',
    status: str = 'open',
    standing: Optional[str] = None,
    tier: Optional[int] = None,
    lean: Optional[str] = None,
    depends_on: Optional[list[str]] = None,
    folder_id: Optional[int] = None,
) -> pathlib.Path:
    """Write one claim folder with its ``_index.md`` under ``math_root``.

    ``folder_id`` overrides the id in the folder name (leaving the
    frontmatter id at ``claim_id``) to build mismatch scenarios.
    """
    # build the claim folder
    name = f'L{folder_id if folder_id is not None else claim_id}_{slug}'
    home = (
        math_root / 'theory'
        if math_root.name == 'collatz' and area in AREAS
        else math_root
    )
    folder = home / area / name
    folder.mkdir(parents=True)
    # render the frontmatter (statement as a block scalar)
    lines = ['---', f'id: L{claim_id}', 'statement: |']
    lines.extend(f'  {part}' for part in statement.split('\n'))
    lines.append(f'status: {status}')
    if standing is not None:
        lines.append(f'standing: {standing}')
    if tier is not None:
        lines.append(f'tier: {tier}')
    if lean is not None:
        lines.append(f'lean: {lean}')
    if depends_on is not None:
        lines.append(f'depends_on: [{", ".join(depends_on)}]')
    lines.extend(['---', '', f'# {name}', ''])
    # write the claim index
    (folder / '_index.md').write_text('\n'.join(lines), encoding='utf-8')
    return folder


def write_page(path: pathlib.Path, *lines: str) -> pathlib.Path:
    """Write a markdown page from ``lines``, creating parents."""
    # write the page
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text('\n'.join(lines) + '\n', encoding='utf-8')
    return path
