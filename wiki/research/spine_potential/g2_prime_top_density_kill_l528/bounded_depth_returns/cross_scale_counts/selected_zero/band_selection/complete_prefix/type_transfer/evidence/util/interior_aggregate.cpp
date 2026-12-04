// Exact complete cylinders, canonical past ownership, and signed family counts.
// Scope: b <= 91, arithmetic fits unsigned __int128. One thread, no sampling.
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <stdexcept>
#include <string>
#include <tuple>
#include <vector>
using U = unsigned __int128;
using Counts = std::array<uint64_t,4>;
using FT = std::tuple<int,int,int>;
using PT = std::tuple<int,int,int>;
const int MODS[4] = {11664,34992,104976,314928};
void need(bool p, const char *s) { if (!p) throw std::runtime_error(s); }
std::string dec(U x) { if (!x) return "0"; std::string s; while(x) {s += char('0'+x%10);x/=10;} std::reverse(s.begin(),s.end());return s; }
int val(U x) { need(x>0,"zero valuation"); int v=0;while(!(x&1)){++v;x>>=1;}return v; }
int invsmall(int x,int m) {for(int i=1;i<m;i++) if(x*i%m==1)return i;throw std::runtime_error("inverse");}
int powmod(int a,int n,int m){int r=1;while(n--){r=r*a%m;}return r;}
struct Future {
  FT tag;
  std::array<std::vector<uint32_t>,4> hist;
  std::array<uint64_t,3> sizes{};
  explicit Future(FT t):tag(t) {for(int h=0;h<4;h++) hist[h].resize(MODS[h]);}
};
struct Past {
  PT tag;
  std::array<uint64_t,3> sizes{};
  // cell[future tag][current residue index][refinement]
  std::vector<std::array<Counts,3>> cell;
  Past(PT t,size_t nf):tag(t),cell(nf){}
};
struct Band {
  int b,target,k_target,native_ftwo,native_fthree,native_pref,native_ptwo,native_pthree,native_r;
  U lo,hi,pow3[100];
  std::vector<Future> fs;
  std::vector<Past> ps;
  std::map<FT,size_t> fi;
  std::map<PT,size_t> pi;
  uint64_t f_nodes=0,p_nodes=0,f_size=0,p_size=0,p_raw=0,p_dup=0;
  uint64_t original_future=0, rejected_past_boundary=0;
  Counts edges{}, native_all{},native_fixed{},native_term_all{},native_term_fixed{};
  Counts native_canonical{};
  std::array<uint64_t,3> native_p_sizes{},native_p_canonical_sizes{};
  std::vector<U> dumpf,dumpp;
  bool dump;
  Band(int band,bool d):b(band),target(b+1),lo(U(1)<<b),hi(U(1)<<(b+1)),dump(d){
    need(b>=6 && b<=91,"scope b=6..91");pow3[0]=1;
    for(int i=1;i<80;i++)pow3[i]=3*pow3[i-1];
    k_target=0;while(pow3[k_target]<=hi)++k_target;
    if(b==60){native_ftwo=14;native_fthree=5;native_pref=7;native_ptwo=8;native_pthree=6;native_r=8;}
    else if(b==91){native_ftwo=8;native_fthree=17;native_pref=10;native_ptwo=11;native_pthree=10;native_r=12;}
    else {native_ftwo=native_fthree=native_pref=native_ptwo=native_pthree=native_r=-1;}
  }
  void future(int L,int O,U R,U A,int twos,int threes) {
    ++f_nodes;
    if(R>=hi)return;
    // 2^L A = 3^O R + E; the lift R+2^L t has endpoint A+3^O t.
    if(L>=target) {
      if(R<lo || (A%16!=4 && A%16!=8 && A%16!=12))return;
      ++original_future;
      if(16*R < 17*lo || 16*R > 31*lo)return;
      int eta=val(A),r=int(R%16)/4-1;
      need(r>=0&&r<3,"future current guard");
      FT tag{twos,threes,eta};
      if(!fi.count(tag)){fi[tag]=fs.size();fs.emplace_back(tag);}
      auto &f=fs[fi[tag]]; ++f.sizes[r]; ++f_size;
      for(int h=0;h<4;h++)++f.hist[h][size_t(R%MODS[h])];
      if(dump)dumpf.push_back(R);
      return;
    }
    for(int d:{2,3}) {
      int m=1<<(d+1);
      int t=((int(1<<d)-int(A%m)+m)*invsmall(int(pow3[O]%m),m))%m;
      U nr=R+(U(t)<<L);
      if(nr>=hi)continue;
      U z=A+pow3[O]*t;
      need(z%(U(1)<<(d+1))==(U(1)<<d),"future lift depth");
      U na=(pow3[d]*z+(U(1)<<d))>>(d+1);
      future(L+d+1,O+d,nr,na,twos+(d==2),threes+(d==3));
    }
  }
  void past(int J,int K,U R,U H,int prefix,int t2,int t3,int last,U carry=0) {
    ++p_nodes;
    if(R>=hi)return;
    // 3^K H = 2^J R - C; lift R+3^K t has oldest value H+2^J t.
    if(K>=k_target) {
      if(R<lo || (R%16!=4 && R%16!=8 && R%16!=12) || H<4)return;
      int ri=int(R%16)/4-1;
      ++p_raw;
      bool canonical=last!=2 || H%3!=0;
      bool native=prefix==native_pref && t2==native_ptwo && t3==native_pthree;
      if(native) {
        ++native_p_sizes[ri];
        if(canonical)++native_p_canonical_sizes[ri];
        for(auto &f:fs)if(std::get<0>(f.tag)==native_ftwo&&std::get<1>(f.tag)==native_fthree) {
          for(int h=0;h<4;h++) {
            uint64_t c=f.hist[h][size_t(R%MODS[h])];
            native_all[h]+=c;
            if(canonical)native_canonical[h]+=c;
            if(int(R%16)==native_r)native_fixed[h]+=c;
            if(std::get<2>(f.tag)==2) {
              native_term_all[h]+=c;
              if(int(R%16)==native_r)native_term_fixed[h]+=c;
            }
          }
        }
      }
      if(!canonical){++p_dup;return;}
      int n2=3*J-4*K,n3=3*K-2*J;
      auto deposit=[&](bool reverse) {
        U C=0;int cost=0;
        for(int pass=0;pass<2;pass++) {
          int d=(pass==0)!=(reverse)?2:3;
          int number=d==2?n2:n3;
          for(int i=0;i<number;i++){C=(C<<(d+1))+(U(1)<<d)*pow3[cost];cost+=d;}
        }
        return C;
      };
      U low=deposit(false), high=deposit(true), binary=U(1)<<J;
      need(low<=carry && carry<=high,"word-order deposit extrema");
      U lower_loss=(carry-low+binary-1)/binary;
      U upper_loss=(high-carry)/binary;
      if(R-lo<lower_loss || hi-R<=upper_loss) {
        ++rejected_past_boundary;
        need(16*R<17*lo || 16*R>31*lo,"no interior past is lost");
        return;
      }
      ++p_size;if(dump)dumpp.push_back(R);
      PT tag{prefix,t2,t3};
      if(!pi.count(tag)){pi[tag]=ps.size();ps.emplace_back(tag,fs.size());}
      auto &p=ps[pi[tag]];++p.sizes[ri];
      for(size_t f=0;f<fs.size();f++)for(int h=0;h<4;h++) {
        uint64_t c=fs[f].hist[h][size_t(R%MODS[h])];
        p.cell[f][ri][h]+=c; edges[h]+=c;
      }
      return;
    }
    for(int d:{2,3}) {
      int m=d==2?9:27;
      int rhs=(1-2*int(H%m))%m;if(rhs<0)rhs+=m;
      int t=rhs*invsmall(powmod(2,J+1,m),m)%m;
      U nr=R+pow3[K]*t;if(nr>=hi)continue;
      U z=H+(U(t)<<J);
      need((2*z-1)%m==0,"past lift congruence");
      U nh=((z<<(d+1))-(U(1)<<d))/m;
      int np=prefix,n2=t2,n3=t3;
      if(K<6)np=2*prefix+(d-2);else{n2+=(d==2);n3+=(d==3);}
      past(J+d+1,K+d,nr,nh,np,n2,n3,d,(carry<<(d+1))+(U(1)<<d)*pow3[K]);
    }
  }
  void output(std::ostream &o) {
    auto counts=[&](const auto &v){o<<'[';bool first=true;for(auto x:v){if(!first)o<<',';o<<x;first=false;}o<<']';};
    o<<"{\"b\":"<<b<<",\"future_size\":"<<f_size<<",\"past_size\":"<<p_size<<",\"past_raw\":"<<p_raw<<",\"past_terminal_twins\":"<<p_dup<<",\"future_nodes\":"<<f_nodes<<",\"past_nodes\":"<<p_nodes<<",\"edges\":";counts(edges);
    o<<",\"native\":{\"all\":";counts(native_all);o<<",\"fixed_current\":";counts(native_fixed);o<<",\"terminal_two_all\":";counts(native_term_all);o<<",\"terminal_two_fixed\":";counts(native_term_fixed);o<<",\"canonical_only\":";counts(native_canonical);o<<",\"past_sizes\":";counts(native_p_sizes);o<<",\"canonical_past_sizes\":";counts(native_p_canonical_sizes);o<<"}";
    o<<",\"future_families\":[";for(size_t i=0;i<fs.size();i++){if(i)o<<',';auto[a,c,e]=fs[i].tag;o<<"{\"tag\":["<<a<<','<<c<<','<<e<<"],\"sizes\":";counts(fs[i].sizes);o<<'}';}o<<']';
    o<<",\"past_families\":[";for(size_t i=0;i<ps.size();i++){if(i)o<<',';auto[p,a,c]=ps[i].tag;o<<"{\"tag\":["<<p<<','<<a<<','<<c<<"],\"sizes\":";counts(ps[i].sizes);o<<'}';}o<<']';
    o<<",\"cells\":[";bool first=true;for(size_t p=0;p<ps.size();p++)for(size_t f=0;f<fs.size();f++)for(int r=0;r<3;r++)if(ps[p].cell[f][r][0]){if(!first)o<<',';first=false;o<<'['<<f<<','<<p<<','<<4*(r+1)<<',';counts(ps[p].cell[f][r]);o<<']';}o<<']';
    if(dump){o<<",\"F\":[";std::sort(dumpf.begin(),dumpf.end());for(size_t i=0;i<dumpf.size();i++){if(i)o<<',';o<<dec(dumpf[i]);}o<<"],\"P\":[";std::sort(dumpp.begin(),dumpp.end());for(size_t i=0;i<dumpp.size();i++){if(i)o<<',';o<<dec(dumpp[i]);}o<<']';}
    o<<"}\n";
  }
};
int main(int argc,char**argv) {
  need(argc>=3,"usage: aggregate band output [dump]");int b=std::stoi(argv[1]);
  Band band(b,argc>3);band.future(0,0,0,0,0,0);
  std::cerr<<"band "<<b<<": future "<<band.f_size<<" across "<<band.fs.size()<<" endpoint families\n";
  band.past(0,0,0,0,1,0,0,0);
  std::ofstream o(argv[2]);need(bool(o),"output file");band.output(o);
  std::cerr<<"interior original F "<<band.original_future<<", dropped past boundary "<<band.rejected_past_boundary<<"\n";
  std::cerr<<"band "<<b<<": past "<<band.p_size<<", terminal twins "<<band.p_dup<<", edges ";for(auto e:band.edges)std::cerr<<e<<' ';std::cerr<<'\n';
  return 0;
}
