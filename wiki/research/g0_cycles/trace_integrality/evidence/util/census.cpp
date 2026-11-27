// Enumerate exact positive exponent words; uint64_t bounds checked by the driver.
#include <algorithm>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <sstream>
#include <string>
#include <vector>
using U = uint64_t;
int p,t,a,K,A;
U Dt,Phi,D,q,N,C,Cphi,Z,Zq,Zphi,primZ,plusgap,minusgap,zerogap;
U min_gap;
std::vector<U> hist, cond;
std::vector<int> w, witness;
std::vector<U> target_den;
U primitivePhi,failed_descent,highPhi;
std::vector<int> failed_witness,high_witness;
U failed_q, high_num, high_den;
bool primitive();

void phi_test(U r) {
 if(!primitive()) return;
 ++primitivePhi;
 U den=D/std::gcd(D,r);
 bool target=false;
 for(U dv:target_den) if(den%dv==0) {target=true;break;}
 if(!target) {++failed_descent;if(failed_witness.empty()){failed_witness=w;failed_q=den;}}
 U mn=r,rr=r;
 for(int e:w) {
  U nn=3*rr+D;
  if(nn%(U(1)<<e))std::abort();
  rr=nn>>e;
  mn=std::min(mn,rr);
 }
 if(rr!=r)std::abort();
 if(mn>D)++highPhi;
 if(!high_den || (__uint128_t)mn*high_den > (__uint128_t)high_num*D) {
  high_num=mn;high_den=D;high_witness=w;
 }
}

bool primitive() {
 for(int k=1;k<K;++k) if(K%k==0) {
  bool same=true;
  for(int j=k;j<K;++j) if(w[j]!=w[j%k]) { same=false; break; }
  if(same) return false;
 }
 return true;
}

void leaf(U r, U rt, int st) {
 ++N;
 U h=r%Dt;
 ++hist[h];
 if(r%q==0) { ++C; ++cond[h]; if(h==0) ++Zq; }
 if(r%Phi==0) { ++Cphi; if(h==0) ++Zphi; phi_test(r); }
 if(h!=0) return;
 ++Z;
 if(p!=2 || !primitive()) return;
 // q_source | Phi exactly when Dt divides r, since gcd(Dt,Phi)=1 for p=2.
 ++primZ;
 U den=D/std::gcd(D,r), x=r/std::gcd(D,r);
 U num=1;
 for(int i=0;i<t;++i) num*=3;
 // x_t=(3^t*x+den*rho_u)/2^st.
 num=num*x+den*rt;
 if(num % (U(1)<<st)!=0) std::abort();
 U y=num>>st;
 if(x>y) ++plusgap;
 else if(x<y) ++minusgap;
 else ++zerogap;
 U gap=x>y?x-y:y-x;
 if(gap && (!min_gap || gap<min_gap)) { min_gap=gap; witness=w; }
}

void dfs(int j,int s,U r,U rt,int st) {
 // r is the carry of the first j letters; s their exponent sum.
 if(j==t) { rt=r; st=s; }
 if(j==K-1) {
  w[j]=A-s;
  leaf(3*r+(U(1)<<s),rt,st);
  return;
 }
 U next=3*r+(U(1)<<s);
 for(int e=1;e<=A-s-(K-j-1);++e) {
  w[j]=e;
  dfs(j+1,s+e,next,rt,st);
 }
}

int main(int argc,char**argv) {
 if(argc!=6) return 2;
 p=std::atoi(argv[1]);t=std::atoi(argv[2]);a=std::atoi(argv[3]);q=std::strtoull(argv[4],0,10);
 K=p*t;A=p*a;
 std::stringstream ds(argv[5]);std::string token;
 while(std::getline(ds,token,','))target_den.push_back(std::stoull(token));
 U mt=1,mk=1;
 for(int i=0;i<t;++i) mt*=3;
 for(int i=0;i<K;++i) mk*=3;
 Dt=(U(1)<<a)-mt;D=(U(1)<<A)-mk;Phi=D/Dt;
 hist.resize(Dt);cond.resize(Dt);w.resize(K);
 dfs(0,0,0,0,0);
 std::cout<<"{\"p\":"<<p<<",\"t\":"<<t<<",\"a\":"<<a
  <<",\"q\":"<<q<<",\"Delta\":"<<Dt<<",\"Phi\":"<<Phi
  <<",\"words\":"<<N<<",\"q_divisible\":"<<C
  <<",\"Phi_divisible\":"<<Cphi<<",\"Delta_divisible\":"<<Z
  <<",\"q_and_Delta\":"<<Zq<<",\"Phi_and_Delta\":"<<Zphi
  <<",\"primitive_Delta\":"<<primZ<<",\"gap_signs\":["<<minusgap<<","<<zerogap<<","<<plusgap
  <<"],\"min_gap\":"<<min_gap<<",\"witness\":[";
 for(size_t j=0;j<witness.size();++j) {if(j)std::cout<<",";std::cout<<witness[j];}
 std::cout<<"],\"primitive_Phi\":"<<primitivePhi<<",\"failed_descent\":"<<failed_descent
  <<",\"failed_q\":"<<failed_q<<",\"failed_witness\":[";
 for(size_t j=0;j<failed_witness.size();++j){if(j)std::cout<<",";std::cout<<failed_witness[j];}
 std::cout<<"],\"Phi_min_above_one\":"<<highPhi<<",\"max_min\":["<<high_num<<","<<high_den
  <<"],\"high_witness\":[";
 for(size_t j=0;j<high_witness.size();++j){if(j)std::cout<<",";std::cout<<high_witness[j];}
 std::cout<<"],\"hist\":[";
 for(size_t j=0;j<hist.size();++j) {if(j)std::cout<<",";std::cout<<hist[j];}
 std::cout<<"],\"conditional_hist\":[";
 for(size_t j=0;j<cond.size();++j) {if(j)std::cout<<",";std::cout<<cond[j];}
 std::cout<<"]}"<<std::endl;
}
