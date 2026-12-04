"""Use the retained affine-band source and literal compiler by public path."""

from importlib import import_module
from pathlib import Path
from types import ModuleType
import sys

from gmpy2 import mpq

EVIDENCE = Path(__file__).resolve().parents[1]
AFFINE = EVIDENCE.parent.parent
GT = AFFINE.parent.parent
ASSETS = EVIDENCE / 'assets'
ROOT = next(p for p in EVIDENCE.parents if (p / 'pyproject.toml').is_file())
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
PREFIX = 'retained_affine_band_util'
package = ModuleType(PREFIX)
package.__path__ = [str(AFFINE / 'evidence/util')]
sys.modules[PREFIX] = package
source = import_module(PREFIX + '.source')
literal = import_module(PREFIX + '.literal')
need = source.need
numerators = source.numerators
exact_profile = source.exact_profile
divide = literal.divide
literal_constant = literal.literal_constant


def affine_at(w, r, j):
    k = len(w)
    forward, back = (j - r) % k, (r - j) % k
    aa, bb = mpq(1), mpq(0)
    if forward <= back:
        for t in range(forward):
            e = w[(r + t) % k]
            aa, bb = 3 * aa / (1 << e), (3 * bb + 1) / (1 << e)
    else:
        for t in range(1, back + 1):
            e = w[(r - t) % k]
            aa, bb = (1 << e) * aa / 3, ((1 << e) * bb - 1) / 3
    return aa, bb
