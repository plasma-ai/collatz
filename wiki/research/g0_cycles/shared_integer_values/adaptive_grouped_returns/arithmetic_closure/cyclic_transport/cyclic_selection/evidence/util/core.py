"""Use the retained neighboring canonical-return arithmetic, by tree path."""

import importlib.util
from pathlib import Path

SOURCE = Path(__file__).resolve().parents[3] / 'chart_components/evidence/util/core.py'
SPEC = importlib.util.spec_from_file_location('retained_chart_arithmetic', SOURCE)
if SPEC is None or SPEC.loader is None:
    raise ImportError(f'Cannot load declared arithmetic dependency: {SOURCE}')
CORE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(CORE)

CHARTS = CORE.CHARTS
compose = CORE.compose
inputs = CORE.inputs
need = CORE.need
numerator = CORE.numerator
physical = CORE.physical
source = CORE.source
trace = CORE.trace
transport = CORE.transport
valuation = CORE.valuation
