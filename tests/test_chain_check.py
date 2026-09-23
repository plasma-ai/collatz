"""Behavior tests for the pre-start chain check over its fixture node dirs."""

from __future__ import annotations

import pathlib
import subprocess
import sys

import pytest

__all__ = ['test_chain_check_disposes_of_each_fixture']

_ROOT = pathlib.Path(__file__).resolve().parents[1]
_CHAIN_CHECK = _ROOT / 'campaign' / 'scripts' / 'ops' / 'chain_check.py'
_FIXTURES = _ROOT / 'campaign' / 'scripts' / 'ops' / 'fixtures'


@pytest.mark.parametrize(
    ('fixture', 'exit_code', 'line'),
    [
        ('chain_exploration_child', 0, 'chain check: pass with 0 warning(s)'),
        ('chain_grant_recipe', 0, 'chain check: pass with 0 warning(s)'),
        (
            'chain_one_iteration_route_kill',
            0,
            'warning: CHALLENGE is deployed on a one-iteration node',
        ),
        (
            'chain_zero_grant_leaf_with_integrate',
            7,
            'refused: optional INTEGRATE is deployed on a node with max_children 0',
        ),
        (
            'chain_grant_one_iteration',
            7,
            'refused: a one-iteration node (max_iters 1) carries a child grant',
        ),
    ],
)
def test_chain_check_disposes_of_each_fixture(
    fixture: str,
    exit_code: int,
    line: str,
) -> None:
    """Each fixture node dir gets the documented exit and the one line naming why."""
    result = subprocess.run(
        [sys.executable, str(_CHAIN_CHECK), str(_FIXTURES / fixture)],
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == exit_code, result.stdout + result.stderr
    assert any(printed.startswith(line) for printed in result.stdout.splitlines()), (
        result.stdout
    )
    assert 'ceiling sum' in result.stdout
