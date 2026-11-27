"""Finite first test of how the free-input quotient changes with the cut."""

from fractions import Fraction as F
from .module_normal_form import Module, pack, data, image, need, norm
from .cross_block import value, QUADS, zero_vector


def run():
    out = []
    for name in ('W1', 'W2'):
        w, d, ns, ts, ls, un = data(name)
        C = (
            {1: 3, 2: 1, 3: -4}
            if name == 'W1'
            else {1: -3, 7: 29, 9: 1, 12: -61, 16: 34}
        )
        Z = zero_vector(QUADS[0], ls, un) if name == 'W1' else None
        for cut in (0, 1, 2, 3, 4, 5, 12, 25, 305):
            wr, lr, ur = [seq[cut:] + seq[:cut] for seq in (w, ls, un)]
            cr = {(i - cut) % len(w): v for i, v in C.items()}
            mod = Module(wr, lr)
            rep, rec = mod.project(cr)
            rec = {
                'word': name,
                'cut': cut,
                'rank': mod.rank,
                'norm': str(norm(F(value(rep, ur), d))),
                'nonunit_content': rec['nonunit_content'],
            }
            if Z:
                zr = {(i - cut) % len(w): v for i, v in Z.items()}
                rec['padding_block_is_formal_zero'] = image(zr, mod.columns) == [0] * 4
                need(value(zr, ur) == 0, 'the padding block stays an evaluated zero')
            out.append(rec)
    w, d, ns, ts, ls, un = pack([1] * 4 + [4])
    for cut in range(len(w)):
        wr, lr = [seq[cut:] + seq[:cut] for seq in (w, ls)]
        mod = Module(wr, lr)
        out.append({'word': w, 'cut': cut, 'rank': mod.rank})
    return out
