"""Local affine cycle packing, with no rational-label selection oracle.

The graph and every coefficient are computed from the actual local binary
word; only the independently derived 16-bin height uses the whole word.
Two endpoint tiles of side M guarantee a strict difference bound. Three
noncollinear affine points in one tile guarantee two independent small forms.
This is a sufficient criterion, not an all-source packing theorem.
"""
from checks import require
import circuit_paths
import json
import math
import sys
import time
from fractions import Fraction as F
from pathlib import Path

sys.set_int_max_str_digits(0)
HERE=circuit_paths.OUTPUT
from residue_circuits import ASSET, data_source
from local_charges import affine_rows


def context_residues(bits, phase, h, t, mu=3, forcing=1):
    N=len(bits);P=S=0
    P=1
    for j in range(h):
        bit=bits[(phase+j)%N]
        if bit:P,S=mu*P,mu*S+forcing*(1<<j)
    u=(-S*pow(P,-1,1<<h))%(1<<h)
    back=odds=0
    while odds<t:
        back+=1;odds+=bits[(phase-back)%N]
    S=0
    for j in range(back):
        if bits[(phase-back+j)%N]:S=mu*S+forcing*(1<<j)
    v=(S*pow(1<<back,-1,mu**t))%(mu**t)
    return u,v,[phase-back,phase+h]


def graph_cycles(indices,residues,weights):
    vertex={};edges=[]
    def vid(key):
        if key not in vertex:vertex[key]=len(vertex)
        return vertex[key]
    for i in indices:
        u,v,_=residues[i];edges.append((vid((0,u)),vid((1,v)),i))
    n=len(vertex);par=list(range(n));size=[1]*n
    tree=[[] for _ in range(n)];extra=[]
    def root(v):
        while par[v]!=v:par[v]=par[par[v]];v=par[v]
        return v
    for u,v,i in sorted(edges,key=lambda e:(weights[e[2]],e[2])):
        a,b=root(u),root(v)
        if a==b:extra.append((u,v,i));continue
        if size[a]<size[b]:a,b=b,a
        par[b]=a;size[a]+=size[b]
        tree[u].append((v,i,1));tree[v].append((u,i,-1))
    parent=[-1]*n;depth=[0]*n;pe=[None]*n
    for r in range(n):
        if parent[r]>=0:continue
        parent[r]=r;stack=[r]
        while stack:
            u=stack.pop()
            for v,i,sgn in tree[u]:
                if parent[v]>=0:continue
                parent[v]=u;depth[v]=depth[u]+1;pe[v]=(i,-sgn);stack.append(v)
    out=[]
    for u,v,i in extra:
        c={i:1}
        while u!=v:
            if depth[u]>=depth[v]:
                j,sgn=pe[u];c[j]=c.get(j,0)-sgn;u=parent[u]
            else:
                j,sgn=pe[v];c[j]=c.get(j,0)+sgn;v=parent[v]
        out.append({j:k for j,k in c.items() if k})
    return out,n


def difference(c,d):
    e=dict(c)
    for j,k in d.items():
        e[j]=e.get(j,0)-k
        if not e[j]:del e[j]
    return e


def form(c,rows):
    return tuple(sum(k*rows[j][e] for j,k in c.items()) for e in (0,1))


def determinant(a,b,c):
    return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])


def nonzero_on_integers(p,lo,hi):
    a,b=p
    if not a:return bool(b)
    r=-b/a
    return r.denominator!=1 or not lo<=r<=hi


def certificate(coeff,rows,residues,lo,hi,M):
    a,b=form(coeff,rows);den=math.lcm(a.denominator,b.denominator)
    ai,bi=int(a*den),int(b*den)
    vals=[a*lo+b,a*hi+b]
    bound=max(map(abs,vals))/M
    left={};right={}
    for j,c in coeff.items():
        u,v,_=residues[j]
        left[u]=left.get(u,0)+c;right[v]=right.get(v,0)+c
    require(not any(left.values()) and (not any(right.values())), 'packing.py: not any(left.values()) and (not any(right.values()))')
    windows=[residues[j][2] for j in coeff]
    return {'support':sorted(coeff.items()),'l1':sum(map(abs,coeff.values())),
            'a':str(ai),'b':str(bi),'den':str(den),'bound':str(bound),
            'bound_float':float(bound),'root_exclusion':nonzero_on_integers((a,b),lo,hi),
            'full_window':[min([0]+[v[0] for v in windows]),max([0]+[v[1] for v in windows])]}


