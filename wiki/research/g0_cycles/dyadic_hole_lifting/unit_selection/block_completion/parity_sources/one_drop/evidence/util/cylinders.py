"""Literal UOD cylinder atoms, including ternary transport through the large drop."""
from obligations import require
from collections import Counter
from itertools import product
from pathlib import Path
import json
import time
from source import g, literal, uod_word

def main():
    start = time.monotonic()
    word, mc, k = uod_word(1)
    alphabet = ((3, 1, 1, 1), (1, 3, 1, 1), (1, 1, 3, 1), (1, 1, 1, 3))
    rows = []
    for name, first, read, mod in (('binary_future', 100, 400, 2 ** 18), ('ternary_across_drop', mc - 3, 0, 3 ** 13)):
        residues = Counter()
        for choices in product(range(4), repeat=3):
            w = word[:]
            for j, a in enumerate(choices):
                w[4 * (first + j):4 * (first + j + 1)] = alphabet[a]
            src = literal(w)
            residue = int(src['n'][read] * g.invert(src['D'], mod) % mod)
            residues[residue] += 1
        require(len(residues) == 64 and max(residues.values()) == 1, 'exact obligation: len(residues) == 64 and max(residues.values()) == 1')
        rows.append(dict(name=name, block_start=first, read_row=read, modulus=mod, completions=64, distinct=64, max_mass='1/64', closing_exponent=k))
    out = dict(checks=rows, seconds=time.monotonic() - start)
    (Path(__file__).resolve().parents[1] / 'output' / 'cylinders.json').write_text(json.dumps(out, indent=2))
    print(json.dumps(out), flush=True)
if __name__ == '__main__':
    main()
