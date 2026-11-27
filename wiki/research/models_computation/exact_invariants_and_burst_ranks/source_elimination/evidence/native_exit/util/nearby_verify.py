"""Integer-only reconstruction of the all-constant-shift obstruction certificate."""
from pathlib import Path
import json
from runtime import OUT
def require(p,msg):
    if not p:raise ArithmeticError(msg)
P=452462283127;D=3**23
require(P==5*D-17*2**30 and P%3!=0,'original shadow numerator and exact denominator')
# Bound(e) = 2^e + (8/3)(8/9)^e. Compare twelve rational values by integers.
bounds=[(2**e*(3*9**e)+8**(e+1),3*9**e) for e in range(12)]
bn,bd=bounds[-1]
require(all(n*bd<=bn*d for n,d in bounds),'global e=11 upper bound')
cut=(bn*D-P*bd)//(2*D*bd)
require(cut==1021,'finite cutoff derived without cached data')
hist={};kept=[];rows=[]
for delta in range(cut+1):
    num=P+2*delta*D;k=23;o=e=0;word=''
    while k>0 and e<=11 and num>3**k:
        p=num&1;word+=str(p)
        if p:
            # Odd numerator and denominator: this divides exactly by 2;
            # until k=0 no factor 3 can cancel beyond the one removed.
            num=(num-3**(k-1))//2;k-=1;o+=1
        else:num//=2;e+=1
        require(k==0 or num%3!=0,'exact denominator throughout prefix')
    if num<=3**k:reason='cannot return above1'
    elif e>11:reason='integer-tail cocycle would be positive'
    else:
        require(k==0 and o==23,'integer entrance after exactly 23 odds')
        exponent=22-2*e
        if (num-1)*2**exponent>4*3**exponent:
            reason='integer5-basin potential bound fails'
        else:
            # In this panel only the base itself reaches the admissible tail.
            require(delta==0 and num==5 and e==11,'only residual is the known 5 cycle')
            reason='admissible';kept.append(delta)
    hist[reason]=hist.get(reason,0)+1
    rows.append(dict(delta=delta,odd=o,even=e,entrance=[num,3**k],word=word,reason=reason))
require(kept==[0] and max(map(lambda r:len(r['word']),rows))==34,'bounded exact exhaustion')
# Compare independently reconstructed decisions, not cached success booleans.
cached=json.loads((OUT/'nearby_barrier.json').read_text())
require(rows==cached['rows'] and hist==cached['hist'],'rational and integer reconstructions agree')
base=rows[0]
require(3*base['odd']-2*len(base['word'])==1,'base cocycle')
print(json.dumps(dict(cutoff=cut,hist=hist,base=base,verified=len(rows)),indent=2))
