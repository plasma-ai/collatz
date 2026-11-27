"""Check retained positive integer rays directly; no LP solver is consumed."""

import json
from pathlib import Path

from .filter_checks import R, cylinder, native, need
from .paid_filters import tail_norm


def fixtures():
    return json.loads((Path(__file__).resolve().parents[1] / 'assets/filter_rays.json').read_text())


def make_words():
    return {key: [int(e) for e in value] for key, value in fixtures()['words'].items()}


def price(bits, c, m, g):
    need(all(isinstance(x, int) and x >= 0 for x in c) and any(c),
         "nonzero nonnegative integer filter")
    d = len(c) - 1
    need(len(bits) >= m + d + 1, "both complete filtered windows")
    s = [sum(c[j] * bits[i + j] for j in range(d + 1)) for i in range(m + 1)]
    need(len(set(s)) == 1, "adjacent repeated filtered words")
    vals, actual = native(g)
    need(actual[:len(bits)] == bits, "one unchanged positive source")
    A0 = sum(c[j] * vals[j] for j in range(d + 1))
    A1 = sum(c[j] * vals[j + 1] for j in range(d + 1))
    D = A1 - A0
    cp = sum(c[j] * R**j for j in range(d + 1))
    U = tail_norm(c)
    L = cp / 8
    need(D > 0, "nonnegative filter has no zero-root branch")
    need((A0+s[0]) % 8**(m+1) == 0, "all m+1 divisions paid")
    need(D % 8**m == 0, "exact divisibility at full endpoint")
    need(U == sum(c), "nonnegative tail norm is coefficient mass")
    F = (8**m - 2 * U) / L - 1
    # g_j+1 <= r^j(g+1), so K_j=(g_j+e_j)/8 <= r^j(g+1)/8.
    Fplus = 8**(m + 1) / cp - 1
    need(F < g and Fplus <= g, "both paid bounds retain the original source")
    return dict(c=c, degree=d, mass=sum(c), evaluation=str(cp), norm=str(U),
                floor=str(F), positive_floor=str(Fplus), difference=D,
                source=g, full_lifetime=len(actual), output=s[0])



def check():
    words = make_words()
    rows = fixtures()['positive_rays']
    expected = {(name, m, ratio*m) for name in words
                for m in (2,4,8,12,16) for ratio in (2,4)}
    actual = {(r['name'], r['m'], r['requested_degree']) for r in rows}
    need(len(rows) == 40 and actual == expected, 'entire four-word, five-length, two-degree grid')
    for fixture in rows:
        bits = words[fixture['name']]
        c, m = fixture['c'], fixture['m']
        need(len(c) == fixture['requested_degree']+1, 'complete retained coefficient vector')
        result = price(bits, c, m, cylinder(bits))
        if fixture['name'] == 'no000' and m == 16:
            need(result['mass'] == 1451, 'dense primitive-ray coefficient cost')
