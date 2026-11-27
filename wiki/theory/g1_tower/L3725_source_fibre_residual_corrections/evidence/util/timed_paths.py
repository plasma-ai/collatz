"""Reconstruct both formal paths of each retained actual timed relation."""
from fractions import Fraction as F
import residual_model as c
from residual_model import require

def generators(word, a, toll):
    out = [(1, (F(a, 2), ())), (1, (F(1, 2), ()))]
    A = F(1)
    B = F(0)
    forms = []
    for t, bit in enumerate(word):
        if not t or word[t - 1] != bit:
            al = (a - 2) * A
            be = (a - 2) * B + (toll if bit else 0)
            forms.append((t, (al, ((-be / al, 1),))))
        if bit:
            A *= F(a, 2)
            B = (a * B + toll) / 2
        else:
            A /= 2
            B /= 2
    t0, g0 = forms[0]
    out.extend(((t, c.mulg(g, c.invg(g0))) for t, g in forms[1:]))
    return out

def paths(gens, relation):
    output = []
    for sign in [1, -1]:
        t = 0
        g = c.ONE
        path = [(t, g)]
        for key, e in zip(gens, relation):
            if e * sign > 0:
                for _ in range(abs(e)):
                    t += key[0]
                    g = c.mulg(g, key[1])
                    path.append((t, g))
        output.append(path)
    require(output[0][-1][0] == output[1][-1][0], 'exact retained identity')
    require(output[0][-1] != output[1][-1], 'exact retained identity')
    return output
