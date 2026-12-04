// Reuse the exact generator and retain values only in memory.
#define main aggregate_main
#include "aggregate.cpp"
#undef main
#include <unordered_map>

int main(int argc,char**argv) {
  need(argc==3,"usage: completion_profiles band output");
  int b=std::stoi(argv[1]);need(b==60 || b==91,"profile scope is bands 60 and 91");Band band(b,true);
  band.future(0,0,0,0,0,0);band.past(0,0,0,0,1,0,0,0);
  need(band.dumpf.size()==band.f_size&&band.dumpp.size()==band.p_size,"complete literal arrays");
  std::sort(band.dumpf.begin(),band.dumpf.end());
  std::sort(band.dumpp.begin(),band.dumpp.end());
  need(std::adjacent_find(band.dumpf.begin(),band.dumpf.end())==band.dumpf.end(),"future integer ownership");
  need(std::adjacent_find(band.dumpp.begin(),band.dumpp.end())==band.dumpp.end(),"past integer ownership");
  std::array<uint64_t,15> moduli;
  std::array<std::unordered_map<uint64_t,uint32_t>,15> hist;
  moduli[0]=16;for(int i=1;i<15;i++)moduli[i]=3*moduli[i-1];
  for(int ell=0;ell<15;ell++) {
    auto &h=hist[ell];uint64_t m=moduli[ell];
    for(U p:band.dumpp)h.try_emplace(uint64_t(p%m),0);
    for(U a:band.dumpf){auto i=h.find(uint64_t(a%m));if(i!=h.end())++i->second;}
  }
  std::ofstream o(argv[2]);need(bool(o),"profile output");
  o<<"{\"b\":"<<b<<",\"F\":"<<band.f_size<<",\"P\":"<<band.p_size<<",\"profiles\":[";
  for(int ell=0;ell<12;ell++) {
    std::map<uint64_t,Counts> groups;
    using PhaseWeight=std::pair<uint64_t,uint64_t>;
    std::map<std::pair<uint64_t,int>,PhaseWeight> w0,w9;
    std::map<std::tuple<uint64_t,int,int>,PhaseWeight> w27;
    auto add=[](auto &weights, auto key, uint64_t phase) {
      auto [it,inserted]=weights.try_emplace(key,PhaseWeight{phase,0});
      need(inserted||it->second.first==phase,"single exact phase in completion class");
      ++it->second.second;
    };
    for(U p:band.dumpp) {
      U z=p;int k=0;uint64_t prefix=1;
      while(k<ell) {
        int d=(2*z-1)%27==0?3:2;
        need((2*z-1)%band.pow3[d]==0,"prefix divisibility");
        z=(U(1)<<d)*((2*z-1)/band.pow3[d]);
        need(z>=4,"prefix positivity");k+=d;prefix=2*prefix+d-2;
      }
      need(band.k_target-k>2,"two-digit tail margin for factorization test");
      need(z%9==5,"next past block fixes two ternary digits");
      need(z%27==14||z%27==23,"continuable canonical tail has two third-digit states");
      int r=int(p%16),nd=(2*z-1)%27==0?3:2;
      add(w0,std::make_pair(prefix,r),uint64_t(p%moduli[ell]));
      add(w9,std::make_pair(prefix,r),uint64_t(p%moduli[ell+2]));
      add(w27,std::make_tuple(prefix,r,nd),uint64_t(p%moduli[ell+3]));
      for(int h=0;h<4;h++)groups[prefix][h]+=hist[ell+h].at(uint64_t(p%moduli[ell+h]));
    }
    std::map<uint64_t,Counts> fact;
    for(auto &[key,pr]:w0)fact[key.first][0]+=pr.second*hist[ell].at(pr.first);
    for(auto &[key,pr]:w9)fact[key.first][2]+=pr.second*hist[ell+2].at(pr.first);
    for(auto &[key,pr]:w27)fact[std::get<0>(key)][3]+=pr.second*hist[ell+3].at(pr.first);
    for(auto &[prefix,c]:groups)for(int h:{0,2,3})need(c[h]==fact[prefix][h],"complete prefix factorization");
    if(ell)o<<',';o<<"{\"ell\":"<<ell<<",\"groups\":[";bool first=true;
    for(auto &[prefix,c]:groups)if(c[0]) {
      if(!first)o<<',';first=false;o<<'['<<prefix<<",[";
      for(int h=0;h<4;h++){if(h)o<<',';o<<c[h];}o<<"]]";
    }
    o<<"],\"phase_cells_9\":"<<w9.size()<<",\"phase_cells_27\":"<<w27.size()<<",\"factorization_checked\":true,\"phase_rows\":[";
    bool first_phase=true;
    for(auto &[key,pr]:w27) {
      if(!first_phase)o<<',';first_phase=false;
      auto [prefix,r,d]=key;o<<'['<<prefix<<','<<r<<','<<d<<','<<pr.second;
      for(int h=0;h<4;h++)o<<','<<hist[ell+h].at(pr.first%moduli[ell+h]);
      o<<']';
    }
    o<<"]}";
  }
  o<<"]}\n";
  std::cerr<<"Complete prefix profiles b="<<b<<", F="<<band.f_size<<", P="<<band.p_size<<"\n";
}
