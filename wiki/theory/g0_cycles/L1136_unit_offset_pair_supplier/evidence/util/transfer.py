"""Reuse the retained exact residue and envelope implementation by its path."""
from pathlib import Path
import importlib.util
ROOT = next(p for p in Path(__file__).resolve().parents if (p / "wiki").is_dir())
SOURCE = ROOT / "wiki/theory/g0_cycles/L1134_adjacent_modulus_descent/evidence/util/transfer.py"
spec = importlib.util.spec_from_file_location("retained_transfer", SOURCE)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
WORD_PATH = module.WORD_PATH
require = module.require
rotations = module.rotations
stripped = module.stripped
tables = module.tables
local_residue = module.local_residue
envelope = module.envelope
upper_table = module.upper_table
signature_transfer = module.signature_transfer
controls = module.controls
