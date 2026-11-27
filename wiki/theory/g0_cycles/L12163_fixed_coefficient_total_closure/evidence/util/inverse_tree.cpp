// Optional exhaustive inverse-tree calculation for denominator dividing 3^21.
// The cap and slope valuation range are command-line parameters.
// The denominator-free carry proof does not depend on these large scans.
#include <array>
#include <cstdint>
#include <iostream>
#include <vector>
using I=__int128_t;
using L=long long;
constexpr L M=10460353203LL, G=1004872583LL;
int cap=5;
int minv=1,maxv=36;
bool allpairs=false;
std::array<L,50> p3;
std::uint64_t leaves=0, slopeok=0, paired=0, zeroedge=0, zerotype=0, tailok=0;

int valuation(I a) { if(a<0)a=-a; int k=0; while(a && !(a&1)){a>>=1;++k;}return k; }
struct Type{int o,c;bool ok;};
Type type(L a, L d, int limit=-1){
 if(limit<0)limit=cap;
 int o=0,c=0;
 while(a!=-d){
  if(a>=0 || !(a&1))return {o,c,false};
  I u=I(3)*a+d;if(!u)return {o,c,false};
  int k=valuation(u);++o;c+=k;if(c-o>limit)return{o,c,false};
  a=L(u/(I(1)<<k));
  if(d%3==0 && a%3==0){a/=3;d/=3;}
 }
 return{o,c,true};
}

I imod(I a,I m){a%=m;return a<0?a+m:a;}
L invodd(L a,int B){
 // Newton inverse modulo 2^64, then mask.
 std::uint64_t x=1,aa=a;for(int i=0;i<6;++i)x*=2-aa*x;
 return L(x&((1ULL<<B)-1));
}
bool decode(L r,int n,int B,I &R){
 std::vector<int>w;
 for(int k=n;k>1;--k){
  L x=L(imod(I(r)-p3[k-1],I(1)<<B));if(!x)return false;
  int e=valuation(x);if(e<1 || e>B-(k-1))return false;
  w.push_back(e);r=x>>e;B-=e;
 }
 if(r% (1LL<<B)!=1 || B<1)return false;
 w.push_back(B);R=0;int c=0;
 for(int i=0;i<n;++i){R+=I(p3[n-1-i])<<c;c+=w[i];}
 return true;
}
bool fzero(L H,L Y,L&Yp){
 I b=-I(65)*H-I(M)*Y,R;
 L r=L(imod(b*invodd(251,36),I(1)<<36));
 if(!decode(r,21,36,R))return false;
 I b2=251*R-b;if(b2%(I(1)<<36))std::abort();
 Yp=L(b2/(I(1)<<36));return Yp&1;
}
bool phi(L H,int e,L &Yp){
 int v=valuation(H);
 if(v>=37){
  if(e!=15)return false;
  I a=-I(M)-I(H/(1LL<<36))*G;
  I yy=251*a+16*I(H);if(yy%M)std::abort();
  Yp=L(yy/M);return Yp&1;
 }
 int n=22+e-v,B=37-v;if(n<1 || B<n+1)return false;
 I b=I(M)*p3[n]+I(2)*(H/(1LL<<v))*G,R;
 L r=L(imod(b*invodd(M,B),I(1)<<B));
 if(!decode(r,n,B,R))return false;
 I a=(I(M)*R-b)/(I(1)<<B);
 if((I(M)*R-b)%(I(1)<<B))std::abort();
 I yy=251*a+16*I(H);if(yy%M)std::abort();
 Yp=L(yy/M);return Yp&1;
}
void inspect(L a){
 ++leaves;I hh=I(M)*27781-251*I(a);
 if(hh%16)return;L H=L(hh/16);if(H<=0)return;
 int v=valuation(H);if(v<minv || v>maxv)return;++slopeok;
 auto ob=type(a+6*M,M);if(!ob.ok)return;++paired;
 auto oa=type(a,M);if(!oa.ok)std::abort();
 if(allpairs)std::cout<<"ALL_PAIR "<<H<<" "<<a<<" "<<oa.o<<" "<<oa.c<<" "<<ob.o<<" "<<ob.c<<" "<<v<<"\n";
 if(paired<=12)std::cout<<"PAIR "<<H<<" "<<a<<" "<<oa.o<<" "<<oa.c<<" "<<ob.o<<" "<<ob.c<<" "<<v<<"\n";
 L y0,y1;
 if(!fzero(H,27781,y0) || !fzero(H,29287,y1))return;++zeroedge;
 if(!type((I(M)*y0-16*I(H))/251,M).ok || !type((I(M)*y1-16*I(H))/251,M).ok)return;++zerotype;
 if(zerotype<=20)std::cout<<"ZERO_PAIR "<<H<<" "<<a<<" "<<oa.o<<" "<<oa.c<<" "<<ob.o<<" "<<ob.c<<" "<<y0<<" "<<y1<<" "<<v<<"\n";
 L yi,yj;
 if(!phi(H,oa.c-oa.o,yi) || !phi(H,ob.c-ob.o,yj))return;
 if(!type((I(M)*yi-16*I(H))/251,M).ok || !type((I(M)*yj-16*I(H))/251,M).ok)return;++tailok;
 std::cout<<"SURVIVOR "<<H<<" "<<a<<" "<<y0<<" "<<y1<<" "<<yi<<" "<<yj<<"\n";
}
void dfs(int depth,int remain,L a){
 if(depth==21){inspect(a);return;}
 for(int e=0;e<=remain;++e)dfs(depth+1,remain-e,a*(1LL<<(1+e))-p3[depth]);
}
int main(int argc,char**argv){
 if(argc>1)cap=std::atoi(argv[1]);
 if(argc>2)minv=std::atoi(argv[2]);
 if(argc>3)maxv=std::atoi(argv[3]);
 if(argc>4)allpairs=true;
 p3[0]=1;for(int i=1;i<40;++i)p3[i]=p3[i-1]*3;
 std::uint64_t expected=0;
 for(int a=-1;a>=-(1<<cap);a-=2){auto t=type(a,1);if(t.ok){
  std::cout<<"TERMINAL "<<a<<" "<<t.o<<" "<<t.c<<"\n";
  dfs(0,cap-(t.c-t.o),a);
 }}
 std::cout<<"COUNTS leaves="<<leaves<<" slope="<<slopeok<<" paired="<<paired
 <<" zero_edge="<<zeroedge<<" zero_type="<<zerotype<<" tail="<<tailok<<"\n";
}
