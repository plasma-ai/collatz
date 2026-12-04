"""Exact reset and internal-cylinder test for the width-independent binary repair."""
from obligations import require
from itertools import product
from pathlib import Path
import json
from source import canonical, g, literal, uod_word
word, mc, k = uod_word(1)
base = literal(word)
labs = (300, 400, 500)
cs = canonical(base, labs)
require(int(cs[300]) % 2 and int(cs[400]) % 2, 'exact obligation: int(cs[300]) % 2 and int(cs[400]) % 2')
alphabet = ((3, 1, 1, 1), (1, 3, 1, 1), (1, 1, 3, 1), (1, 1, 1, 3))
modulus = 2 ** 18
out = []
for first, label, fixed in ((75, 300, (400, 500)), (100, 400, (500,))):
    forms = set()
    varying = set()
    pinned = {t: set() for t in fixed}
    for choices in product(range(4), repeat=3):
        w = word[:]
        for j, a in enumerate(choices):
            w[4 * (first + j):4 * (first + j + 1)] = alphabet[a]
        src = literal(w)
        inv = g.invert(src['D'], modulus)
        residues = {t: int(src['n'][t] * inv % modulus) for t in labs}
        forms.add(int(sum((c * residues[t] for t, c in cs.items())) % modulus))
        varying.add(residues[label])
        for t in fixed:
            pinned[t].add(residues[t])
    require(len(forms) == len(varying) == 64, 'exact obligation: len(forms) == len(varying) == 64')
    require(all((len(a) == 1 for a in pinned.values())), 'exact obligation: all((len(a) == 1 for a in pinned.values()))')
    out.append(dict(fresh_first_block=first, labels=labs, coefficients={t: int(c) for t, c in cs.items()}, pinned_labels=list(fixed), form_residues=64, forced_state_residues=64, completions=64, modulus=modulus, closing_exponent=k))
(Path(__file__).resolve().parents[1] / 'output' / 'binary_reset.json').write_text(json.dumps(out, indent=2))
print(json.dumps(out))
