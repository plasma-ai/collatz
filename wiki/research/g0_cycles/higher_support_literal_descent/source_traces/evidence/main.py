"""Replay source traces, native projections, controls and exact return witnesses.

Run from the repository root with:
uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/source_traces/evidence/main.py

The domain is the 22 trace sources and 23 projection sources in assets/.
Python integers and Fraction supply exact arithmetic. The run takes seconds,
uses the installed tools package, and writes nothing. Source numerators, fine
edges, closure, conductor prime powers, primitive ranks, finite candidate
coverage and the recorded positive and negative outcomes are recomputed.
This is author evidence for finite cases, not an ordinary-selector theorem.
"""

from __future__ import annotations

import json
from pathlib import Path

from util.projection import project_case
from util.trace import run

from tools import Checker, evidence_parser

ASSETS = Path(__file__).parent / 'assets'


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    cases = json.loads((ASSETS / 'sources.json').read_text())
    sources = cases['sources']
    checker.check('22 distinct trace sources', len(sources) == 22
                  and len({c['name'] for c in sources}) == 22)
    traces = run(sources)
    expected = json.loads((ASSETS / 'traces.json').read_text())
    checker.check('exact traces, arc identities and prime-power counterexample',
                  json.loads(json.dumps(traces)) == expected)
    all_sources = sources + cases['additional_projection']
    checker.check('23 distinct projection sources', len(all_sources) == 23
                  and len({c['name'] for c in all_sources}) == 23)
    projections = [project_case(c['name'], c['word'], c['m'], c['b'])
                   for c in all_sources]
    expected = json.loads((ASSETS / 'projections.json').read_text())
    checker.check('exact projection candidates, decoded returns and original ranks',
                  json.loads(json.dumps(projections)) == expected)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
