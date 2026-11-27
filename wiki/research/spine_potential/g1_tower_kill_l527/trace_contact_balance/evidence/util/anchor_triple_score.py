"""Compare the complete triple score on the retained shortest pair row."""
import sys,json
from pathlib import Path
from confluent_content import *

def run(k,a):
    T,r,c,b,h=params(k);A=2**(2*k+25);B=a**(2*k+18)
    G=fmpz_poly(list(M.signs(r)))
    rows=load_basis(k)['P']
    row=min(rows,key=lambda v:sum(x*x for x in v))
    U=(fmpz_poly(row[:h+1]),fmpz_poly(row[h+1:]))
    _,_,gg,nn,mv=triple_data(U,G,T,h,A,B)
    logM=log2(int(mv.numerator))-log2(int(mv.denominator))
    score=log2(gg)+.5*log2(nn)-logM
    print(json.dumps({'k':k,'a':a,'retained_shortest_pair_log2':.5*log2(sum(x*x for x in row)),
                     'triple_log2':.5*log2(nn),'triple_M_log2':logM,'g':str(gg),
                     'triple_score_log2':score}),flush=True)

if __name__=='__main__':
    for k in (3,4,5):
        for a in (3,5):run(k,a)
