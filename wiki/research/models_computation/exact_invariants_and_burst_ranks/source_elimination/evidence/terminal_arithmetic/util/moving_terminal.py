"""Native third-odd carry families keep the same canonical original."""
from pathlib import Path
import json
OUT=Path(__file__).resolve().parents[1]/'output'
CHECKS=0
def ck(x,s):
    global CHECKS
    CHECKS+=1
    if not x:raise ArithmeticError(s)
def val(n):
    a=0
    while n%2==0:n//=2;a+=1
    return a
def native_guard(a,b):
    c=2**(a+2)-3;L=a+b+3
    # 3^(m+2)=-c modulo2^L; then choose the next exponent bit
    # to make this valuation EXACTLY L.
    j=1
    for h in range(3,L):
        if (pow(3,j,2**(h+1))+c)%2**(h+1):j+=2**(h-2)
    ck((pow(3,j,2**L)+c)%2**L==0,'odd power root')
    if (pow(3,j,2**(L+1))+c)%2**(L+1)==0:j+=2**(L-2)
    m=j-2;period=2**(L-1)
    m+=period*((3-m)*pow(period,-1,9)%9)
    while m<=2*(L+2):m+=9*period
    ck(m%9==3 and m%2==1 and val(m+1)==a,'original and first valuation')
    ck((pow(3,m+2,2**(L+1))+c)%2**(L+1)==2**L,'second valuation')
    k=m+2
    ck(k%9==5,'k+1 exact v3=1')
    # Native replay uses only the required original bits.
    word='EO'+'E'*a+'O'+'E'*b+'O'
    x=(pow(3,m,2**(len(word)+1))-1)%2**(len(word)+1)
    for ch in word:
        ck(x%2==int(ch=='O'),'native lower word')
        x=(3*x+1)//2 if x%2 else x//2
    C=2**(a+2)*(3+2**(b+1))-9
    ck(C>13,'Bennett positive nonexceptional key')
    # Since m>2*length, every actual prefix value exceeds1.
    ck(m>len(word)+1,'no premature terminal hidden by modular replay')
    return dict(a=a,b=b,m=m,k=k,modulus=9*period,carry=C,word=word,
                original_rank='4*(2^(k+1)-1)/9',companion_rank='2^(k-2)',
                endpoint=f'(3^(m+3)+{C})/2^{a+b+4}')
def main():
    rows=[native_guard(a,b) for a in range(1,9) for b in range(13)]
    (OUT/'moving_terminal.json').write_text(json.dumps(dict(checks=CHECKS,rows=rows,
        scope='Finite replay of an arbitrary-a,b guard construction; no terminal solution or global cover asserted.'),indent=2)+'\n')
    print('checks',CHECKS,'native a,b guards',len(rows))
    print('a=1 examples',[(r['b'],r['m'],r['carry']) for r in rows if r['a']==1][:6])
if __name__=='__main__':main()
