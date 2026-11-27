// Exact positive-conductor pair scan, no floating-point rejection.
#include <gmpxx.h>
#include <fstream>
#include <iostream>
#include <vector>
struct Row {int q,i,off,s; mpz_class W,F,E;};
int main(int argc,char**argv){
  if(argc!=3) return 2;
  std::ifstream in(argv[1]); std::ofstream out(argv[2]);
  mpz_class n,X; int t,s,count; in>>n>>t>>s>>X>>count;
  std::vector<Row> rows(count);
  for(auto&r:rows) in>>r.q>>r.i>>r.off>>r.s>>r.W>>r.F>>r.E;
  if(!in) return 3;
  mpz_class pt=mpz_class(1)<<t, ps;
  mpz_ui_pow_ui(ps.get_mpz_t(),3,s);
  mpz_class A,E,B,G,a,b,g,H,den,Nnum,lhs,rhs,tmp;
  unsigned long long pairs=0,eligible=0,hits=0;
  for(int lo=0;lo<count;){
    int hi=lo+1; while(hi<count && rows[hi].q==rows[lo].q) ++hi;
    for(int j=lo;j<hi;++j) for(int i=lo;i<j;++i){
      ++pairs; auto&u=rows[i];auto&v=rows[j];
      if(u.i>=v.i || u.s>=v.s) continue;
      ++eligible;
      A=v.W*u.F-u.W*v.F; E=v.W*u.E-u.W*v.E;
      if(A==0 || E==0) continue;
      mpz_gcd(G.get_mpz_t(),A.get_mpz_t(),E.get_mpz_t());
      if(A<0) G=-G;
      A/=G; E/=G; B=E-n*A;
      a=pt*A; b=ps*E-pt*X*A;
      mpz_gcd(g.get_mpz_t(),a.get_mpz_t(),b.get_mpz_t());
      a/=g; b/=g;
      H=A+abs(B); Nnum=(a>abs(b)?a:mpz_class(abs(b)))*H;
      den=mpz_class(1)<<mpz_scan1(E.get_mpz_t(),0);
      // N^4 <= X is exactly storage for C=1, theta=1/2.
      lhs=Nnum*Nnum; lhs*=lhs; rhs=den*den; rhs*=rhs; rhs*=X;
      if(lhs<=rhs){
        ++hits;
        out<<u.i<<' '<<u.off<<' '<<v.i<<' '<<v.off<<' '<<u.q<<' '
           <<A<<' '<<B<<'\n';
      }
    }
    out.flush();
    std::cout<<"q "<<rows[lo].q<<" pairs "<<pairs<<" eligible "<<eligible<<" hits "<<hits<<std::endl;
    lo=hi;
  }
  std::cout<<"DONE "<<pairs<<' '<<eligible<<' '<<hits<<std::endl;
}
