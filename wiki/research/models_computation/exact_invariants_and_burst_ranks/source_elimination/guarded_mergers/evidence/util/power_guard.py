"""Exact negative-guard test of alternative originally affordable power heads.

No proof of C is inferred. These virtual rationals prescribe finite native
words, and eventual positive virtual values exclude only a centered merger
with the source's virtual -1 stream.
"""
from pathlib import Path
import json
OUT=Path(__file__).resolve().parent.parent / "output"

def need(p,s):
    if not p:raise RuntimeError(s)

def trace(k,limit=30000):
    # R=1-2^3942/3^2478. The initial paid anchor is 3^k R-1.
    if k<=2478:
        num=3**2478-2**3942-3**(2478-k);den=3**(2478-k)
    else:
        num=(3**2478-2**3942)*3**(k-2478)-1;den=1
    word=[];odds=0;seen={}
    while True:
        if num==-den:
            return {'k':k,'outcome':'minus_one','length':len(word),'odds':odds,
                    'evens':len(word)-odds,'needed_evens':1464+k,'word':''.join(word)}
        if num>-den:
            return {'k':k,'outcome':'above_minus_one','length':len(word),'odds':odds,
                    'evens':len(word)-odds,'num':str(num),'den':str(den),'word':''.join(word)}
        if den==1:
            if num in seen:
                return {'k':k,'outcome':'other_negative_cycle','length':len(word),'odds':odds,
                        'cycle_start':seen[num],'state':num,'word':''.join(word)}
            seen[num]=len(word)
        need(len(word)<limit,'finite virtual test resolves')
        if num%2:
            word.append('O');odds+=1
            num=(3*num+den)//2
            if den%3==0:
                need(num%3==0,'one ternary denominator factor clears')
                num//=3;den//=3
        else:
            word.append('E');num//=2

def anchor(k):
    x=3**k-1;word=[];seen=set()
    while x!=1:
        need(x not in seen and len(word)<=3942,'positive anchor resolves within lift')
        seen.add(x)
        if x%2:word.append('O');x=(3*x+1)//2
        else:word.append('E');x//=2
    tau=len(word);o=word.count('O')
    need(tau<=3942,'whole terminal word is in native lift')
    # Append the actual 1,2 cycle to the common clock 3942.
    for _ in range(3942-tau):
        if x%2:word.append('O');o+=1;x=(3*x+1)//2
        else:word.append('E');x//=2
    e=k+o-2479
    if e+1>=0: virtual_num=x-3**(e+1);virtual_den=1
    else:virtual_den=3**(-e-1);virtual_num=x*virtual_den-1
    need(virtual_num>0 or (virtual_num,virtual_den)==(-19682,1),
         'all paid positive anchor virtual endpoints separated')
    return {'k':k,'tau':tau,'odd_at_terminal':o-(3942-tau+1)//2,
            'base_endpoint':x,'relative_exponent':e,
            'virtual_sign':1 if virtual_num>0 else -1,
            'J':2*k+2*(o-(3942-tau+1)//2)-tau}

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    rows=[trace(k) for k in range(-10,1)]
    # h>=10 starts in (-2,-1), with an even numerator. Its first E
    # lies in (-1,0); that half-line is forward invariant.
    Rnum=3**2478-2**3942
    need(Rnum<0 and -Rnum<3**2488,'all h>=10 initial interval')
    need(all(r['outcome']=='above_minus_one' for r in rows),'all finitely checked lower heads exit above -1')
    need(all(r['odds']<2478-r['k'] for r in rows),'denominator stays nonintegral before that exit')
    positives=[anchor(k) for k in range(1,527)]
    need(sum(r['virtual_sign']<0 for r in positives)==14,'exact negative endpoint count')
    x=-19682;seen=set();path=[]
    while x not in seen:
        need(x not in [-2,-1],'negative head never meets source virtual stream')
        seen.add(x);path.append(x)
        x=(3*x+1)//2 if x%2 else x//2
    result={'rows':rows,'positive_anchor_rows':positives,'negative_integer_path':path,
            'tail_h_at_least':10,
            'scope':'all power indices k<=526 have virtual paths avoiding -2 and -1; no positive full-bank nonpayment is asserted'}
    (OUT/'virtual_power_bank.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps([{k:v for k,v in r.items() if k not in ['word','num','den']} for r in rows],indent=2))
    print(json.dumps({'positive_anchors':len(positives),'positive_virtual_endpoints':sum(r['virtual_sign']>0 for r in positives),
                      'negative_virtual_endpoints':sum(r['virtual_sign']<0 for r in positives),
                      'maximum_terminal_clock':max(r['tau'] for r in positives)}))

if __name__=='__main__':main()
