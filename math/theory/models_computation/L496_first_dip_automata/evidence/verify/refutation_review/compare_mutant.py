"""Is a planted mutation live? Build the author's F_j family from the
pristine extraction and from a mutated copy, and report per-level
language equality (product emptiness of the symmetric difference).

Usage: python3 compare_mutant.py <mutant_dir> <m> <b> <K>
"""

import importlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
# Filed copy: the pristine modules are the card's evidence/ folder (two
# levels up from this record folder) in place of the reviewer's frozen
# extraction path; mechanical path maintenance, no check changed.
PRISTINE = os.path.normpath(os.path.join(HERE, '..', '..'))


def load(path):
    for k in [k for k in sys.modules if k == 'util' or k.startswith('util.')]:
        del sys.modules[k]
    sys.path.insert(0, path)
    dfa = importlib.import_module('util.dfa')
    fd = importlib.import_module('util.first_dip')
    sys.path.pop(0)
    return dfa, fd


def family(dfa, fd, m, b, K):
    hb = dfa.HashCons()
    high = fd.HighPartStates(hb)
    sweep = fd.LevelSweep(m, b)
    prev_b = hb.dfa(hb.DEAD)
    out = []
    for k in range(1, K + 1):
        sweep.advance()
        thr_b = [(sweep.minn[c], sweep.maxu[c]) for c in range(1 << k)]
        b_k = fd.build_level_dfa(k, thr_b, hb, high)
        out.append(dfa.hopcroft(dfa.intersect(b_k, dfa.complement(prev_b))))
        prev_b = b_k
    return out


def symdiff_empty(dfa_mod, x, y):
    prod = dfa_mod._product(x, y, lambda p, q: p != q)
    return dfa_mod.find_accepted(prod)


def main():
    mutant, m, b, K = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    dfa_p, fd_p = load(PRISTINE)
    fam_p = family(dfa_p, fd_p, m, b, K)
    dfa_m, fd_m = load(os.path.abspath(mutant))
    fam_m = family(dfa_m, fd_m, m, b, K)
    live = []
    for j in range(K):
        w = symdiff_empty(dfa_p, fam_p[j], fam_m[j])
        if w is not None:
            live.append((j + 1, dfa_p.decode(w), fam_p[j].n, fam_m[j].n))
    print('mutant', os.path.basename(mutant), 'rig (%d,%+d) K=%d' % (m, b, K))
    if live:
        print('LIVE: language differs at levels (j, witness n, size pristine, size mutant):')
        for row in live:
            print('  ', row)
    else:
        print('DEAD in range: every F_j language identical to pristine')


if __name__ == '__main__':
    main()
