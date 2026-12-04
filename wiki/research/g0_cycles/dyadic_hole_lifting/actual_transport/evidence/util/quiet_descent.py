"""Finite exact tests of the quiet-descent inequalities.

B is measured on each fixture. These checks test the implication and its
denominator floor; they do not assert a universal quietness constant.
"""
import json
from affine_responses import Source,Q,Z,PERMS,ASSETS,HERE,need,log2
from wrapped_responses import form,gamma_pair


def examine(word,labels,clusters):
    src=Source(word)
    f,g=[form(src,l) for l in labels]
    gamma=gamma_pair(f,g)
    lam=[sum((gamma.get(i,Q(0))*src.mu(0,i) for i in cl),Q(0)) for cl in clusters]
    total=sum(lam,Q(0))
    ws=[src.P*total+sum(lam[j+1:],Q(0))/3 for j in range(len(clusters)-1)]
    ends=[max(cl) for cl in clusters]
    B=max((abs(w)/src.mu(0,b) for w,b in zip(ws,ends)),default=Q(0))
    B0=abs(lam[0])/src.mu(0,ends[0])
    global_bound=(B+B0/3)*src.mu(0,ends[0])
    need(abs(src.P*total)<=global_bound,'first quiet gap bounds the global response')
    smax=max(f['s'],g['s']); tmax=max(f['t'],g['t'])
    rows=[]
    for j in range(len(clusters)-1,0,-1):
        a,b=min(clusters[j]),max(clusters[j])
        floor=src.mu(0,a)/((Z(1)<<(smax+src.S[b]-src.S[a]))*Z(3)**tmax)
        need(not lam[j] or abs(lam[j])>=floor,'whole primitive cluster slope integer grid')
        higher_zero=all(not x for x in lam[j+1:])
        upper=3*B*src.mu(0,ends[j-1])+3*global_bound
        if higher_zero:
            need(abs(lam[j])<=upper,'descending actual upper bound')
        margin=higher_zero and floor>upper
        if margin:
            need(lam[j]==0,'strict margin forces exact vanishing')
        rows.append(dict(cluster=clusters[j],slope_zero=not lam[j],
                         margin_applies=margin,log2_floor=log2(floor),log2_upper=log2(upper)))
    return dict(K=src.K,labels=labels,log2_B=log2(B),log2_B0=log2(B0),rows=rows)


def main():
    data=json.loads((ASSETS/'residual_inputs.json').read_text())
    literal=json.loads((ASSETS/'literal_inputs.json').read_text())['long_source']
    long=[]
    for t,p in zip(literal['types'],literal['permutations']):
        long += [1]*4 if t else list(PERMS[p])
    long += [1,literal['closing']]
    fixtures=json.loads((ASSETS/'cluster_inputs.json').read_text())['descent']
    words={'long':long,'large_low':data['low'][1]['word']}
    rows=[examine(words[row['source']],row['labels'],row['clusters']) for row in fixtures]
    need(any(r['margin_applies'] for row in rows for r in row['rows']),
         'nonvacuous exact descent margin test')
    need(any(not r['slope_zero'] for row in rows for r in row['rows']),
         'nonzero high cluster is retained in the test')
    (HERE/'quiet_descent.json').write_text(json.dumps(dict(examples=rows),indent=2)+'\n')
    print('descent inequalities',len(rows),'fixtures;',
          sum(r['margin_applies'] for row in rows for r in row['rows']),'strict margins',flush=True)


if __name__=='__main__':
    main()
