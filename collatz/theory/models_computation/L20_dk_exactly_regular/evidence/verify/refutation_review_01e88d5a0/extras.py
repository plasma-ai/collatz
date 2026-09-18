import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[6]))   # the repository root (tools)
sys.path.insert(0, str(HERE.parents[1]))   # the evidence folder (util.dk_dfa)
from l20_independent import class_data, in_dk, EVEN_KS, CLAIMED, build_my_dfa, hopcroft, residual_census
from util.dk_dfa import build_dfa
print('author constructed-state counts (proof table column "constructed"):')
for k in EVEN_KS:
    t0, t1, acc, start = build_dfa(k)
    print(f'  k={k}: {len(acc)}')
print('classes with M_c = 1 at each even k:')
for k in EVEN_KS:
    rows, _ = class_data(k)
    ones = [c for c, (w, dip, N, M) in enumerate(rows) if dip and M == 1]
    Ns = [(c, rows[c][2]) for c in ones]
    print(f'  k={k}: {Ns}  (c, N_c)')
print('aside (not claimed): odd k census and minimal sizes, k = 1..17')
for k in range(1, 18, 2):
    rows, _ = class_data(k)
    Ms = sorted({M for (_, dip, _, M) in rows if dip})
    dfa = build_my_dfa(k, rows)
    h = hopcroft(*dfa[:3])
    cen = residual_census(k, rows)[0]
    print(f'  k={k}: M_c values {Ms}, minimal states hopcroft={h} census={cen}')
