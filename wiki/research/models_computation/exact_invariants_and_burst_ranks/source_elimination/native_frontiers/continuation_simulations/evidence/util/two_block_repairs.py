"""Construct actual two-block responses and test precision restoration.

Complete panel: both E waits 0..128; every native positive O interruption
after each wait. No pruning of this panel. It does not bound all two-block
words, and finite precision restoration is not an all-depth simulation.
"""
import json,time
from pathlib import Path
from fractions import Fraction as Q
from simulation_core import need
from first_tests import layer
from lift_core import N,A0,B0,K0,state_mod,price,affine_sign
OUT=Path(__file__).resolve().parents[1]/"output"
OUT.mkdir(exist_ok=True)
WAIT=128
PREC=160
P3=[3**j for j in range(PREC+40)]


def key(s):return Q(s[0],P3[s[2]]),Q(s[1],P3[s[2]])


def literal(s,word):
    for e in word:
        a,b,k=s
        if e=='E':s=(2*a,2*b,k)
        else:
            need(state_mod(s,1)==2,'full native response prefix')
            s=(2*a,2*b-P3[k],k+1)
    return s


def response_mod(s,a,v,d=4):
    mm=P3[v+d]
    raw=(pow(2,a,mm)*state_mod(s,v+d)+1)%mm
    need(raw%P3[v]==0,'full block guard')
    return (pow(2,v,P3[d])*(raw//P3[v])-1)%P3[d]


def main():
    start=time.monotonic()
    data=json.loads((OUT/'block_responses.json').read_text())
    states=[tuple(map(int,r['state'])) for r in data['receivers']]
    failures=data['still_no_one_block_response']
    firsts=sorted(set(f['left'] for f in failures))
    rows={};visits=0
    for idx in firsts:
        s=states[idx]
        best=(key(s),s,'')
        residue_best={d:{state_mod(s,d):(key(s),s,'')} for d in range(1,5)}
        r0=state_mod(s,PREC)
        aa,bb,kk=s
        rr=r0
        first_interruptions=0
        first_nonminimal=0
        for a in range(WAIT+1):
            za,zb,zk,zr,zprec=aa,bb,kk,rr,PREC
            v=0
            while zr%3==2:
                need(zprec>5,'first native run needs more precision')
                za,zb,zk=2*za,2*zb-P3[zk],zk+1
                zr=((2*zr-1)//3)%P3[zprec-1];zprec-=1;v+=1
                first_interruptions+=1
                first_state=(za,zb,zk)
                first_key=key(first_state)
                first_word='E'*a+'O'*v
                if first_key<best[0]:best=(first_key,first_state,first_word)
                for d in range(1,5):
                    r=zr%P3[d]
                    old=residue_best[d].get(r)
                    if old is None or first_key<old[0]:
                        residue_best[d][r]=(first_key,first_state,first_word)
                if zr%3==0:continue
                ea,eb,ek,er=za,zb,zk,zr
                for b in range(WAIT+1):
                    qa,qb,qk,qr,qp=ea,eb,ek,er,zprec
                    w=0
                    while qr%3==2:
                        need(qp>5,'second native run needs more precision')
                        qa,qb,qk=2*qa,2*qb-P3[qk],qk+1
                        qr=((2*qr-1)//3)%P3[qp-1];qp-=1;w+=1
                        visits+=1
                        q=(qa,qb,qk)
                        # Uniform dominance certificate for every finite-panel
                        # comparison: coefficients/constants have <1024 bits.
                        need(max(qa.bit_length(),abs(qb).bit_length(),P3[qk].bit_length())<1024 and N>10000,
                             'whole-panel exact lexicographic bound')
                        zkey=key(q)
                        word='E'*a+'O'*v+'E'*b+'O'*w
                        if zkey<best[0]:best=(zkey,q,word)
                        for d in range(1,5):
                            r=qr%P3[d]
                            old=residue_best[d].get(r)
                            if old is None or zkey<old[0]:residue_best[d][r]=(zkey,q,word)
                    ea,eb=2*ea,2*eb
                    er=(2*er)%P3[zprec]
            aa,bb=2*aa,2*bb
            rr=(2*rr)%P3[PREC]
        checks=[]
        for f in failures:
            if f['left']!=idx:continue
            t=states[f['right']]
            rightword='E'*f['right_wait']+'O'*f['v']
            target=literal(t,rightword);tk=key(target)
            checks.append({**f,'target':list(map(str,target)),
                           'target_word':rightword,'response_beats':best[0]<=tk,
                           'depth_refresh':[]})
            for d in range(1,5):
                rr1=state_mod(target,d)
                hit=residue_best[d].get(rr1)
                if hit is not None and hit[0]<=tk:
                    need(literal(s,hit[2])==hit[1],'selected response whole native replay')
                    need(state_mod(hit[1],d)==rr1,'selected response restored congruence')
                    checks[-1]['depth_refresh'].append({'digits':d,'state':list(map(str,hit[1])),
                                                        'word':hit[2],'length':len(hit[2]),
                                                        'original_price':price(hit[1])})
        need(literal(s,best[2])==best[1],'best response whole native replay')
        rows[idx]={'first_interruptions':first_interruptions,
                   'best':{'state':list(map(str,best[1])),'word':best[2],
                           'original_price':price(best[1]),'leading_ratio':str(best[0][0]/Q(512,729))},
                   'comparisons':checks}
        print(json.dumps({'left':idx,'best_word':best[2],'price':price(best[1]),
                          'closed_local_pairs':sum(q['response_beats'] for q in checks),
                          'pairs':len(checks),'seconds':round(time.monotonic()-start,3)}),flush=True)
    flat=[c for r in rows.values() for c in r['comparisons']]
    out={'scope':'Complete a,b<=128 two-block panel, all native positive odd interruptions, actual fixed source; precision-restored witnesses are bounded-odd-depth certificates only.',
         'visits':visits,'left_states':len(rows),'local_pairs':len(flat),
         'price_comparison_repairs':sum(c['response_beats'] for c in flat),
         'precision_refresh_counts':{d:sum(any(h['digits']==d for h in c['depth_refresh']) for c in flat) for d in range(1,5)},
         'rows':rows,'seconds':time.monotonic()-start}
    (OUT/'two_block_repairs.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({k:v for k,v in out.items() if k!='rows'}),flush=True)


if __name__=='__main__':main()
