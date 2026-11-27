"""Original-price test of extending the second-Pillai-solution supplier."""
from pathlib import Path
import json
OUT=Path(__file__).resolve().parents[1]/'output'
CHECKS=0
def ck(x,s):
    global CHECKS
    CHECKS+=1
    if not x:raise ArithmeticError(s)
def T(n):return (3*n+1)//2 if n%2 else n//2
def trace(n,cap=20000):
    values=[n];w='';A,B,D=1,0,1
    for _ in range(cap):
        if n==1:return dict(values=values,word=w,length=len(w),odds=w.count('O'),A=A,B=B,D=D)
        p=n%2;w+='O' if p else 'E'
        if p:A*=3;B=3*B+D
        D*=2;n=T(n);values.append(n)
    raise ArithmeticError('cap exhausted, no conclusion')
def main():
    expected=json.loads((Path(__file__).resolve().parents[1]/'assets/original_terminal_witnesses.json').read_text())
    ck([r['k'] for r in expected]==[5,11],'complete original witness domain')
    rows=[]
    for k in (5,11):
        m=k-2;R=4*(2**(k+1)-1)//9;Q=2**m
        upper=trace(R-1);low=trace(3**m-1)
        ck(upper['values'][k+3]==3**k-1,'literal original entrance')
        deadline=k+3+low['length'];term=upper['values'][deadline]
        C=2**low['length']-3**(m+low['odds'])
        ck(C==low['B']-3**low['odds'],'same terminal constant')
        union={}
        for q in range(2,R,2):
            if q%3==0:continue
            tr=trace(q-1)
            for t,y in enumerate(tr['values']):union.setdefault(y,(q,t,tr['word'][:t]))
        ck(1 in union and 2 in union,'complete postterminal cycle in union')
        meet=next((t,y,union[y]) for t,y in enumerate(upper['values']) if y in union)
        row=dict(k=k,m=m,R=R,Q=Q,lower_word=low['word'],lower_length=low['length'],lower_odds=low['odds'],
                 carry=C,deadline_head=deadline,terminal_source=term,first_meeting=meet,
                 upper_word=upper['word'][:meet[0]],unpaid_through_deadline=meet[0]>deadline)
        if meet[0]>deadline:row['payment_tail']=upper['word'][deadline:meet[0]]
        want=next(r for r in expected if r['k']==k)
        ck(json.loads(json.dumps(row))==want,'exact original terminal and earliest complete-union merger')
        ck(meet[0]>deadline,'actual unpaid terminal')
        ck(2<=meet[2][0]<R and meet[2][0]%2==0 and meet[2][0]%3!=0,'canonical original-priced donor')
        rows.append(row)
    (OUT/'original_terminal.json').write_text(json.dumps(dict(checks=CHECKS,rows=rows),indent=2)+'\n')
    for r in rows:print({k:r[k] for k in ('k','R','Q','lower_length','lower_odds','carry','deadline_head','terminal_source','first_meeting','unpaid_through_deadline')})
if __name__=='__main__':main()
