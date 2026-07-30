#!/usr/bin/env python3
from __future__ import annotations
import argparse, json
from decimal import Decimal, getcontext
from pathlib import Path
p=argparse.ArgumentParser()
p.add_argument('--input',type=Path,required=True)
p.add_argument('--max-length',type=int,required=True)
p.add_argument('--max-seconds',type=float,required=True)
a=p.parse_args()
assert a.max_length>=300 and a.max_seconds>0
d=json.loads(a.input.read_text()); c=d['certificate']
L=c['length']; A=c['legal_words']
expected=97874595907040324930341428660317266888766834904823806227422065271385190
assert d['status']=='pass' and d['width']==[401,200]
assert d['entropy_exponent']==[79,100]
assert d['brute_verified_through']>=16
assert L==300 and A==expected
assert A**100 < 2**(79*L)
# Read the exact count more sharply than the pre-registered 79/100 target.
assert A**10000 < 2**(7861*L)
# lambda<5419/3419 exactly, hence gamma>1419/2000.
assert 3**3419 < 2**5419
getcontext().prec=70
lam=Decimal(3).ln()/Decimal(2).ln()
gamma=(Decimal(2)-lam)/(lam-Decimal(1))
cap=(Decimal(7861)/Decimal(10000))/(Decimal(2)+gamma)
corner=(Decimal(2)+gamma)/(Decimal(7861)/Decimal(10000))
out={
 'status':'pass','L':L,'A_L':str(A),
 'exact_certificate':f'A_L^100 < 2^{79*L}',
 'sharpened_exact_certificate':f'A_L^10000 < 2^{7861*L}',
 'exact_gamma_bound':'3^3419 < 2^5419 => log2(3)<5419/3419 => gamma>1419/2000',
 'exact_parity_cap_bound':'h_parity < 7861/27095',
 'exact_corner_bound':'corner > 27095/7861',
 'log2_A_over_L':str(Decimal(A).ln()/Decimal(2).ln()/Decimal(L)),
 'parity_cap_using_gamma_decimal':str(cap),
 'corner_using_gamma_decimal':str(corner),
}
print(json.dumps(out,indent=2))
