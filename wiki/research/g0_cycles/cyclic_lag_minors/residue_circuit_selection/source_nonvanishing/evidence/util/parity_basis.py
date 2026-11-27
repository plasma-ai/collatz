"""Parity-adapted circuit construction, with exact local-class divisors.

Connect a pair of odd edges at their shared left vertex through an even-only
forest. One signed even fundamental cycle may be added. The odd part stays
one phase difference, so the form and its shift cannot both vanish on a
primitive source. All choices use word-derived rows and paid height bounds.
"""
from nonvanishing_paths import OUTPUT, ROOT, SUPPORT
from checks import require
import json
import math
from fractions import Fraction as F

from interval_covers import (
    HERE, ASSET, source, shortcut, mass_bins, affine_rows, context_residues,
    graph_cycles, form, root_class, native_controls, from_bits, norm,
)


def parity_basis(indices, bits, residues, weights):
    """One connecting forest path for every admissible pair of odd edges."""
    vertices={}
    def vid(key):
        if key not in vertices:
            vertices[key]=len(vertices)
        return vertices[key]
    edges={i:(vid((0,residues[i][0])),vid((1,residues[i][1]))) for i in indices}
    n=len(vertices)
    parent=list(range(n))
    tree=[[] for _ in range(n)]
    def root(v):
        while parent[v]!=v:
            parent[v]=parent[parent[v]]
            v=parent[v]
        return v
    even=[i for i in indices if not bits[i%len(bits)]]
    for i in sorted(even,key=lambda i:(weights[i],i)):
        u,v=edges[i]
        a,b=root(u),root(v)
        if a==b:
            continue
        parent[a]=b
        # Edge orientation is left to right.
        tree[u].append((v,i,1))
        tree[v].append((u,i,-1))
    groups={}
    for i in indices:
        if bits[i%len(bits)]:
            u,v=edges[i]
            groups.setdefault((u,root(v)),[]).append(i)
    cycles=[]
    for group in groups.values():
        for a,i in enumerate(group):
            # A breadth first tree traversal supplies all target paths once.
            start=edges[i][1]
            prev={start:None}
            queue=[start]
            for u in queue:
                for v,k,sgn in tree[u]:
                    if v not in prev:
                        prev[v]=(u,k,sgn)
                        queue.append(v)
            for j in group[a+1:]:
                target=edges[j][1]
                require((target in prev), 'parity_basis: target in prev')
                coeff={i:1,j:-1}
                while target!=start:
                    before,k,sgn=prev[target]
                    # The even path runs from right(i) to right(j),
                    # cancelling the boundary of the two odd edges.
                    coeff[k]=coeff.get(k,0)+sgn
                    target=before
                coeff={k:c for k,c in coeff.items() if c}
                left={};right={}
                for k,c in coeff.items():
                    u,v,_=residues[k]
                    left[u]=left.get(u,0)+c
                    right[v]=right.get(v,0)+c
                require((not any(left.values()) and not any(right.values())), 'parity_basis: not any(left.values()) and not any(right.values())')
                require((sorted((k,c) for k,c in coeff.items() if bits[k%len(bits)])==[(i,1),(j,-1)]), 'parity_basis: sorted((k,c) for k,c in coeff.items() if bits[k%len(bits)])==[(i,1),(j,-1)]')
                cycles.append((i,j,coeff))
    even_cycles,_=graph_cycles(even,residues,weights)
    return cycles,even_cycles


def add(c,e,sgn):
    ans=dict(c)
    for k,v in e.items():
        ans[k]=ans.get(k,0)+sgn*v
        if not ans[k]:
            del ans[k]
    return ans


def native_part(n,mu=3):
    n=abs(n)
    if not n:
        return 0
    ans=1
    for p in (2,mu):
        while n%p==0:
            ans*=p
            n//=p
    return ans


def native_rows(bits, right, mu, forcing):
    rows={0:(F(1),F(0))}
    for i in range(right):
        a,b=rows[i]
        p=mu if bits[i%len(bits)] else 1
        rows[i+1]=(p*a/2,(p*b+forcing*bits[i%len(bits)])/2)
    return rows


