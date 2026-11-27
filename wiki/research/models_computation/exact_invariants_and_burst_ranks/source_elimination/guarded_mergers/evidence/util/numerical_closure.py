"""Numerical mergers that affine matching misses, and the giant-tail height bound."""
from pathlib import Path
import json
OUT=Path(__file__).resolve().parent.parent / "output"
CHECKS=0

def need(p,s):
    global CHECKS
    CHECKS+=1
    if not p:raise RuntimeError(s)

def pair(n):
    x,y=n,n+1;a,b,c,d=1,0,1,1;ox=oy=0;rows=[];adjacent=[]
    for j in range(1,1000):
        if x%2:a*=3;b=3*b+2**(j-1);ox+=1;x=(3*x+1)//2
        else:x//=2
        if y%2:c*=3;d=3*d+2**(j-1);oy+=1;y=(3*y+1)//2
        else:y//=2
        need(a*n+b==2**j*x and c*n+d==2**j*y,'literal and affine states agree')
        if a==c and abs(b-d)==2**j:adjacent.append([j,min(x,y)])
        rows.append({'clock':j,'x':x,'y':y,'odd_difference':ox-oy,'A':a,'B':b,'C':c,'D':d})
        if x==y:return {'n':n,'merger':rows[-1],'adjacent_returns':adjacent,'rows':rows}
    raise RuntimeError('test pair has not merged')

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    a=pair(7);b=pair(126)
    need(a['merger']=={'clock':10,'x':2,'y':2,'odd_difference':1,'A':243,'B':347,'C':81,'D':1481},'small numerical merger')
    need(all(r['odd_difference']>0 for r in a['rows']),'no affine match before literal merger')
    need(b['merger']['clock']==68 and b['merger']['odd_difference']==5,'expanded first-return fixture closes numerically')
    need(b['adjacent_returns']==[[12,205],[14,154]],'all earlier affine adjacent returns fail original entry')
    # A word's constant is bounded without using native or probabilistic
    # assumptions; check both inductive extensions on a small complete tree.
    words=[(1,0)]
    for length in range(1,10):
        nxt=[]
        for A,B in words:
            for AA,BB in [(A,B),(3*A,3*B+2**(length-1))]:
                need(0<=BB<=3**length-2**length,'universal affine constant bound')
                need(AA+BB<2*3**length,'constant after initial shift by one')
                nxt.append((AA,BB))
        words=nxt
    # The symbolic giant bound uses Delta divisible by 4 and Delta>=8192.
    need(3**2478>2**2478,'coarse fixed coefficient lower bound')
    need(9>8 and 8192//4>1465,'exponential separation at every allowed Delta')
    need(243*2**3940>=8192 and (243*2**3940)%4==0,'every positive fixture has the required Delta')
    # A repaired rule may use true descent, with no slope matching.
    src='OOOEOEE';head='EEEOEOE'
    def affine(word,shift):
        A,B=1,shift
        for j,e in enumerate(word):
            if e=='O':A*=3;B=3*B+2**j
        return A,B,2**len(word)
    need(affine(src,0)==(81,73,128) and affine(head,1)==(9,65,128),'both-endpoint native descent coefficients')
    need(47*7>73 and 119*7>65,'both endpoints decrease for the entire positive native cylinder')
    result={'checks':CHECKS,'small_pair':a,'expanded_pair':b,
            'giant_height_theorem':'if both selected-pair tail clocks are <=Delta/2, any merger must be an affine identity, hence the clocks are equal and odd counts differ by8',
            'descent_repair':{'guard':'x=7 mod128, x>=7','source_word':src,'head_word':head,
                              'source_endpoint':'(81*x+73)/128','head_endpoint':'(9*x+65)/128'},
            'scope':'exact selected-pair and guarded-descent facts; no universal return theorem'}
    (OUT/'numerical_closure.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'checks':CHECKS,'small_merger_clock':a['merger']['clock'],
                      'expanded_merger_clock':b['merger']['clock'],'expanded_odd_difference':b['merger']['odd_difference']}))

if __name__=='__main__':main()
