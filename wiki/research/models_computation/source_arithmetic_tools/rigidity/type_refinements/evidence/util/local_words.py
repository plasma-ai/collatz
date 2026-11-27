"""Exact tests of local-word contact restrictions; finite calibrations only."""
from common import OUT, require
from pathlib import Path
import json
import sys
from fractions import Fraction
from math import gcd
from flint import fmpz_mat, nmod_mat

ROOT = Path(__file__).resolve().parents[8]
BASE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(BASE / 'normal_windows/evidence/util'))
import core

OUT = Path(__file__).resolve().parents[1] / 'output'

def grouped(word, n, k, ell):
    types = [tuple(word[j:j+ell]) for j in range(n)]
    require(all(len(t) == ell for t in types), 'local_words: all((len(t) == ell for t in types))')
    alphabet = sorted(set(types))
    number = {t:i for i,t in enumerate(alphabet)}
    groups = [[j for j,t in enumerate(types) if t == a] for a in alphabet]
    columns = [[sum(word[j+i] for j in group) for i in range(k)] for group in groups]
    return groups, columns

def ge(row, p, q, k):
    r = Fraction(p,q)
    value = sum(a*r**j for j,a in enumerate(row))
    mass = max(sum(max(a,0) for a in row), sum(max(-a,0) for a in row))
    return bool(abs(value) >= Fraction(q,p)**k * mass)

def test(name, word, n, k, ells, kernels=True):
    records=[]
    for ell in ells:
        groups, matrix=grouped(word,n,k,ell)
        rank=int(nmod_mat(matrix,1000000007).rank())
        item=dict(name=name,n=n,k=k,ell=ell,types=len(groups),rank_mod_prime=rank)
        if rank == len(groups):
            item['kernel_dimension']=0
        elif kernels:
            # HNF on [M | I] gives the full integer kernel, with no
            # assumption that a rational nullspace is saturated.
            kb=core.rows(core.kernel(matrix))
            lifted=[]
            for a in kb:
                row=[0]*n
                for coeff, group in zip(a,groups):
                    for j in group:
                        row[j]=coeff
                require(all(sum(row[j]*word[j+i] for j in range(n))==0 for i in range(k)), 'local_words: all((sum((row[j] * word[j + i] for j in range(n))) == 0 for i in range(k)))')
                lifted.append(row)
            if lifted:
                lifted=core.rows(fmpz_mat(lifted).lll())
            item['kernel_dimension']=len(lifted)
            item['basis_norms']=[sum(map(abs,row)) for row in lifted]
            item['useful_rows']=[]
            for p,q,chart in core.NATIVE:
                candidates=[row for row in lifted if ge(row,p,q,k)]
                if candidates:
                    row=min(candidates,key=lambda r:sum(map(abs,r)))
                    # Whole original realization is explicitly finite and
                    # may differ between lengths; no fixed-source inference.
                    ys=core.realized(p,q,word[:n+k-1],chart)
                    paid=core.full_pair(ys,word,row,p,q,chart,k)
                    item['useful_rows'].append(dict(p=p,q=q,norm=sum(map(abs,row)),
                        factor_test_sufficient=sum(map(abs,row))<=2**k,
                        row=row, full_price=paid))
        print(json.dumps({k:v for k,v in item.items() if k not in ('basis_norms','useful_rows')}),flush=True)
        if 'useful_rows' in item:
            print('useful norms', [(r['p'],r['norm']) for r in item['useful_rows']],flush=True)
        records.append(item)
    return records

def main():
    out=[]
    fixture=json.loads((BASE/'geometric_rows/evidence/assets/dense_direction.json').read_text())
    word=list(map(int,fixture['word']))
    out+=test('norm26',word,65,32,[4,5,6,7,8,12])
    inter=json.loads((BASE/'useful_rows/evidence/assets/interleaved_word.json').read_text())
    word=list(map(int,inter['word']))+[1]+[0]*429
    out+=test('interleaved',word,862,431,[8,9,10,12,16,24],kernels=False)
    for wanted in (32,64,128):
        word,_=core.word('signed_quartic',4*wanted)
        n=core.next_normal(word,wanted)
        out+=test('signed_quartic',word,n,n//2,
                  sorted({(n//2).bit_length()-1,(n//2).bit_length(),(n//2).bit_length()+1}))
    (OUT/'local_words.json').write_text(json.dumps(out,indent=2)+'\n')
    return 0

if __name__=='__main__':
    raise SystemExit(main())
