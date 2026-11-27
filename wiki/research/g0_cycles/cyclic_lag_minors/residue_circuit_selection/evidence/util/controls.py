"""Native-prime checks for affine packing and exact content cancellation."""
from checks import require
import circuit_paths
import json
import sys
from fractions import Fraction as F
from pathlib import Path
from packing import ASSET,context_residues,graph_cycles,form,primitive_certificate,difference
from native_circuits import from_bits,norm
from residue_circuits import shortcut

HERE=circuit_paths.OUTPUT


def native_rows(bits,indices,mu,c):
    rows={0:(F(1),F(0))};N=len(bits)
    for i in range(max([0]+indices)):
        a,b=rows[i];bit=bits[i%N];p=mu if bit else 1
        rows[i+1]=(p*a/2,(p*b+c*bit)/2)
    for i in range(-1,min([0]+indices)-1,-1):
        a,b=rows[i+1];bit=bits[i%N];p=mu if bit else 1
        rows[i]=(2*a/p,(2*b-c*bit)/p)
    return rows


def test(name,bits,mu,c):
    xs,forcing=from_bits(bits,mu,c);m=F(xs[0]);indices=list(range(len(bits)))
    rows=native_rows(bits,indices,mu,forcing)
    for i,(a,b) in rows.items():require(a * m + b == xs[i % len(bits)], 'controls.py: a * m + b == xs[i % len(bits)]')
    result={'name':name,'mu':mu,'forcing':forcing,'forms':0,'nonzero':0,'zeros':0,
            'strict_bounds':0,'false_nonzero_certificates':0,'content_gains':0,'maximum_gain':'1'}
    maxgain=F(1)
    for h,t in [(2,1),(4,2),(6,3)]:
        M=(1<<h)*mu**t
        residues={i:context_residues(bits,i,h,t,mu,forcing) for i in indices}
        for i,(u,v,window) in residues.items():require(u == xs[i] % (1 << h) and v == xs[i] % mu ** t, 'controls.py: u == xs[i] % (1 << h) and v == xs[i] % mu ** t')
        coeffs,vertices=graph_cycles(indices,residues,dict(enumerate(xs)))
        order=sorted(coeffs,key=lambda c:sum(k*xs[i] for i,k in c.items()))
        candidates=coeffs+[difference(b,a) for a,b in zip(order,order[1:])]
        for cd in candidates:
            pc=primitive_certificate(cd,rows,residues,m,m,M)
            if pc is None:continue
            result['forms']+=1
            a,b,N=map(int,[pc['a'],pc['b'],pc['divisor']]);value=a*int(m)+b
            require(value % N == 0, 'controls.py: value % N == 0')
            gain=F(pc['gain']);maxgain=max(maxgain,gain)
            result['content_gains']+=gain>1
            if value:
                require(norm(value, mu) >= 1, 'controls.py: norm(value, mu) >= 1')
                result['nonzero']+=1
            else:
                result['zeros']+=1
                if 'zero_witness' not in result:
                    result['zero_witness']={k:pc[k] for k in ['a','b','divisor','support','full_window']}
                    result['zero_witness']['source_root']=str(m)
                    result['zero_witness']['h_t']=[h,t]
            if F(pc['bound'])<1:
                require(value == 0 and (not pc['root_exclusion']), "controls.py: value == 0 and (not pc['root_exclusion'])")
                result['strict_bounds']+=1
            require(not (F(pc['bound']) < 1 and pc['root_exclusion']), "controls.py: not (F(pc['bound']) < 1 and pc['root_exclusion'])")
    result['maximum_gain']=str(maxgain)
    return result


def main():
    data=json.loads(ASSET.read_text());out=[]
    for name,w,mu,c in data['sources']:
        if len(w)<=10:out.append(test(name,shortcut(w),mu,c))
    for i,w in enumerate(data['controls']['short_interleaved_words']):
        out.append(test('interleaving '+str(i+1),list(map(int,w)),3,1))
    r=data['controls']['high_control']
    out.append(test('native offset 5077565',list(map(int,r['word'])),3,r['c']))
    require(out[-1]['forcing'] == 5077565, "controls.py: out[-1]['forcing'] == 5077565")
    require(len(out) == 31, 'controls.py: len(out) == 31')
    require(len(data['controls']['short_interleaved_words']) == 18, 'all eighteen interleavings')
    require(sum(r['forms'] for r in out) == 715 and sum(r['nonzero'] for r in out) == 710
            and sum(r['zeros'] for r in out) == 5, 'complete declared primitive-form count')
    zero = next(row for row in out if row['name'] == 'native 3x-1 at 17')['zero_witness']
    require((zero['a'],zero['b'],zero['divisor']) == ('1','-17','512')
            and zero['support'] == [(1,1),(3,-1),(6,-1),(7,1)]
            and zero['full_window'] == [0,9], 'native seventeen zero-form counterexample')
    (HERE/'controls.json').write_text(json.dumps(out,indent=2))
    print('PASS',len(out),'native controls;',sum(r['forms'] for r in out),'primitive forms;',
          sum(r['nonzero'] for r in out),'nonzero;',sum(r['zeros'] for r in out),'zeros retained;',
          sum(r['strict_bounds'] for r in out),'strict bounds correctly blocked by zero.')


if __name__=='__main__':main()