def test(name,w,left,right,h,t):
    D,odd=source(w)
    cut=min(range(len(w)),key=odd.__getitem__)
    wr=w[cut:]+w[:cut]
    D,odd=source(wr)
    bits=shortcut(wr)
    lo,hi=mass_bins(wr,16)
    indices=list(range(left,right+1))
    rows=affine_rows(bits,list(range(left,right+2)))
    residues={i:context_residues(bits,i,h,t) for i in indices}
    ends={i:tuple(a*x+b for x in (lo,hi)) for i,(a,b) in rows.items()}
    scale=math.lcm(*(x.denominator for es in ends.values() for x in es))
    ends={i:tuple(int(scale*x) for x in es) for i,es in ends.items()}
    weights={i:sum(ends[i]) for i in indices}
    cycles,evens=parity_basis(indices,bits,residues,weights)
    L=min([0]+[residues[i][2][0] for i in indices])
    R=max([0]+[residues[i][2][1] for i in indices])
    r,Q=root_class(bits,L,R)
    values={i:(a*r+b,a*Q) for i,(a,b) in rows.items()}
    require((all(x.denominator==1 for v in values.values() for x in v)), 'parity_basis: all(x.denominator==1 for v in values.values() for x in v)')
    values={i:tuple(map(int,v)) for i,v in values.items()}
    M=(1<<h)*3**t
    def datum(c):
        end=tuple(sum(k*ends[i][s] for i,k in c.items()) for s in (0,1))
        loc=tuple(sum(k*values[i][s] for i,k in c.items()) for s in (0,1))
        return end+loc
    even_data=[datum(e) for e in evens]
    best_raw=best_full=None
    best_raw_measure=best_full_measure=None
    checked=raw_success=full_success=0
    feasible_odd_pairs=0
    print(name,'constructed',len(cycles),'odd paths and',len(evens),'even cycles',flush=True)
    for i,j,base in cycles:
        O=tuple(ends[i][s]-ends[j][s] for s in (0,1))
        Ol=tuple(values[i][s]-values[j][s] for s in (0,1))
        odd_divisor=(1<<h)*math.gcd(3**t,residues[i][1]-residues[j][1])
        transported=math.gcd(M//2,odd_divisor)
        if all(2*abs(v)<scale*(M+2*transported) for v in O):
            feasible_odd_pairs+=1
        bdata=datum(base)
        for eindex,sgn in [(-1,0)]+[(k,s) for k in range(len(evens)) for s in (-1,1)]:
            dd=bdata if eindex<0 else tuple(x+sgn*y for x,y in zip(bdata,even_data[eindex]))
            shifted=tuple(dd[k]+2*(O+Ol)[k] for k in range(4))
            require((all(v%2==0 for v in shifted)), 'parity_basis: all(v%2==0 for v in shifted)')
            shifted=tuple(v//2 for v in shifted)
            fp=max(abs(dd[0]),abs(dd[1]))
            ft=max(abs(shifted[0]),abs(shifted[1]))
            raw=max(F(fp,M),F(ft,transported))
            mf=native_part(math.gcd(dd[2],dd[3]))
            mt=native_part(math.gcd(shifted[2],shifted[3]))
            # A zero affine form imposes no extra restriction; use the
            # already-proved positive modulus in its zero bound.
            if not mf:
                require((fp==0), 'parity_basis: fp==0')
                mf=M
            if not mt:
                require((ft==0), 'parity_basis: ft==0')
                mt=transported
            require((mf%M==0 and mt%transported==0), 'parity_basis: mf%M==0 and mt%transported==0')
            complete=max(F(fp,mf),F(ft,mt))
            checked+=1
            raw_success+=raw<scale
            full_success+=complete<scale
            improves_raw=best_raw_measure is None or raw<best_raw_measure
            improves_full=best_full_measure is None or complete<best_full_measure
            if not (improves_raw or improves_full):
                continue
            c=base if eindex<0 else add(base,evens[eindex],sgn)
            p=form(c,rows)
            sh=form({k+1:v for k,v in c.items()},rows)
            record={'support':sorted(c.items()),'odd_pair':[i,j],
                'l1':sum(map(abs,c.values())), 'even_adjustment':eindex,'even_sign':sgn,
                'form':list(map(str,p)),'shifted_form':list(map(str,sh)),
                'graph_divisors':[M,transported],
                'complete_native_divisors':[str(mf),str(mt)],
                'raw_bound':str(raw/scale),'full_bound':str(complete/scale),
                'two_independent_affine_forms':bool(p[0]*sh[1]-p[1]*sh[0]),
                'has_even_support':any(not bits[k%len(bits)] for k in c),
                'same_phase_pair':residues[i][:2]==residues[j][:2]}
            if improves_raw:
                best_raw=dict(record)
                best_raw_measure=raw
            if improves_full:
                best_full=dict(record)
                best_full_measure=complete
    # Replay only after the word/height selection is complete.
    z=F(odd[0],D)
    for record in [best_raw,best_full]:
        if record is None:
            continue
        p,sh=[list(map(F,record[k])) for k in ('form','shifted_form')]
        v=p[0]*z+p[1]
        vn=sh[0]*z+sh[1]
        i,j=record['odd_pair']
        od=(rows[i][0]-rows[j][0])*z+rows[i][1]-rows[j][1]
        require((od and (v or vn) and 2*vn==v+2*od), 'parity_basis: od and (v or vn) and 2*vn==v+2*od')
        record['actual_native_bounds']=list(map(str,[abs(v)/int(record['complete_native_divisors'][0]),
            abs(vn)/int(record['complete_native_divisors'][1])]))
    out={'name':name,'phase_window':[left,right],'h':h,'t':t,'graph_M':M,
        'complete_window':[L,R],'complete_Q_bits':Q.bit_length(),
        'odd_pair_paths':len(cycles),'even_fundamental_cycles':len(evens),
        'tested_forms':checked,'endpoint_feasible_odd_pairs':feasible_odd_pairs,
        'graph_divisor_successes':raw_success,'complete_divisor_successes':full_success,
        'best_graph':best_raw,'best_complete':best_full}
    print(name,'paths',len(cycles),'even cycles',len(evens),'tested',checked,
        'strict raw',raw_success,'strict complete',full_success,
        'best',None if best_full is None else float(F(best_full['full_bound'])),flush=True)
    return out


def controls(data):
    count=zero_f=nonzero_forms=class_tests=0
    examples=[]
    for name,bits,mu,c in native_controls(data):
        xs,forcing=from_bits(bits,mu,c)
        rows=native_rows(bits,len(bits)+1,mu,forcing)
        for h,t in [(2,1),(4,2),(6,3)]:
            indices=list(range(len(bits)))
            residues={i:context_residues(bits,i,h,t,mu,forcing) for i in indices}
            cycles,evens=parity_basis(indices,bits,residues,dict(enumerate(xs)))
            L=min([0]+[residues[i][2][0] for i in indices])
            R=max([0]+[residues[i][2][1] for i in indices])
            r,Q=root_class(bits,L,R,mu,forcing)
            require(((xs[0]-r)%Q==0), 'parity_basis: (xs[0]-r)%Q==0')
            for i,j,base in cycles:
                for e,sgn in [({},0)]+[(e,s) for e in evens for s in (-1,1)]:
                    coeff=add(base,e,sgn)
                    p=form(coeff,rows)
                    sh=form({k+1:v for k,v in coeff.items()},rows)
                    v=sum(k*xs[u] for u,k in coeff.items())
                    vn=sum(k*xs[(u+1)%len(bits)] for u,k in coeff.items())
                    require((2*vn==v+(mu-1)*(xs[i]-xs[j]) and (v or vn)), 'parity_basis: 2*vn==v+(mu-1)*(xs[i]-xs[j]) and (v or vn)')
                    for pol,val in [(p,v),(sh,vn)]:
                        a,b=pol
                        lift,slope=a*r+b,a*Q
                        require((lift.denominator==slope.denominator==1), 'parity_basis: lift.denominator==slope.denominator==1')
                        g=math.gcd(lift.numerator,slope.numerator)
                        require((not g or val%g==0), 'parity_basis: not g or val%g==0')
                        if val:
                            require((norm(val,mu)>=1), 'parity_basis: norm(val,mu)>=1')
                            nonzero_forms+=1
                        class_tests+=1
                    count+=1
                    if not v:
                        zero_f+=1
                        if len(examples)<3:
                            examples.append({'name':name,'h':h,'t':t,'forcing':forcing,
                                'support':sorted(coeff.items()),'odd_pair':[i,j],
                                'F':v,'F_next':vn})
    return {'sources':31,'adapted_forms':count,'F_zero_but_shift_nonzero':zero_f,
        'nonzero_native_forms':nonzero_forms,'complete_class_divisor_checks':class_tests,
        'zero_examples':examples}


def main():
    data=json.loads(ASSET.read_text())
    words={name:w for name,w,mu,c in data['sources']}
    words.update({'long trial '+str(r['trial']):r['word'] for r in data['long']})
    specs=[('original 306',0,24,8,6),('modified 306',-208,59,6,8),
           ('third 306',-168,96,10,6),('long trial 1',-610,20,4,8),
           ('long trial 3',-46,22,8,6)]
    out={'stress':[]}
    for name,left,right,h,t in specs:
        out['stress'].append(test(name,words[name],left,right,h,t))
        (HERE/'parity_basis.json').write_text(json.dumps(out,indent=2)+'\n')
    out['controls']=controls(data)
    (HERE/'parity_basis.json').write_text(json.dumps(out,indent=2)+'\n')
    print('PASS controls',out['controls'],flush=True)


if __name__=='__main__':
    main()
