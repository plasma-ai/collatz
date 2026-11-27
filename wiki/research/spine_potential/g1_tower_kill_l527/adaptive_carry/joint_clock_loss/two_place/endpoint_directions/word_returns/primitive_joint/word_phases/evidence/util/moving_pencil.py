"""Primitive points/forms after full-prefix elimination, with all prices.

Every source is the retained positive integer. Arithmetic identities and
height formulas are exact; displayed base-2 logarithms are diagnostics.
Finite samples do not verify coherent-field nondegeneracy or little-o limits.
"""
from checks import require, OUT, BASE, ROOT
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import json
import math
import sys

HERE = Path(__file__).resolve().parent
BASE = ROOT / 'wiki/research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint'
sys.path.insert(0, str(BASE / 'center_chains/evidence/util'))
from chain_checks import out, history, relation
from phase_tests import val2, toll


def primitive(xs):
    g = math.gcd(*xs)
    return [x//g for x in xs],g


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def det3(a,b,c):
    return (a[0]*(b[1]*c[2]-b[2]*c[1])
           -a[1]*(b[0]*c[2]-b[2]*c[0])
           +a[2]*(b[0]*c[1]-b[1]*c[0]))


def lgfrac(value):
    z = F(value)
    return math.log2(z.numerator)-math.log2(z.denominator)


def natural_price(es,ms,ns,ss,j):
    terms = [3**ss[j]*ms[0]]
    terms += [(es[t]['C'] << ns[t])*3**(ss[j]-ss[t+1]) for t in range(j)]
    terms += [-(ms[j] << ns[j])]
    require(sum(terms)==0 and all(t>0 for t in terms[:-1]), 'sum(terms) == 0 and all((t > 0 for t in terms[:-1]))')
    g = math.gcd(*terms)
    price = F((ms[0]+1)*math.prod(out(e['C']) for e in es[:j]),out(g)**(j+1))
    return dict(terms=terms,Wstar=str(price))


def raw_replay(w):
    x = int(w['original_integer'])
    es = []
    for old in w['edges']:
        d = val2(x+1)
        m = (x+1) >> d
        require(d==old['d'] and m==old['m']*3**old['w'], "d == old['d'] and m == old['m'] * 3 ** old['w']")
        for _ in range(d):
            require(x & 1, 'x & 1')
            x = (3*x+1)//2
        bits = []
        for _ in range(old['G']):
            bits.append(x & 1)
            x = (3*x+1)//2 if x & 1 else x//2
        require(bits[0] == bits[-1] == 0, 'bits[0] == bits[-1] == 0')
        a,o = toll(bits)
        dn = val2(x+1)
        mn = (x+1) >> dn
        k,dd = len(bits)+dn,d+o
        require((mn << k)==3**dd*m+a, 'mn << k == 3 ** dd * m + a')
        require(k==old['K'] and o==old['o'], "k == old['K'] and o == old['o']")
        es.append(dict(m=m,m2=mn,K=k,D=dd,C=a,d=d,dn=dn,
                       word=''.join(map(str,bits))))
    return es


def block(es,start,end):
    n=s=a=0
    for e in es[start:end]:
        a = 3**e['D']*a+(e['C'] << n)
        n += e['K']; s += e['D']
    require((es[end-1]['m2'] << n)==3**s*es[start]['m']+a, "es[end - 1]['m2'] << n == 3 ** s * es[start]['m'] + a")
    return n,s,a


def main():
    words = json.loads((BASE/'packet_trees/evidence/assets/words.json').read_text())
    outrows = []
    local_count = pencil_count = 0
    for w in words:
        es = raw_replay(w)
        ms,ns,ss = history(es)
        # The local one-height bound is stated on normalized six-unit banks.
        for e in w['edges']:
            m,mn,c = e['m'],e['m2'],e['C']
            require(all(math.gcd(t,6)==1 for t in (m,mn,c)), 'all((math.gcd(t, 6) == 1 for t in (m, mn, c)))')
            p,g = primitive([m,mn])
            require(c%g==0, 'c % g == 0')
            h = max(p)
            cf = max(3**e['D'],1 << e['K'])
            residual_out = out(c//g)
            phi_exp = F(h**3*cf, p[0]*p[1]*residual_out)
            require(phi_exp <= 2*h*cf**2, 'phi_exp <= 2 * h * cf ** 2')
            local_count += 1
        for i in range(1,len(es)-1):
            t = (ms[i] << ns[i])-3**ss[i]*ms[0]
            x = [3**ss[i]*ms[0],t,1 << ns[i]]
            require(t>0 and math.gcd(*x)==1, 't > 0 and math.gcd(*x) == 1')
            hx = max(x)
            require((ms[i] << ns[i]) <= 2*hx, 'ms[i] << ns[i] <= 2 * hx')
            require(hx <= (ms[i] << ns[i]), 'hx <= ms[i] << ns[i]')
            f = []
            factors = []
            blocks = []
            for end in (i+1,i+2):
                n,s,a = block(es,i,end)
                ff,gf = primitive([3**s,3**s,a])
                require(gf & 1 and out(gf)==1, 'gf & 1 and out(gf) == 1')
                require(dot(ff,x)*gf==(ms[end] << (ns[i]+n)), 'dot(ff, x) * gf == ms[end] << ns[i] + n')
                require(out(dot(ff,x)) == out(ms[end]), 'out(dot(ff, x)) == out(ms[end])')
                f.append(ff); factors.append(gf)
                blocks.append(dict(end=end,N=n,S=s,A=a,primitive_form=ff,
                                   form_content=gf,height=max(ff)))
            require(det3(f[0],f[1],[0,0,1])==0, 'det3(f[0], f[1], [0, 0, 1]) == 0')
            require(f[0][0]*f[1][2] != f[1][0]*f[0][2], 'f[0][0] * f[1][2] != f[1][0] * f[0][2]')
            # Repair the general-position failure by deleting X2=0.
            repaired_forms = [[1,0,0],[0,1,0],f[0],f[1]]
            repaired_determinants = [det3(*fs) for fs in combinations(repaired_forms,3)]
            require(all(repaired_determinants), 'all(repaired_determinants)')
            require((x[0]+x[1]) == x[2]*ms[i], 'x[0] + x[1] == x[2] * ms[i]')
            projected,gp = primitive([x[0]+x[1],x[2]])
            require(projected==[ms[i],1] and gp==(1 << ns[i]), 'projected == [ms[i], 1] and gp == 1 << ns[i]')
            # Exact S-proximity product for coordinate forms + one moving form.
            hf = max(f[0])
            proximity_exp = F(hx**4*hf, out(ms[0])*out(t)*out(ms[i+1]))
            repaired_proximity_exp = F(hx**4*hf*max(f[1]),
                out(ms[0])*out(t)*out(ms[i+1])*out(ms[i+2]))
            # Explicit coefficient-field dependence of three bank coordinates.
            e0,e1 = es[i],es[i+1]
            dep = [-e1['C']*3**e0['D'],
                   (e1['C'] << e0['K'])+e0['C']*3**e1['D'],
                   -(e0['C'] << e1['K'])]
            dep,dep_content = primitive(dep)
            require(dot(dep,ms[i:i+3])==0, 'dot(dep, ms[i:i + 3]) == 0')
            # Whole-prefix and joining-bank prices, no restart at i.
            natural = natural_price(es,ms,ns,ss,i+2)
            grouped = relation([ms[0],ms[i],ms[i+2]],[0,ns[i],ns[i+2]],
                               [0,ss[i],ss[i+2]],[F(0)]*3)
            require(not grouped['zeros'], "not grouped['zeros']")
            row = dict(word=w['name'],cut=i,N_prefix=ns[i],S_prefix=ss[i],
                       source=ms[0],banks=ms[i:i+3],prefix_toll=t,
                       primitive_point=x,point_content=1,point_height=hx,
                       forms=blocks,pencil_determinant=0,projection_gcd=gp,
                       projected_point=projected,bank_dependence=dep,
                       bank_dependence_content=dep_content,
                       exact_proximity_product=str(proximity_exp),
                       repaired_general_position_determinants=repaired_determinants,
                       repaired_proximity_product=str(repaired_proximity_exp),
                       total_toll_product=math.prod(e['C'] for e in es[:i+2]),
                       natural_price=natural['Wstar'],natural_full_gcd=math.gcd(*natural['terms']),
                       grouped_price=grouped['Wstar'],grouped_full_gcd=math.gcd(*grouped['terms']),
                       log2=dict(point=math.log2(hx),forms=[math.log2(z['height']) for z in blocks],
                                 source=math.log2(ms[0]),prefix_toll_out=math.log2(out(t)),
                                 natural_price=lgfrac(natural['Wstar']),
                                 grouped_price=lgfrac(grouped['Wstar'])))
            pencil_count += 1
            # Exact computations run at every cut; keep representative finite witnesses.
            if i in {1,2,len(es)//2,len(es)-2}:
                outrows.append(row)
    result = dict(local_bound_checks=local_count,pencil_checks=pencil_count,rows=outrows,
                  scope='finite controls; all coefficient/source/word costs retained')
    (OUT / 'moving_pencil.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(dict(local_bound_checks=local_count,pencil_checks=pencil_count,
          rows=[dict(word=z['word'],cut=z['cut'],N=z['N_prefix'],log2=z['log2'])
                for z in outrows if z['word'] in ('regular_ramp','shallow_burst')]),indent=2))


if __name__=='__main__':
    main()
