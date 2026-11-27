"""Finite evidence for endpoint quotients and paid first Taylor outputs."""

from __future__ import annotations

from util import (
    taylor_endpoint,
    taylor_geometry,
    taylor_paid_outputs,
    taylor_radial,
    taylor_relations,
    taylor_selection,
)


def run(checker, part='all'):
    if part in ('all', 'algebra'):
        taylor_endpoint.run(checker)
        taylor_radial.run(checker)
        taylor_relations.check(checker)
        taylor_paid_outputs.run(checker)
        taylor_selection.run(checker)
    if part in ('all', 'geometry'):
        taylor_geometry.run(checker)
