"""Targeted symbolic-domain and first-return tests; no larger source census."""
import sys
from pathlib import Path
base=Path(__file__).resolve().parents[3]/'growing_mergers/evidence'
sys.path.insert(0,str(base.resolve()))
from heads import root,head,merger
from arithmetic import replay,require,vp

for residue,modulus,word,A,C,Q in [
    (1,16,'1110100',81,73,128),
    (9,32,'11101010',243,283,256),
]:
    # The parity guard is certified at one source modulo 2^len(word).
    # The period preserves that class; the affine formula proves descent.
    require(pow(3,modulus,2**(len(word)-1))==1,'power-family guard period')
    for k in [0,1,4,64,4096]:
        D=residue+modulus*k; n=2*3**D+1
        end=(A*n+C)//Q
        require((A*n+C)%Q==0,'affine endpoint')
        replay(n,word,end)
        require(end<n,'descent')
        require(len(word)<=2*n.bit_length()**2,'original clock')
    print('all-height descent domain',residue,modulus,'word',word,'affine',A,C,Q)

for D in [1,5,9,13,17,21,25,29,33,45,65,129,257]:
    n=2*3**D+1; h=n.bit_length(); z=(3**(D+3)+23)//8
    replay(n,'1110',z)
    K=vp(z+1,2); E=3**K*((z+1)//2**K)-1; b=vp(E,2)
    require(4+K+b<=3*h+6<=2*h*h,'first-return clock bound')
    best_a=n; best_b=n
    for v in range(1,b+1):
        y=E//2**v; a,p=root(y)
        # Original-source comparison, no substitution by a<y.
        left=2**p*(3**K*(27*n+35)+2**(K+4)*(2**v-1))
        right=3**p*2**(K+v+4)*(n+1)
        require((a<n)==(left<right),'exact head comparison')
        best_a=min(best_a,a); best_b=min(best_b,head(y)[0])
    result=merger(n)
    print('D',D,'K',K,'halvings',b,'first-return-time',4+K+b,
          'root_pays',best_a<n,'loop_pays',best_b<n,
          'later_merger',result['new_merger']['j'] if result['new_merger'] else None,
          'window',2*h*h)

from incoming import two_run_head
for K in [2,3,4,5,7,11]:
    v=1 if K%2 else 3
    target=2**(K+3)*v-31
    r=0
    for bits in range(5,K+6):
        if pow(81,r,2**bits)!=target%2**bits:
            r+=2**(bits-5)
    if r==0:
        r+=2**(K+1)
    D=4*r-3; n=2*3**D+1; z=(3**(D+3)+23)//8
    require(vp(z+1,2)==K,'constructed odd creation')
    E=3**K*((z+1)//2**K)-1
    require(vp(E,2)==1,'constructed single halving')
    y=E//2
    require(head(y)[0]==z>n,'loop retraces second root')
    x=z
    for j in range(K+2):
        require(head(x)[0]>=n,'no earlier B head on the run')
        if j<K+1:
            x=x//2 if x%2==0 else (3*x+1)//2
    other=two_run_head(y,n) if K<=4 else None
    if K<=4:
        require(other is None,'complete two-run absence at the retained first return')
    print('unbounded retracing domain K',K,'D',D,'time',K+5,
          'two_run_head',other if K<=4 else 'not searched')

for D,K in [(13,2),(37,3),(53,4)]:
    n=2*3**D+1
    x=n; word=''; found=None
    for j in range(K+14):
        if j>=K+6:
            a=two_run_head(x,n)
            if a is not None:
                replay(n,word,x)
                found={'j':j,'endpoint':x,'head':a,'forward_word':word}
                break
        word+=str(x%2)
        x=x//2 if x%2==0 else (3*x+1)//2
    require((found is not None and found['j']==14) if D==13 else found is None,'declared later two-run interval')
    print('moving two-run repair D',D,'K',K,'result',found)
for D in [37,53]:
    n=2*3**D+1
    result=merger(n)
    hit=result['new_merger']
    expected=(24,770220981744131246,770220981744131246,'111011101001111101010100','') if D==37 else (36,35405786924143188465368237,53108680386214782698052356,'111011110111111111010110010011010000','1')
    require(hit is not None and (hit['j'],hit['head'],hit['endpoint'],hit['forward_word'],hit['incoming_word'])==expected,'retained original-clock certificate')
    print('continued original clock D',D,'certificate',result['new_merger'],'window',result['window'])
