"""Fixtures for the ``tools`` CLI suite."""

from __future__ import annotations

import functools
import os
import pathlib
import shutil
import subprocess
import sys

import pytest


@functools.cache
def tools_binary() -> str:
    """Resolve the installed ``tools`` console script, venv-first.

    Prefers the script beside ``sys.executable`` so the subprocess
    runs the same install the suite imports; skips (never fails) when
    no script is installed.
    """
    # resolve beside the running interpreter first
    executable = pathlib.Path(sys.executable)
    result = shutil.which('tools', path=f'{executable.parent}')
    if result is None:
        result = shutil.which('tools')
    if result is None:
        pytest.skip('tools console script is not installed')
    return result


@functools.cache
def wiki_binary() -> str:
    """Resolve the installed ``wiki`` console script, venv-first.

    The wiki-hook suite drives the real ``wiki`` CLI against a scratch
    math root; skips (never fails) when plasma-wiki is not installed.
    """
    # resolve beside the running interpreter first
    executable = pathlib.Path(sys.executable)
    result = shutil.which('wiki', path=f'{executable.parent}')
    if result is None:
        result = shutil.which('wiki')
    if result is None:
        pytest.skip('wiki console script is not installed')
    return result


def run_tools(
    cwd: pathlib.Path,
    *args: str,
) -> subprocess.CompletedProcess:
    """Run the installed ``tools`` CLI in ``cwd``, capturing output."""
    return subprocess.run(
        [tools_binary(), *args],
        cwd=cwd,
        capture_output=True,
        text=True,
    )


def run_wiki(
    cwd: pathlib.Path,
    *args: str,
    env: dict[str, str],
) -> subprocess.CompletedProcess:
    """Run the installed ``wiki`` CLI in ``cwd`` under ``env``, capturing output."""
    return subprocess.run(
        [wiki_binary(), *args],
        cwd=cwd,
        capture_output=True,
        text=True,
        env=env,
    )


def run_git(
    cwd: pathlib.Path,
    *args: str,
) -> subprocess.CompletedProcess:
    """Run ``git`` in ``cwd``, isolated from machine-global config."""
    env = dict(os.environ)
    env['GIT_CONFIG_GLOBAL'] = os.devnull
    env['GIT_CONFIG_SYSTEM'] = os.devnull
    return subprocess.run(
        ['git', *args],
        cwd=cwd,
        capture_output=True,
        text=True,
        env=env,
    )
