"""One incoming compressed block, two intercepts, all four future guards."""
from support import require
from pathlib import Path
from fractions import Fraction
import importlib.util
import json
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('affine', HERE.parents[2] / 'L6074_guarded_source_shadows/evidence/util/affine_shadow.py')
af = importlib.util.module_from_spec(spec)
spec.loader.exec_module(af)

def smooth23(n):
    for p in (2, 3):
        while n % p == 0:
            n //= p
    return n == 1

def enumerate_maps():
    cs = af.carry_dictionary(1)
    maps = []
    for c00 in cs:
        for c01 in cs:
            D = c01 - c00
            for c10 in cs:
                E = c00 - c10
                c11 = c10 + D
                if c11 not in cs:
                    continue
                A = 243 * D - 128 * E
                if A <= 0:
                    continue
                num = 106 * A - 243 * c00
                if num % 115:
                    continue
                B0 = num // 115
                B1 = B0 + E
                require('A * 106 + 128 * B0 == 243 * (B0 + c00)', A * 106 + 128 * B0 == 243 * (B0 + c00))
                require('A * 107 + 128 * B1 == 243 * (B0 + c01)', A * 107 + 128 * B1 == 243 * (B0 + c01))
                words = [cs[c] for c in (c00, c01, c10, c11)]
                for e in (0, 1):
                    old = 106 + e
                    for d in (0, 1):
                        new = 106 + d
                        r = 18 if new == 106 else 87
                        h = r + 128 * ((old * pow(128, -1, 243) - r) * pow(128, -1, 243) % 243)
                        if not h:
                            h = 128 * 243
                        B = (B0, B1)[e]
                        require('(A * h + B) % 243 == 0', (A * h + B) % 243 == 0)
                        x = (A * h + B) // 243
                        while x <= 0:
                            h += 128 * 243
                            x = (A * h + B) // 243
                        h1 = (243 * h + new) // 128
                        require('128 * h1 == 243 * h + new', 128 * h1 == 243 * h + new)
                        y = af.replay(x, words[2 * e + d])
                        require('243 * y == A * h1 + (B0, B1)[d]', 243 * y == A * h1 + (B0, B1)[d])
                ratio = Fraction(27 * A, 65536)
                low = Fraction(1)
                for w in words:
                    oo = 0
                    for jj, bit in enumerate(w, 1):
                        oo += int(bit)
                        low = min(low, Fraction(3 ** oo, 2 ** jj))
                if smooth23(A):
                    require('ratio * low >= 1', ratio * low >= 1)
                if ratio * low < 1:
                    require('A % 17 == 0', A % 17 == 0)
                maps.append({'A': A, 'B': [B0, B1], 'words': words, 'ratio_after_two_original_blocks': str(ratio), 'phase_lower_bound': str(ratio * low), 'smooth23': smooth23(A)})
    return sorted(maps, key=lambda r: (r['A'], r['B']))