def primitive_certificate(coeff,rows,residues,lo,hi,M):
    rec=certificate(coeff,rows,residues,lo,hi,M)
    a,b,d=map(int,[rec['a'],rec['b'],rec['den']]);g=math.gcd(a,b)
    if not g:return None
    loss=math.gcd(g,d*M);modulus=d*M//loss
    aa,bb=a//g,b//g
    bound=max(abs(aa*lo+bb),abs(aa*hi+bb))/modulus
    require(bound == F(rec['bound']) * loss / g, "packing.py: bound == F(rec['bound']) * loss / g")
    rec.update({'original_a':rec['a'],'original_b':rec['b'],'original_den':rec['den'],
                'a':str(aa),'b':str(bb),'den':'1','divisor':str(modulus),
                'content':str(g),'gain':str(F(g,loss)),
                'bound':str(bound),'bound_float':float(bound),
                'primitive_coefficient_bits':max(abs(aa).bit_length(),abs(bb).bit_length())})
    return rec


def test(name,w,left,right,h,t):
    started=time.monotonic()
    wr,bits,D,ns,_,lo,hi,cut=data_source(w)
    # D and ns are used only after certificate selection to verify the replay.
    indices=list(range(left,right+1));M=(1<<h)*3**t
    rows=affine_rows(bits,indices)
    residues={i:context_residues(bits,i,h,t) for i in indices}
    mid=(lo+hi)/2
    weights={i:rows[i][0]*mid+rows[i][1] for i in indices}
    cycles,vertices=graph_cycles(indices,residues,weights)
    coeffs=[{}]+cycles
    forms=[form(c,rows) for c in coeffs]
    cells={};pair=None;triple=None;distinct=set(forms);nonzero_forms=0
    primitive=None;primitive_single=None;checked=set()
    for c in cycles:
        rec=primitive_certificate(c,rows,residues,lo,hi,M)
        if rec and rec['root_exclusion'] and (primitive_single is None or F(rec['bound'])<F(primitive_single['bound'])):
            primitive_single=rec
    primitive=primitive_single
    for shift0,shift1 in [(0,0),(F(1,2),0),(0,F(1,2)),(F(1,2),F(1,2))]:
      for i,(a,b) in enumerate(forms):
        if (a,b)!=(0,0) and (shift0,shift1)==(0,0):nonzero_forms+=1
        # Fraction // 1 is floor also for negative coordinates.
        key=(str(shift0),str(shift1),int(((a*lo+b)/M+shift0)//1),int(((a*hi+b)/M+shift1)//1))
        members=cells.setdefault(key,[])
        # This is a complete pair check inside occupied tiles; no root oracle.
        for j in members:
            q=(a-forms[j][0],b-forms[j][1])
            if nonzero_on_integers(q,lo,hi):
                cd=difference(coeffs[i],coeffs[j])
                cc=certificate(cd,rows,residues,lo,hi,M)
                require(F(cc['bound']) < 1, "packing.py: F(cc['bound']) < 1")
                if pair is None or F(cc['bound'])<F(pair['bound']):pair=cc
                if (i,j) not in checked:
                    checked.add((i,j));pc=primitive_certificate(cd,rows,residues,lo,hi,M)
                    if primitive is None or F(pc['bound'])<F(primitive['bound']):primitive=pc
        if triple is None and len(members)>=2:
            j=members[0]
            for k in members[1:]:
                if determinant(forms[j],forms[k],(a,b)):
                    cs=[certificate(difference(coeffs[z],coeffs[j]),rows,residues,lo,hi,M) for z in [k,i]]
                    require(all((F(c['bound']) < 1 for c in cs)), "packing.py: all((F(c['bound']) < 1 for c in cs))")
                    triple={'indices':[j,k,i],'determinant':str(determinant(forms[j],forms[k],(a,b))),'certificates':cs}
                    break
        members.append(i)
    # Actual shadow replay is a verification, never used to pick the forms.
    for cc in ([] if pair is None else [pair])+([] if triple is None else triple['certificates']):
        val=sum(c*F(ns[j%len(bits)],D) for j,c in cc['support'])
        a,b,d=map(int,[cc['a'],cc['b'],cc['den']])
        require(val == (a * F(ns[0], D) + b) / d, 'packing.py: val == (a * F(ns[0], D) + b) / d')
        require(abs(val) / M <= F(cc['bound']) < 1, "packing.py: abs(val) / M <= F(cc['bound']) < 1")
    endpoint_values=[[a*x+b for a,b in forms] for x in [lo,hi]]
    rectangle_tests=[]
    for s0,s1 in [(0,0),(F(1,2),0),(0,F(1,2)),(F(1,2),F(1,2))]:
        bins=[]
        for vals,s in zip(endpoint_values,[s0,s1]):
            bins.append(int((max(vals)/M+s)//1)-int((min(vals)/M+s)//1)+1)
        bound=bins[0]*bins[1]
        rectangle_tests.append({'shifts':[str(s0),str(s1)],'boxes':str(bound),
                                'boxes_bits':bound.bit_length(),
                                'forces_a_distinct_affine_pair':len(distinct)>bound})
    result={'name':name,'h':h,'t':t,'M':M,'declared_phases':[left,right],
            'vertices':vertices,'cycle_rank':len(cycles),'distinct_affine_forms':len(distinct),
            'nonzero_affine_forms':nonzero_forms,'occupied_cells':len(cells),
            'largest_cell':max(map(len,cells.values())),'pair':pair,'triple':triple,
            'primitive_single':primitive_single,'primitive':primitive,
            'rectangle_count_tests':rectangle_tests,
            'root_interval':[str(lo),str(hi)],'seconds':time.monotonic()-started}
    print(json.dumps({k:v for k,v in result.items() if k not in ['pair','triple','primitive','primitive_single','root_interval','rectangle_count_tests']}),flush=True)
    print('pair',None if pair is None else [pair['l1'],pair['bound_float']],'triple',None if triple is None else [[c['l1'],c['bound_float']] for c in triple['certificates']],flush=True)
    print('primitive single',None if primitive_single is None else [primitive_single['l1'],primitive_single['bound_float'],primitive_single['gain']],
          'best',None if primitive is None else [primitive['l1'],primitive['bound_float'],primitive['gain']],flush=True)
    return result


def main():
    data=json.loads(ASSET.read_text())
    words={name:w for name,w,mu,c in data['sources']}
    words.update({'long trial '+str(r['trial']):r['word'] for r in data['long']})
    # Declared local windows for the five retained source words.
    specs=[('original 306',0,24,8,6),('modified 306',-208,59,6,8),
           ('third 306',-168,96,10,6),('long trial 1',-610,20,4,8),
           ('long trial 3',-46,22,8,6)]
    out=[]
    for name,left,right,h,t in specs:
        out.append(test(name,words[name],left,right,h,t))
        (HERE/'packing.json').write_text(json.dumps(out,indent=2))
    require(len(out) == 5, 'packing.py: len(out) == 5')
    require(all((r['pair'] and F(r['pair']['bound']) < 1 and r['pair']['root_exclusion'] for r in out)), "packing.py: all((r['pair'] and F(r['pair']['bound']) < 1 and r['pair']['root_exclusion'] for r in out))")
    require(all((F(r['primitive']['bound']) <= F(r['pair']['bound']) for r in out)), "packing.py: all((F(r['primitive']['bound']) <= F(r['pair']['bound']) for r in out))")
    require(next((r for r in out if r['name'] == 'third 306'))['triple'] is not None, "packing.py: next((r for r in out if r['name'] == 'third 306'))['triple'] is not None")
    require(next((r for r in out if r['name'] == 'long trial 1'))['primitive']['gain'] == '13', "packing.py: next((r for r in out if r['name'] == 'long trial 1'))['primitive']['gain'] == '13'")
    # Exact witness pins protect the displayed finite certificates and coverage.
    expected = [
        (4, 780399, 25, [(4, 1), (11, -1), (19, -1), (20, 1)]),
        (25, 179924, 38806317, [(-208, 1), (-153, -1), (-151, 1),
         (1, -1), (10, -2), (14, 1), (16, 1), (19, 2), (23, 1), (42, -2), (59, -1)]),
        (7, 12502, 4, [(-168, -1), (-91, 1), (-79, -1), (26, 1), (61, 1), (96, -1)]),
        (244, 100874, 561728013370920,
         [(-610, -1), (-499, 1), (-117, -1), (1, 1), (18, -1), (20, 1)]),
        (7, 187313, 24168, [(-46, 1), (-45, 1), (-40, -1), (-38, -1),
         (-37, -1), (-33, -1), (6, -1), (10, 1), (14, 1), (16, -1), (17, 1), (22, 1)]),
    ]
    for row, (count, upper, boxes, support) in zip(out, expected, strict=True):
        require(row['distinct_affine_forms'] == count, 'distinct affine candidate count')
        require(F(row['pair']['bound']) < F(upper, 10**6), 'displayed rational upper bound')
        require(row['pair']['support'] == support, 'selected support pin')
        require(min(int(v['boxes']) for v in row['rectangle_count_tests']) == boxes,
                'complete rectangle range count')
    require(F(out[1]['primitive_single']['bound']) > F(1555528, 10**6),
            'modified source single-cycle content limit')
    require(F(out[4]['primitive_single']['bound']) > F(4440673, 10**6),
            'long third source single-cycle content limit')
    require(F(out[3]['primitive']['bound']) < F(7760, 10**6), 'factor thirteen bound')
    require(sorted(F(c['bound']) for c in out[2]['triple']['certificates'])[1]
            < F(167541, 10**6), 'second independent third-source bound')


if __name__=='__main__':main()
