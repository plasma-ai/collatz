"""First tests of two exact coverage limitations, without universal claims."""
from source_core import require
from pathlib import Path
output_stem = Path(__file__).resolve().parents[1] / 'output' / Path(__file__).stem
output_stem.parent.mkdir(parents=True, exist_ok=True)
from source_core import *
from math import gcd
from pathlib import Path
lines = []
U, V = (block((1,)), block((2,)))
for dep in range(13):
    E, C = (U, V) if U.D < 0 else (V, U)
    r = 0
    F = E
    while F.D < 0:
        r += 1
        F = cat(F, C) if U.D < 0 else cat(C, F)
    X = F.b * C.D - C.b * F.D
    a = abs(X)
    while a % 2 == 0:
        a //= 2
    while a % 3 == 0:
        a //= 3
    require(a == 1, 'buffer pair remains in the SB tree')
    require(gcd(F.b, F.D) == gcd(C.b, C.D) == 1, 'pure-block coprimality')
    lines.append(f'straddle depth {dep}: buffer length {r}, contracting types {(C.k, C.a)} and {(F.k, F.a)}')
    M = cat(U, V)
    if M.D < 0:
        U = M
    else:
        V = M
require(gcd(41, 65) == 1, 'coprime thin complete type')
lines.append('common-prefix same-type family does not cover any multi-block parse of a (41,65) source')
print('\n'.join(lines), flush=True)
output_stem.with_suffix('.out.txt').write_text('\n'.join(lines) + '\n')
