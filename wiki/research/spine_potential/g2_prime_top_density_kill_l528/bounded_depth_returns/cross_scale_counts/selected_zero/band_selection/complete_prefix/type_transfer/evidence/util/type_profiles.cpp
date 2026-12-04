// Same complete CRT sets; condition the past weights on full count type.
#define main aggregate_main
#include "interior_aggregate.cpp"
#undef main
#include <unordered_map>

struct History {
  U p;
  std::vector<int> word;
  int twos=0,threes=0;
};
struct Prefix {int j=0,k=0;U c=0;};
using TypeCell=std::tuple<uint64_t,int,int,int,int,int>;
uint64_t modular_inverse(uint64_t a,uint64_t m) {
  int64_t x0=1,x1=0,b0=a,b1=m;
  while(b1) {int64_t q=b0/b1,t=b0-q*b1;b0=b1;b1=t;t=x0-q*x1;x0=x1;x1=t;}
  need(b0==1,"coprime phase inverse");return (x0%int64_t(m)+m)%m;
}
int main(int argc,char**argv) {
  need(argc==3,"usage: type_profiles band output");
  int b=std::stoi(argv[1]);Band band(b,true);
  band.future(0,0,0,0,0,0);band.past(0,0,0,0,1,0,0,0);
  std::vector<History> histories;
  for(U p:band.dumpp) {
    History h;h.p=p;U z=p;int k=0;
    while(k<band.k_target) {
      int d=(2*z-1)%27==0?3:2;
      need((2*z-1)%band.pow3[d]==0,"complete inverse divisibility");
      z=(U(1)<<d)*((2*z-1)/band.pow3[d]);
      need(z>=4,"oldest positive");k+=d;h.word.push_back(d);
      h.twos+=d==2;h.threes+=d==3;
    }
    histories.push_back(std::move(h));
  }
  std::array<std::map<uint64_t,Prefix>,12> prefixes;
  std::array<std::map<TypeCell,uint64_t>,12> weights;
  for(int ell=0;ell<12;ell++)for(const auto &h:histories) {
    Prefix pi;uint64_t code=1;size_t t=0;
    while(pi.k<ell) {
      int d=h.word[t++];pi.c=(pi.c<<(d+1))+(U(1)<<d)*band.pow3[pi.k];
      pi.j+=d+1;pi.k+=d;code=2*code+d-2;
    }
    need(t<h.word.size(),"complete next block remains");
    prefixes[ell][code]=pi;
    ++weights[ell][TypeCell{code,h.twos,h.threes,h.word.back(),int(h.p%16),h.word[t]}];
  }
  std::array<uint64_t,15> powers,moduli;
  std::array<std::unordered_map<uint64_t,uint32_t>,15> hist;
  powers[0]=1;for(int s=1;s<15;s++)powers[s]=3*powers[s-1];
  for(int s=0;s<15;s++)moduli[s]=16*powers[s];
  auto phase=[&](const Prefix &pi,int ell,int r,int d) {
    uint64_t m=powers[ell+3];
    uint64_t rho=uint64_t((pi.c+band.pow3[pi.k]*(d==2?23:14))%m);
    rho=rho*modular_inverse(uint64_t((U(1)<<pi.j)%m),m)%m;
    uint64_t t=((r+16-rho%16)*modular_inverse(m%16,16))%16;
    return rho+m*t;
  };
  for(int ell=0;ell<12;ell++)for(auto &[code,pi]:prefixes[ell])
    for(int r:{4,8,12})for(int d:{2,3}) {
      uint64_t beta=phase(pi,ell,r,d);
      for(int h=0;h<4;h++)hist[ell+h].try_emplace(beta%moduli[ell+h],0);
    }
  for(int s=0;s<15;s++)for(U a:band.dumpf) {
    auto it=hist[s].find(uint64_t(a%moduli[s]));if(it!=hist[s].end())++it->second;
  }
  std::ofstream o(argv[2]);need(bool(o),"type output");
  o<<"{\"b\":"<<b<<",\"F\":"<<band.f_size<<",\"P\":"<<band.p_size<<",\"profiles\":[";
  for(int ell=0;ell<12;ell++) {
    if(ell)o<<',';o<<"{\"ell\":"<<ell<<",\"rows\":[";bool first=true;
    for(auto &[key,w]:weights[ell]) {
      auto [code,n2,n3,last,r,d]=key;
      if(!first)o<<',';first=false;
      o<<'['<<code<<','<<n2<<','<<n3<<','<<last<<','<<r<<','<<d<<','<<w<<']';
    }
    o<<"],\"coefficients\":[";first=true;
    for(auto &[code,pi]:prefixes[ell])for(int r:{4,8,12})for(int d:{2,3}) {
      if(!first)o<<',';first=false;uint64_t beta=phase(pi,ell,r,d);
      o<<'['<<code<<','<<r<<','<<d;
      for(int h=0;h<4;h++)o<<','<<hist[ell+h].at(beta%moduli[ell+h]);
      o<<']';
    }
    o<<"]}";
  }
  o<<']';
  if(b==60) {
    o<<",\"histories\":[";bool first=true;
    for(const auto &h:histories) {
      if(!first)o<<',';first=false;o<<'['<<dec(h.p)<<",[";
      for(size_t i=0;i<h.word.size();i++){if(i)o<<',';o<<h.word[i];}o<<"]]";
    }
    o<<']';
  }
  o<<"}\n";
  std::cerr<<"Full type profiles b="<<b<<", F="<<band.f_size<<", P="<<band.p_size<<"\n";
}
