"""Shared scratch-tree builders for the ``tools`` suite."""

from __future__ import annotations

import os
import pathlib
import subprocess
from typing import Optional

from tools.constants import MATH_DIR
from tools.core.display_extinction import REGISTERED_IRRATIONAL, REPAIRED_SITES

__all__ = [
    'write_claim',
    'write_page',
    'write_registered_displays',
    'run_git',
]

#: the theory areas of the mathematics corpus: a claim in one nests under
#: theory/, any other area is written beside it to build misplaced homes
_THEORY_AREAS = (
    'g0_cycles',
    'g1_tower',
    'g2_divergence',
    'wall',
    'models_computation',
    'spine_potential',
)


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
    assumes: Optional[str] = None,
    lean: Optional[str] = None,
    depends_on: Optional[list[str]] = None,
    depends_on_block: bool = False,
    folder_id: Optional[int] = None,
) -> pathlib.Path:
    """Write one claim folder with its ``_index.md`` under ``math_root``.

    ``depends_on`` is written as an inline list, or with
    ``depends_on_block`` as a block list of one ``- L<n>`` row per id.
    ``folder_id`` overrides the id in the folder name (leaving the
    frontmatter id at ``claim_id``) to build mismatch scenarios.
    """
    # build the claim folder
    name = f'L{folder_id if folder_id is not None else claim_id}_{slug}'
    home = (
        math_root / 'theory'
        if math_root.name == MATH_DIR and area in _THEORY_AREAS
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
    if assumes is not None:
        lines.append(f'assumes: {assumes}')
    if lean is not None:
        lines.append(f'lean: {lean}')
    if depends_on is not None and depends_on_block:
        lines.append('depends_on:')
        lines.extend(f'  - {claim}' for claim in depends_on)
    elif depends_on is not None:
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


def write_registered_displays(root: pathlib.Path) -> None:
    """Write every registered repaired and irrational display under ``root``.

    Each registered site's exact bytes land at its registered path, as
    many times as the register expects, so the display gate finds the
    whole register present in a scratch tree that carries nothing else.
    """
    # gather each path's required bytes in register order
    texts: dict[str, list[str]] = {}
    for site in (*REPAIRED_SITES, *REGISTERED_IRRATIONAL):
        texts.setdefault(site.path, []).extend([site.text] * site.count)
    # write one page per registered path
    for relative, required in texts.items():
        path = root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text('\n\n'.join(required) + '\n', encoding='utf-8')


def run_git(
    root: pathlib.Path,
    *args: str,
    check: bool = True,
) -> subprocess.CompletedProcess:
    """Run ``git`` in ``root`` with a pinned identity, isolated from machine config.

    A nonzero exit raises unless ``check`` is false, so scratch-repository
    setup never fails silently while a test asserting on a refused
    command reads its result.
    """
    # isolate the run from global and system configuration
    env = dict(os.environ)
    env['GIT_CONFIG_GLOBAL'] = os.devnull
    env['GIT_CONFIG_SYSTEM'] = os.devnull
    # run with a pinned committer identity
    return subprocess.run(
        ['git', '-c', 'user.name=tools', '-c', 'user.email=tools@collatz.test', *args],
        cwd=root,
        check=check,
        capture_output=True,
        text=True,
        env=env,
    )
