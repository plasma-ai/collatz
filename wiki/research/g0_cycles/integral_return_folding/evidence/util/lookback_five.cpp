// Complete endpoint candidate filter at memory L<=5. __int128 arithmetic;
// Enumerated endpoint bounds for L<=5 are below 3^70 < 2^112.
// Build with signed-integer-overflow instrumentation; powers reach 3^79.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <set>
#include <tuple>
#include <vector>
using I=__int128_t;
using S=std::pair<int,I>;
I p3[90];
bool nonbinary=false;
S bit(I mu,S s,int e) {
  auto [d,m]=s;
  int f=(int)((m+e)%2); if(f<0)f+=2;
  int dn=d+e-f;
  I v;
  if(d>=0) v=dn>=0 ? p3[e]*m+p3[dn]*f-mu*e : 3*m+1-3*mu*e;
  else v=p3[f]*m+f-mu*p3[-dn]*e;
  if(v%2 || abs(dn)>=80) std::abort();
  return {dn,v/2};
}
S block(I mu,S s,int which) {
  for(int e: which==0?std::vector<int>{1,1,0}:
      nonbinary?std::vector<int>{1,1,1,0,0}:std::vector<int>{1,1,0,1,0})s=bit(mu,s,e);
  return s;
}
std::vector<S> core(I mu,S seed,int L) {
  std::set<S> seen{seed},front{seed};
  for(int j=0;j<L;j++) {
    std::set<S> next;
    for(S s:front) for(int w:{0,1})next.insert(block(mu,s,w));
    seen.insert(next.begin(),next.end());front=next;
  }
  for(S s:seen) for(int w:{0,1})if(!seen.count(block(mu,s,w)))return {};
  for(int mask=0;mask<(1<<L);mask++) {
    std::set<S> ends;
    for(S s:seen) {
      for(int j=0;j<L;j++)s=block(mu,s,(mask>>j)&1);
      ends.insert(s);
    }
    if(ends.size()!=1)return {};
  }
  return {seen.begin(),seen.end()};
}
std::string dec(I n) {
  if(!n)return "0";
  bool neg=n<0;if(neg)n=-n;
  std::string s;
  while(n){s.push_back('0'+n%10);n/=10;}
  if(neg)s.push_back('-');std::reverse(s.begin(),s.end());return s;
}
int main(int argc,char**argv) {
  int L=argc>1?atoi(argv[1]):5;
  nonbinary=argc>2;
  if(L<1||L>5)return 2;
  p3[0]=1;for(int i=1;i<80;i++)p3[i]=3*p3[i-1];
  int prefix=nonbinary?3:5;
  int nbits=5*L-prefix,N=1<<nbits;
  std::vector<int64_t> num(N);std::vector<int> pop(N);
  for(int j=0;j<nbits;j++) for(int m=0;m<(1<<j);m++) {
    num[m+(1<<j)]=3*num[m]+(1LL<<j);pop[m+(1<<j)]=pop[m]+1;
  }
  std::vector<int> nq;
  for(int t=0;t<32;t++)if(__builtin_popcount((unsigned)t)==3) {
    int exits=0;for(int j=0;j<5;j++)exits+=((t>>j)&1) && !((t>>((j+1)%5))&1);
    if(nonbinary && exits!=1)continue;
    int n=0;for(int j=0;j<5;j++)if((t>>j)&1)n=3*n+(1<<j);nq.push_back(n);
  }
  std::set<std::tuple<I,int,I>> filtered;
  int64_t candidates=0;
  for(int np:{5,7,10}) {
    int pref=-1,hp=0,nn=0;
    for(int t=0;t<(1<<prefix);t++) {
      int n=0,h=0;for(int j=0;j<prefix;j++)if((t>>j)&1){n=3*n+(1<<j);h++;}
      if(((I(np)*p3[h]-n)%(1<<prefix)+(1<<prefix))%(1<<prefix)==(1<<(prefix-1))) {
        if(pref!=-1)return 3;
        pref=t;hp=h;nn=n;
      }
    }
    if(pref<0)return 4;
    for(int t=0;t<N;t++) {
      int h=hp+pop[t];I n=p3[pop[t]]*nn+(1<<prefix)*I(num[t]);
      for(int q:nq) {
        I X=(I(1)<<(5*L))*q-5*n+5*np*p3[h];
        if(X<=0)continue;
        if(nonbinary) {if(X%88!=44)continue;}
        else if(X%32!=16)return 5;
        candidates++;
        I mu=X/(nonbinary?44:16);int j=0;while(mu%3==0){mu/=3;j++;}
        int d=h+(nonbinary?0:1)-j;
        S s=d>=0?S(d,5*mu-p3[d]*np):S(d,5*mu*p3[-d]-np);
        // P-fixed construction, tested as an independent guard.
        if(block(mu,s,0)!=s)continue;
        S z=s;for(int k=0;k<L;k++)z=block(mu,z,1);
        if(block(mu,z,1)!=z)continue;
        S back=z;for(int k=0;k<L;k++)back=block(mu,back,0);
        if(back!=s)continue;
        filtered.insert({mu,d,s.second});
      }
    }
    std::cerr<<"phase "<<np<<" candidates "<<candidates<<" filtered "<<filtered.size()<<"\n";
  }
  std::set<std::pair<I,std::vector<S>>> folds;
  for(auto [mu,d,m]:filtered) {
    auto ss=core(mu,{d,m},L);
    if(!ss.empty())folds.insert({mu,ss});
  }
  std::cout<<"{\"memory\":"<<L<<",\"raw_candidates\":"<<candidates
           <<",\"filtered_seeds\":"<<filtered.size()<<",\"folds\":[";
  bool first=true;
  for(auto [mu,ss]:folds) {
    if(!first)std::cout<<",";first=false;
    std::cout<<"{\"mu\":"<<dec(mu)<<",\"states\":[";
    bool f=true;for(auto [d,m]:ss){if(!f)std::cout<<",";f=false;std::cout<<"["<<d<<","<<dec(m)<<"]";}
    std::cout<<"]}";
  }
  std::cout<<"]}\n";
}
