"""Native cylinders preserve the stipulated positive control cycles."""
from pathlib import Path
import json
from runtime import OUT
def need(v,m):
    if not v:raise ArithmeticError(m)
rows=[]
for multiplier,sign,start in [(3,-1,5),(3,-1,17),(5,1,13),(5,1,17)]:
    x=start;a,c,d=1,0,1;word='';trace=[x]
    for t in range(50):
        b=x&1;word+=str(b)
        if b:a,c=multiplier*a,multiplier*c+sign*d
        d*=2;x=(multiplier*x+sign)//2 if b else x//2;trace.append(x)
        need(x>0,'positive cycle')
        if x==start:break
    need(x==start and a*start+c==d*start,'native cycle affine identity')
    need(c==start*(d-a),'fixed point remains positive')
    # Repetition keeps the same positive lift in every finite cylinder.
    xx=start
    for _ in range(25):
        for ch in word:
            need((xx&1)==int(ch),'control stays native')
            xx=(multiplier*xx+sign)//2 if xx&1 else xx//2
    need(xx==start,'25 literal repeats')
    rows.append(dict(multiplier=multiplier,sign=sign,start=start,word=word,a=a,c=c,d=d,trace=trace))
(OUT/'ge_bin_controls.json').write_text(json.dumps(rows,indent=2)+'\n')
print(json.dumps(rows,indent=2))
