// Exact depth-first dyadic progression sieve, bounded memory.
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <vector>
using I=unsigned long long;
int H,a,c,d; std::vector<int> es; std::vector<I> cap;
I nodes=0,singles=0,survivors=0,first=0; int last=0;
int val(I x){return __builtin_ctzll(x);}
I inv(I x,I p){for(I j=1;j<p;j+=2)if((x*j)%p==1)return j;return 0;}
void walk(int i,I r,I m,I v,I A,I n){
 ++nodes;
 if(v>cap[i])return;
 n=std::min(n,(cap[i]-v)/A+1);
 if(!n)return;
 if(i==d){survivors+=n;if(!first)first=r;return;}
 if(n==1){
  ++singles;
  for(int j=i;j<d;++j){
   last=std::max(last,j+1);
   int s=val(v); if(s>H)return;
   I z=a*v+(I(c)<<s),b=I(1)<<es[j];
   if(z%b)return;
   v=z/b;if(!v||v>cap[j+1])return;
  }
  ++survivors;if(!first)first=r;return;
 }
 last=std::max(last,i+1);
 for(int s=0;s<=H;++s){
  int q=std::max(s+1,es[i]); I p=I(1)<<q;
  I om=I(1)<<std::max(1,es[i]-s);
  I y=(om-(I(c)*inv(a,om))%om)%om;
  I xr=(I(1)<<s)*y;
  int g=std::min(val(A),q);I dg=I(1)<<g;
  if(v%dg!=xr%dg)continue;
  p/=dg;
  I k=0;
  if(p>1){
   I diff=(xr/(I(1)<<g)+p-(v/dg)%p)%p;
   k=diff*inv((A/dg)%p,p)%p;
  }
  if(k>=n)continue;
  I rr=r+m*k,mm=m*p,vv=(a*(v+A*k)+(I(c)<<s))>>es[i];
  I AA=(a*A*p)>>es[i],nn=(n-1-k)/p+1;
  walk(i+1,rr,mm,vv,AA,nn);
 }
}
int main(){
 if(scanf("%d%d%d%d",&a,&c,&H,&d)!=4)return 1;
 es.resize(d);cap.resize(d+1);
 for(auto& x:es)if(scanf("%d",&x)!=1)return 1;
 for(auto& x:cap)if(scanf("%llu",&x)!=1)return 1;
 if(cap[0])walk(0,1,2,1,2,(cap[0]+1)/2);
 printf("{\"H\":%d,\"depth_limit\":%d,\"last_tested_row\":%d,\"nodes\":%llu,\"singletons\":%llu,\"survivors\":%llu,\"first\":%llu}\n",H,d,last,nodes,singles,survivors,first);
}
