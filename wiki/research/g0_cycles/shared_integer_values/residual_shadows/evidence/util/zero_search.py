"""Target the repeated-family root -4 rather than sample more norm gcds."""
import json
from itertools import combinations

from .arithmetic import A


def compositions(n,k):
    for cuts in combinations(range(1,n),k-1):
        cc=(0,)+cuts+(n,)
        yield tuple(cc[i+1]-cc[i] for i in range(k))


def run(output):
    rows=[]
    count=0
    for k in range(2,14):
        for total in range(k+1,2*k):
            if 2**total<=3**k or 2**total*3**k>10**k:
                continue
            for w in compositions(total,k):
                if any(w[j:]+w[:j]<=w for j in range(1,k)):
                    continue
                d,ns=A.numerators(w)
                if min(ns)<3*d:
                    continue
                count+=1
                # Check every permitted normalized root, not one prescribed cut.
                ps=A.ALGEBRA.prefixes(w)
                low=min(k*ps[i]-total*i for i in range(k))
                for cut in range(k):
                    if k*ps[cut]-total*cut != low:
                        continue
                    wr=list(w[cut:]+w[:cut])
                    P=A.polynomial([1]*k,wr)
                    if P(-4)==0:
                        multiplicity=0
                        PP=P
                        while PP(-4)==0:
                            multiplicity+=1
                            PP=PP.derivative()
                        rec=dict(word=wr,D=d,minimum=[min(ns),d],multiplicity=multiplicity,
                                 pair=A.inspect(wr)['entry_pair'])
                        rows.append(rec)
                        print('ROOT',json.dumps(rec),flush=True)
        print('K',k,'words',count,'rooted_zeros',len(rows),flush=True)
    A.require(count == 12625 and len(rows) == 62, 'complete stated root search')
    A.require(all(r['multiplicity'] == 1 or r['word'] == [3,1,1] for r in rows),
              'exact finite multiplicity classification')
    (output/'zero_roots.json').write_text(json.dumps(dict(words=count,rows=rows),indent=2)+'\n')
