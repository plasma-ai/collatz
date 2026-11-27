from pathlib import Path
import json
from math import gcd
from terminal_panel import T,trace,rho,kappa,v,require,affine
HERE = Path(__file__).resolve().parents[1] / "output"

def build_sources(limit):
    labels={1:2,2:2}
    for q in range(4,limit+1,2):
        if q%3==0:continue
        n=q-1;path=[]
        while n not in labels:
            require(len(path)<20000,'censored source')
            path.append(n);n=T(n)
        for n in path:labels[n]=q
    return labels

def dlog3(value,bits):
    require(bits>=3 and value%8 in (1,3),'outside powers of 3')
    k=0 if value%8==1 else 1
    for b in range(3,bits):
        mod=2**(b+1)
        if pow(3,k,mod)!=value%mod:k+=2**(b-2)
        require(pow(3,k,mod)==value%mod,'log lift')
    return k,2**(bits-2)

def family(k):
    require(k>=5 and k%6==5 and (k+1)%9!=0,'family exponent')
    R=(2**(k+3)-4)//9;q=R//2;n=R-1;m=q-1
    require(R*9==2**(k+3)-4 and R%3 and v(R,2)==2,'canonical family')
    source=trace(n);lower=trace(m)
    require(source[3]==2**k-1,'source Mersenne entry')
    require(lower[4]==2**(k-2),'companion power entry')
    require(len(lower)-1==k+2,'first companion time')
    require(source[k+3]==3**k-1,'terminal after clock alignment')
    # Original source first-even clock zero is its head clock 2.
    # Lower first-even clock zero is its head clock 1.
    upper=source[2:k+4]
    require(all(rho(y)>=R for y in upper),'forward deadline exclusion')
    require(all(kappa(y+1)>=R for y in upper if kappa(y+1)%2==0),'direct deadline exclusion')
    require(min(upper)>max(lower),'all companion clocks excluded to deadline')
    require(2**(k-2)<q<R<2**k,'decreasing quarter switch')
    return {'k':k,'R':R,'q':q,'terminal_clock':k+1,'terminal':3**k-1,'new_incoming_rank':2**k,'new_companion':2**(k-2)}

def main():
    panel=json.loads((HERE/'terminal_panel.json').read_text())
    candidates=[r for r in panel['rows'] if r['checked_clause_residual_at_deadline']]
    limit=max(r['R'] for r in candidates)
    labels=build_sources(limit)
    failures=[]
    for r in sorted(candidates,key=lambda x:x['R']):
        xs=trace(3**r['i']*r['w']-1)
        pc=next(t for t,n in enumerate(xs) if labels.get(n,limit+1)<r['R'])
        row={k:r[k] for k in ('R','q','deadline','terminal','terminal_rho')}
        row['complete_smaller_source_first_meeting']=pc
        row['unpaid_by_all_smaller_sources_at_deadline']=pc>r['deadline']
        donor_attempts=[]
        for t in range(r['deadline'],min(pc,len(xs)-1)+1):
            y=xs[t];K=kappa(y+1)
            if K%2:continue
            i=v(K,2);w=K//2**i
            donor_attempts.append({'clock':t,'K':K,'unit':w,'smallest_same_unit_rank':2*w,'strictly_smaller_waiting_possible':2*w<r['q'],'strictly_smaller_original_possible':2*w<r['R']})
        row['first_donor_attempts']=donor_attempts[:8]
        failures.append(row)
    fam=[family(k) for k in (5,11,23,29,41,47,59,65,77,83,95,101)]
    # Exact restriction of held quarter guards to U=3^k, using modular lifts.
    guards=[]
    for value,bits in [(81099,17),(134986246795,39),(684742060683,40)]:
        k0,period=dlog3(value,bits)
        ks=[k0+j*period for j in range(9) if (k0+j*period)>=14 and (k0+j*period)%6==5 and (k0+j*period+1)%9!=0]
        require(ks,'nonempty compatible exponent class')
        require(len(ks)==2 and (9*period)%18==0,'complete compatible exponent classes')
        guards.append({'residue':value,'bits':bits,'exponent_residue':k0,'exponent_period':period,'family_exponent':min(ks),'family_exponent_classes':ks,'joint_period':9*period,'minus_residue_mod8':(-value)%8,'minus_attained_by_power3':(-value)%8 in (1,3)})
    result={'max_donor_rank':limit,'complete_donor_state_count':len(labels),'complete_checks':failures,'symbolic_family_calibrations':fam,'power_guard_lifts':guards}
    (HERE/'terminal_repairs.json').write_text(json.dumps(result,indent=2)+'\n')
    print('source states',len(labels),'limit',limit)
    print('complete source checks',json.dumps([{k:r[k] for k in ('R','deadline','complete_smaller_source_first_meeting','unpaid_by_all_smaller_sources_at_deadline')} for r in failures]))
    print('first residuals',json.dumps([r for r in failures if r['unpaid_by_all_smaller_sources_at_deadline']][:7]))
    print('power guard lifts',json.dumps(guards))
if __name__=='__main__':main()
