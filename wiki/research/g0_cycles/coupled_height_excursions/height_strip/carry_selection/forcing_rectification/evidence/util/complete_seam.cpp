#include <algorithm>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
using I=__int128_t;using U=__uint128_t;
struct Entry{int H;I k;uint64_t x,z;};
bool lesskey(const Entry&a,const Entry&b){return a.H<b.H||(a.H==b.H&&a.k<b.k);}
void out(I x){if(x<0){std::cout<<'-';x=-x;}if(x>=10)out(x/10);std::cout<<char('0'+x%10);}
I absI(I x){return x<0?-x:x;}
int main(int argc,char**argv){
 if(argc!=4)return 2;
 int t=std::atoi(argv[1]),a=std::atoi(argv[2]);uint64_t N=std::strtoull(argv[3],nullptr,10);
 std::vector<Entry> hi,lo;uint64_t survivors=0,guarded=0,seams=0,revs=0;long double best=0;Entry bx{},by{};
 for(uint64_t x=3;x<=N;x+=2){
  uint64_t z=x;int E=0;bool ok=true;
  for(int i=0;i<t;++i){if(z>(UINT64_MAX-1)/3){++guarded;ok=false;break;}uint64_t v=3*z+1;int e=__builtin_ctzll(v);z=v>>e;E+=e;if(z==1){ok=false;break;}}
  if(!ok)continue;++survivors;int H=E-a;
  if(!H||std::abs(H)>a-t)continue;
  // Product and sums must stay within signed 128 bits. No silent skipped case.
  int bits=64-__builtin_clzll(std::max(x,z));if(bits+std::abs(H)>=125){++guarded;continue;}
  if(H>0)hi.push_back({H,I(x)-(I(z)<<H),x,z});
  else lo.push_back({-H,I(z)-(I(x)<<(-H)),x,z});
 }
 std::sort(hi.begin(),hi.end(),lesskey);std::sort(lo.begin(),lo.end(),lesskey);
 size_t j=0;
 for(const Entry&p:hi){
  while(j<lo.size()&&lesskey(lo[j],p))++j;
  for(size_t k=j;k<lo.size()&&!lesskey(p,lo[k]);++k){const Entry&q=lo[k];
   I L=I(1)<<p.H,S=I(p.x)+L*q.x,dl=I(p.x)-q.z;
   if(S!=L*p.z+q.z){std::cerr<<"sum mismatch\n";return 3;}
   if(t==17&&a==27&&20*absI(p.k)>7*absI(dl)){std::cerr<<"exact ratio bound fails\n";return 4;}
   ++seams;bool rev=absI(dl)<absI(p.k);revs+=rev;
   long double rat=dl?static_cast<long double>(absI(p.k))/static_cast<long double>(absI(dl)):1e30L;
   if(rat>best){best=rat;bx=p;by=q;}
   if(rev){std::cout<<"REVERSAL t="<<t<<" a="<<a<<" H="<<p.H<<" x="<<p.x<<" y="<<q.x<<" xt="<<p.z<<" yt="<<q.z<<" k=";out(p.k);std::cout<<" delta=";out(dl);std::cout<<std::endl;}
  }
 }
 std::cout<<"t="<<t<<" a="<<a<<" N="<<N<<" survivors="<<survivors<<" high="<<hi.size()<<" low="<<lo.size()<<" seams="<<seams<<" reversals="<<revs<<" guarded="<<guarded<<" max_abs_k_delta="<<double(best)<<"\n";
 if(seams)std::cout<<"BEST H="<<bx.H<<" x="<<bx.x<<" y="<<by.x<<" xt="<<bx.z<<" yt="<<by.z<<std::endl;
 return guarded?2:(revs?1:0);
}
