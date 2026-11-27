"""Periodic negative-shadow and complete forward-anchor calibrations."""

from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path


def output_path(name):
    path = Path(__file__).resolve().parents[1] / "output"
    path.mkdir(exist_ok=True)
    return path / name


from inverse_price import BWORDS, INPUT, carry


cycles = []
for code in ("0", "1", "01", "001", "011"):
    e = [int(x) for x in code]
    p = len(e)
    word = "".join(BWORDS[e[j]][e[(j + 1) % p]] for j in range(p))
    fixed = -F(carry(word), 3**(5 * p) - 2**(7 * p))
    inword = "".join(INPUT[x] for x in e)
    source = -F(carry(inword), 3**(5 * p) - 2**(7 * p))
    if not (fixed == (17 * source - [75, 55][e[0]]) / 32):
        raise RuntimeError('Failed obligation: fixed == (17 * source - [75, 55][e[0]]) / 32')
    x = fixed
    states = []
    for bit in word:
        if not (x.denominator % 6 in (1, 5)):
            raise RuntimeError('Failed obligation: x.denominator % 6 in (1, 5)')
        if not (x.numerator % 2 == int(bit)):
            raise RuntimeError('Failed obligation: x.numerator % 2 == int(bit)')
        if not (x < -1):
            raise RuntimeError('Failed obligation: x < -1')
        states.append(x)
        x = (3 * x + 1) / 2 if bit == "1" else x / 2
    if not (x == fixed):
        raise RuntimeError('Failed obligation: x == fixed')
    D = fixed.denominator
    if not (all(D % x.denominator == 0 for x in states)):
        raise RuntimeError('Failed obligation: all((D % x.denominator == 0 for x in states))')
    gaps = [int(D * (-x - 1)) for x in states]
    if not (min(gaps) >= 1):
        raise RuntimeError('Failed obligation: min(gaps) >= 1')
    if not (5 * len(word) - 7 * word.count("1") == 0):
        raise RuntimeError("Failed obligation: 5 * len(word) - 7 * word.count('1') == 0")
    # Exact sufficient tail bound used in the all-length proof.
    if not (F(5, 2)**2 < F(3, 2)**5):
        raise RuntimeError('Failed obligation: F(5, 2) ** 2 < F(3, 2) ** 5')
    cycles.append(dict(code=code, negative_input=str(source), B_fixed=str(fixed),
                       period=len(word), odd_count=word.count("1"), D=D,
                       v_min=min(gaps), v_max=max(gaps), small_core_max=2 * D - 1,
                       cycle_cost_5L_minus_7A=0))

anchors = []
for triple in product((0, 1), repeat=3):
    word = "".join(BWORDS[triple[j]][triple[j + 1]] for j in range(2))
    expected = 1 if triple[0] == 0 else 5 if triple[1] == 1 else 8
    slope, offset = F(1), F(0)
    entries = [(slope, offset)]
    for bit in word:
        if bit == "1":
            slope *= F(3, 2)
            offset = (3 * offset + 1) / 2
        else:
            slope /= 2
            offset /= 2
        entries.append((slope, offset))
    if not (min(entries)[0] == entries[expected][0]):
        raise RuntimeError('Failed obligation: min(entries)[0] == entries[expected][0]')
    a = entries[expected][0] * F(17, 32)
    b = entries[expected][1] - entries[expected][0] * F([75, 55][triple[0]], 32)
    if expected == 1:
        if not ((a, b) == (F(17, 64), -F(75, 64))):
            raise RuntimeError('Failed obligation: (a, b) == (F(17, 64), -F(75, 64))')
    elif expected == 5:
        if not ((a, b) == (F(459, 1024), -F(877, 1024))):
            raise RuntimeError('Failed obligation: (a, b) == (F(459, 1024), -F(877, 1024))')
    else:
        if not ((a, b) == (F(4131, 8192), -F(5333, 8192))):
            raise RuntimeError('Failed obligation: (a, b) == (F(4131, 8192), -F(5333, 8192))')
    inword = "".join(INPUT[x] for x in triple)
    modulus = 2**len(inword)
    n = (-carry(inword) * pow(3**15, -1, modulus)) % modulus
    B = (17 * n - [75, 55][triple[0]]) // 32
    selected = a * n + b
    if not (selected.denominator == 1 and 0 < selected < B):
        raise RuntimeError('Failed obligation: selected.denominator == 1 and 0 < selected < B')
    if not (all(s * B + c >= selected for s, c in entries)):
        raise RuntimeError('Failed obligation: all((s * B + c >= selected for s, c in entries))')
    # All later blocks have P >= (243/128)^2 / 2 >1 and positive carry.
    if not (F(243, 128)**2 / 2 > 1):
        raise RuntimeError('Failed obligation: F(243, 128) ** 2 / 2 > 1')
    row = dict(input="".join(map(str, triple)), clock=expected,
               slope=str(a), offset=str(b), literal_n=n, B=B, minimum=int(selected))
    if expected != 1:
        if not (selected.numerator % 3 == 2):
            raise RuntimeError('Failed obligation: selected.numerator % 3 == 2')
        predecessor = (2 * selected - 1) / 3
        if not (predecessor.denominator == 1 and 0 < predecessor < selected):
            raise RuntimeError('Failed obligation: predecessor.denominator == 1 and 0 < predecessor < selected')
        row["one_odd_predecessor"] = dict(slope=str(2 * a / 3),
                                          offset=str((2 * b - 1) / 3),
                                          value=int(predecessor))
    anchors.append(row)

result = dict(periodic_cycles=cycles, forward_anchors=anchors)
output_path("shadow_checks.json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
