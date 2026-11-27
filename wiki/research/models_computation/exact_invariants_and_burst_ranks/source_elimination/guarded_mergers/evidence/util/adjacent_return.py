"""Native adjacent return, an adaptive repair, and its exact infinite failure."""
from pathlib import Path
import json
OUT=Path(__file__).resolve().parent.parent / "output"
CHECKS=0

def need(p,s):
    global CHECKS
    CHECKS+=1
    if not p:raise RuntimeError(s)

def val2(x):
    need(x!=0,'finite binary valuation')
    return (abs(x)&-abs(x)).bit_length()-1

def replay(x,word,m=3,c=1):
    for letter in word:
        need((x%2==1)==(letter=='O'),'every prescribed letter is native')
        x=(m*x+c)//2 if letter=='O' else x//2
    return x

def words(h):return 'E'+'O'*(h-1)+'EEE'+'OO', 'O'*h+'EOEEE'

def template(h,u):
    need(h>=1 and u>0 and u%2==1,'ordinary native parameters')
    need((3**(h-1)*u)%32==25,'whole first-return guard')
    x=2**h*u-2;R=(3**(h+1)*u-1)//32
    sw,hw=words(h)
    need(replay(x,sw)==R+1 and replay(x+1,hw)==R,'whole first return')
    a=b=0
    for i,(se,he) in enumerate(zip(sw,hw),1):
        a+=(se=='O');b+=(he=='O')
        need(a!=b or i==h+5,'first equal-slope return')
    s=val2(R-1)//2
    M=1+3**s*(R-1)//4**s
    need(replay(R,'OE'*s)==M and replay(R+1,'EO'*s)==M+1,'maximal adjacent contractions')
    need(M%4!=1,'the specified contraction cannot continue')
    need((M-x)*2**(2*s+5)==(3**(h+s+1)-2**(h+2*s+5))*u+3*2**(2*s+5)-33*3**s,
         'exact unchanged-entry price')
    return {'h':h,'u':str(u),'x':str(x),'first_return':str(R),'s':s,'endpoint':str(M),
            'strict_decrease':M<x}

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    count=0
    for h in range(1,41):
        for u in range(1,512,2):
            if (3**(h-1)*u)%32==25:
                template(h,u);count+=1
    # Construct a guarded family on which sufficiently many contractions
    # DO pay. This is not asserted to cover all ordinary inputs.
    positive=[]
    for h in range(3,41):
        s=0
        while 2*3**(h+s+1)>2**(h+2*s+5):s+=1
        mod=2**(2*s+5)
        u=(33*pow(3**(h+1),-1,mod))%mod
        r=template(h,u)
        R=int(r['first_return']);x=int(r['x'])
        M=1+3**s*(R-1)//4**s
        need(R%4**s==1%4**s,'chosen contraction guard')
        need(M<x,'specified positive guarded contraction')
        positive.append({'h':h,'chosen_s':s,'u':str(u),'endpoint':str(M),'original_entry':str(x)})
    bad=[]
    for j in range(9):
        h=192*j+7;r=template(h,1)
        need(r['s']==1 and not r['strict_decrease'],'infinite failure family sample')
        need((2**h-1)%9==1,'basic original clauses do not immediately pay upper input')
        need(int(r['endpoint'])==(3**(h+2)+29)//128,'explicit failed endpoint')
        bad.append(r)
    # Both cycle controls fail the native words used by the claimed repair.
    failures=[]
    for m,c in [(3,-1),(5,1)]:
        failed=False
        try:replay(126,words(7)[0],m,c);replay(127,words(7)[1],m,c)
        except RuntimeError:failed=True
        need(failed,'control cannot use this native plus-one word')
        failures.append([m,c])
    result={'checks':CHECKS,'literal_template_cases':count,'guarded_successes':positive,
            'failure_family_samples':bad,'failed_controls':failures,
            'failure_theorem':'h=192*j+7,u=1: maximal specified contraction has s=1 and endpoint>x',
            'scope':'native return and price tests; no all-original acquisition or global confluence claim'}
    (OUT/'return_templates.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'checks':CHECKS,'literal_template_cases':count,'guarded_successes':len(positive),
                      'failure_family_samples':len(bad)}))

if __name__=='__main__':main()
