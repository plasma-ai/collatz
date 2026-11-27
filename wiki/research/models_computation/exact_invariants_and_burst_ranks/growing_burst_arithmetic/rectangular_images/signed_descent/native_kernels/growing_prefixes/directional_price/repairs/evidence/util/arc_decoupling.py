"""Exact obstruction to forgetting the component in FLP's folded coordinate."""
from checks import require
from fractions import Fraction as F
from pathlib import Path
import json
HERE = Path(__file__).resolve().parents[1] / 'output'
ASSETS = Path(__file__).resolve().parents[1] / 'assets'
HERE.mkdir(exist_ok=True)

def run():
    p, q, R = (243, 128, 115)
    r = F(p, q)
    s = F(106, 115)
    w = F(13, 115 * 243)
    v = F(13, 230)
    out = []
    for e in (0, 1):
        ep = 1 - e
        h = (-106 - 2 * e + ep) * pow(p, -1, q) % q
        hp = F(p * h + 106 + 2 * e - ep, q)
        require(hp.denominator == 1, 'hp.denominator == 1')
        theta = v + e
        u = s + theta / q
        vp = r * v + (r - 2) * e
        up = s + (vp + ep) / q
        xi = h + u
        require(r * xi == hp + up, 'r * xi == hp + up')
        if e == 0:
            require(s < u < s + w, 's < u < s + w')
        else:
            require(s + F(1, R) - w < u < s + F(1, R), 's + F(1, R) - w < u < s + F(1, R)')
        if ep == 0:
            require(s < up < s + w, 's < up < s + w')
        else:
            require(s + F(1, R) - w < up < s + F(1, R), 's + F(1, R) - w < up < s + F(1, R)')
        out.append(dict(e=e, e_next=ep, h=h, h_next=str(hp), xi=str(xi), u=str(u), folded_theta=str(v), folded_theta_next=str(vp)))
    require(out[0]['folded_theta_next'] != out[1]['folded_theta_next'], "out[0]['folded_theta_next'] != out[1]['folded_theta_next']")
    return out
