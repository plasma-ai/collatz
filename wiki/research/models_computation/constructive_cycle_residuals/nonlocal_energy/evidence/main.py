"""Exact evidence for complete-source energy and its selection limitations.

Runs all declared finite domains and fixed witnesses, using integers and
fractions. Infinite conclusions use the adjacent written proofs. No Lean,
external data, cached outputs, or temporary input files are read.
"""

import json
from pathlib import Path

from tools import evidence_parser
from util.core import CHECKER
from util.energy_checks import (contraction_and_controls, families, graph,
                                thin_and_saturation, weights)
from util.transfers import (image_and_guards, offset_controls, thin_returns,
                           traces, transfers)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    data = json.loads((Path(__file__).resolve().parent/'assets'/'witnesses.json').read_text())
    families(data)
    weights(data)
    graph()
    thin_and_saturation(data)
    contraction_and_controls(data)
    image_and_guards(data)
    transfers()
    offset_controls()
    traces()
    thin_returns()
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
