"""Exact finite regression helper; invoked by the owning evidence main."""


def run(check):
    """Exact synchronized source/old-companion/new-companion compression."""
    import json
    from pathlib import Path
    OUT=Path(__file__).resolve().parents[1]/'output'
    OUT.mkdir(parents=True,exist_ok=True)

    def native(x,w):
     for c in w:
      if (x&1)!=(c=='O'):raise AssertionError((x,w,c))
      x=(3*x+1)//2 if c=='O' else x//2
     return x
    rows=[];tests=0
    for r in range(1,41):
     for C in range(1,102,2):
      if ((1<<r)*C+1)%3:continue
      U=((1<<r)*C+1)//3
      z=(4*U-1)//3
      # U=1 mod3 is also needed for the actual valuation-two interface.
      if (4*U-1)%3:continue
      if r%2:
       d=(r-1)//2;word='O'+'OE'*d;S=3**d*C+1
      else:
       d=r//2;word='O'+'OE'*(d-1)+'O';S=3**d*C+2
      if len(word)!=r:raise AssertionError('clock')
      if native(U,word)!=S:raise AssertionError('source')
      if native(9*z-1,'E'*(r+2))!=C:raise AssertionError('old companion')
      if native(18*U-7,'O'*(r+1))!=3**(r+2)*C-1:raise AssertionError('new companion')
      if not C<S<3**(r+2)*C-1:raise AssertionError('ordering')
      check(C<S<3**(r+2)*C-1, 'three simultaneous values lie in order')
      tests+=1
      if r<=6 and len([v for v in rows if v['r']==r])==0:rows.append({'r':r,'C':C,'U':U,'source_word':word,'three_values':[S,C,3**(r+2)*C-1]})
    report={'tested':tests,'r_range':[1,40],'examples':rows,'scope':'universal word identities and native parity deduction in the owning proof; finite regression only here'}
    (OUT/'fractional_three_values.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))
