"""Shared paths and exact head primitives for the retained finite checks."""

import importlib.util
from pathlib import Path

EVIDENCE = Path(__file__).resolve().parents[1]
OUTPUT = EVIDENCE / 'output'
ASSETS = EVIDENCE / 'assets'
OUTPUT.mkdir(exist_ok=True)
spec = importlib.util.spec_from_file_location(
    'cofactor_head_decoders',
    EVIDENCE.parents[1] / 'evidence/util/decoders.py',
)
decoder = importlib.util.module_from_spec(spec)
spec.loader.exec_module(decoder)
require = decoder.require
counts = decoder.counts
inverse = decoder.inverse
forward = decoder.forward
residual = decoder.residual
residual_bound = decoder.residual_bound
cost_head = decoder.cost_head
