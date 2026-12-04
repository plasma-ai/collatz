"""A long-gap bounded-member alias and its exact local norm projection."""
from pathlib import Path
from itertools import product
import json
import sys

from closing_entropy import mixed_word, literal, require, BLOCKS, g
from source import strip
from forms import bounded


def run():
    w,tau=mixed_word(10)
    src=literal(w)
    K,k=src['K'],w[-1]
    a=next(i for i in range(K-800,K-400) if w[i:i+2]==[1,1] and src['h'][i+2]-src['h'][i]==1)
    b=a+2
    c=next(i for i in range(20) if w[i]==1 and src['h'][i]==src['h'][i+1])
    blocks=[j for j in range((b+20)//4,(b+140)//4) if not tau[j]][:3]
    require(len(blocks)==3,'three fresh blocks in the invisible gap')
    heights=[src['h'][i] for i in (a,b,c,c+1)]
    offset=src['h'][b]-src['h'][c]-k
    root=g.mpq(14,5)*g.mpq(2)**(-offset)
    require(g.remove(abs(root.numerator),2)[0]!=1 or g.remove(root.denominator,2)[0]!=1,'non-dyadic root')
    require(root.numerator%3 and root.denominator%3,'ternary-unit root')
    stats=dict(completions=0,unchanged_height_recipes=0,strict=0,exact_factorizations=0)
    for choices in product(range(4),repeat=3):
        altered=list(w)
        for j,choice in zip(blocks,choices):
            altered[4*j:4*j+4]=BLOCKS[choice]
        ss=literal(altered)
        require([ss['h'][i] for i in (a,b,c,c+1)]==heights,'literal height recipe persists')
        stats['unchanged_height_recipes']+=1
        width=ss['h'][b]-ss['h'][c]
        tri={a:-(g.mpz(1)<<width)+1,b:(g.mpz(1)<<width)-2,c:g.mpz(1)}
        vec,gg=bounded(tri,(c+1,c),-2,1)
        require(gg==1,'actual primitive divisor one')
        z=sum(co*ss['n'][i] for i,co in vec.items())
        A=g.mpq(5*(g.mpz(1)<<width)-14,4)
        require(g.mpq(z,ss['D'])==A*g.mpq(ss['n'][a]+ss['D'],ss['D']),'full constant and scalar factorization')
        require(g.mpq(strip(z),ss['D'])==strip(A.numerator)*g.mpq(strip(ss['n'][a]+ss['D']),ss['D']),'multiplicative norm projection')
        require(strip(A.numerator)>=1,'nonzero dyadic scalar has norm at least one')
        require(g.mpq(2)**offset*root==g.mpq(14,5),'same non-dyadic common root')
        stats['completions']+=1
        stats['exact_factorizations']+=1
        stats['strict']+=strip(z)<ss['D']
    return dict(seed=10,labels=[a,b,c,c+1],heights=heights,free_blocks=blocks,
                closing_exponent=k,width_minus_k=offset,common_root=str(root),stats=stats,
                formula='T=((5*2^width-14)/4)*(x_a+1)',
                standing='Exact finite realization plus algebraic identity; no full bounded-family theorem.')


if __name__=='__main__':
    out=run()
    Path(sys.argv[1]).write_text(json.dumps(out,indent=2))
    print(json.dumps(out),flush=True)
