"""Replay precision-crossing cases on the actual large positive integers.

Long pure packet blocks use their proved exact power identity. All other
forward and inverse edges are replayed literally, with integer guards.
"""
from fractions import Fraction as F
from pathlib import Path
import importlib.util
import json

P = Path(__file__).with_name('verify_compiler.py')
spec = importlib.util.spec_from_file_location('literal', P)
V = importlib.util.module_from_spec(spec)
spec.loader.exec_module(V)


def main():
    rows = json.loads((Path(__file__).resolve().parents[1] / 'assets/targeted_complement.json').read_text())
    out = []
    for r in rows:
        h = r['h']
        if h not in (20, 21):
            continue
        K, t = 2**h, h+3
        power3 = 3**K
        original = (1 << (1+3*(K//2)))-3
        x = 2*power3-3
        V.require(((original+3) >> (3*(K//2)))*power3 == x+3, 'exact source packet')
        f = 'o'*t+r['g']
        meeting = V.literal(x, f)
        G = r['H']+'V'*r['T']+r['J']
        end = V.run_inverse(meeting, G)
        aJ = sum(c != 'P' for c in r['J'])
        bJ = sum(1 if c == 'V' else 2 for c in r['J'])
        Lnew, Knew = 1+r['d']+bJ, K-aJ
        V.require(Lnew >= 0 and Knew >= 0, 'actual factor exponents')
        V.require(end+3 == (power3//3**aJ) << Lnew, 'exact mixed endpoint')
        owner = (1 << (Lnew+3*(Knew//2)))*3**(Knew % 2)-3
        ratio = F(r['shifted_original_ratio'])
        V.require(ratio.denominator*(owner+3) == ratio.numerator*(original+3), 'exact original ratio')
        V.require(0 <= owner < original, 'unchanged original')
        # The forward packet from owner to end, checked using exact large
        # integers without iterating a million copies of the same packet.
        V.require(((owner+3) >> (3*(Knew//2)))*(power3//3**(aJ+Knew % 2)) == end+3,
                  'exact owner packet')
        y = end
        for _ in G:
            y = V.S(y)
        V.require(y == meeting, 'literal common future after packet')
        row = dict(h=h, original_bits=original.bit_length(), owner_bits=owner.bit_length(),
                   meeting_bits=meeting.bit_length(), forward_clock=K+len(f),
                   inverse_clock=2*(Knew//2)+len(G), ratio=str(ratio),
                   full_binary_precision=r['binary_precision'])
        out.append(row)
        print(json.dumps(row), flush=True)
    (Path(__file__).resolve().parents[1] / 'output' / 'verify_large_complement.json').write_text(json.dumps(out, indent=2)+'\n')


if __name__ == '__main__':
    (Path(__file__).resolve().parents[1] / 'output').mkdir(exist_ok=True)
    main()
