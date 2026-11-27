"""Native controls and exact reconstruction of a shortcut word."""
import json
import sys
from fractions import Fraction as F
from paths import REPOSITORY, require

PREVIOUS = REPOSITORY / 'wiki/research/g0_cycles/cyclic_lag_minors/closed_source_units/evidence'
sys.path.append(str(PREVIOUS / 'util'))
from sources import SOURCES

CTRL = json.loads((PREVIOUS / 'assets/controls.json').read_text())


def shortcut_from_bits(bits, mu, c):
    a, b = F(1), F(0)
    for bit in bits:
        a, b = (a*mu/2, (b*mu+c)/2) if bit else (a/2, b/2)
    x = b/(1-a)
    labels = []
    for bit in bits:
        labels.append(x)
        require(x.denominator % 2 == 1 and x.numerator % 2 == bit, 'native parity')
        x = (mu*x+c)/2 if bit else x/2
    require(x == labels[0], 'native closing seam')
    return labels
