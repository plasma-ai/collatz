// First test: both comparison laws advance at the SAME future clock.
// Floating weights; exact uint64 states with overflow guards. No tail cutoff
// is inferred unless pointwise domination has been obtained.
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <vector>

struct Atom { uint64_t x; double mu, nu; };
uint64_t step(uint64_t x) {
  if (!(x&1)) return x/2;
  if (x>(UINT64_MAX-1)/3) throw std::overflow_error("orbit overflow");
  return (3*x+1)/2;
}
int band(uint64_t x) { return 63-__builtin_clzll(x); }

int main(int argc,char**argv) {
  if(argc!=4) return 2;
  const int K=std::atoi(argv[1]), horizon=std::atoi(argv[2]);
  if(K<1 || K>14 || horizon<0 || horizon>1000) return 2;
  const double q=.25,z=std::pow(3.,q),kappa=(1+z)/std::pow(2.,1+q);
  const double even=std::pow(.5,q),odd=std::pow(1.5,q);
  const double A=.9/std::pow(kappa,K);
  std::vector<std::pair<uint64_t,double>> mu;
  double bw[64]={0}; int maxj=0;
  for(uint64_t E=1ULL<<K;E<(1ULL<<(K+1));++E) {
    uint64_t x=E; int o=0;
    for(int t=0;t<K;++t) {o+=x&1;x=step(x);}
    double w=std::pow(z,o)/std::pow(1+z,K);
    mu.emplace_back(x,w); bw[band(x)]+=w; maxj=std::max(maxj,band(x));
  }
  std::vector<Atom> v; v.reserve((1ULL<<(maxj+1))-1);
  for(uint64_t x=1;x<(1ULL<<(maxj+1));++x)
    v.push_back({x,0,bw[band(x)]/std::pow(2.,band(x))});
  for(auto [x,w]:mu) v.at(x-1).mu+=w;
  v.erase(std::remove_if(v.begin(),v.end(),[](auto a){return a.nu==0;}),v.end());
  std::vector<Atom> next; next.reserve(v.size());
  std::ofstream out(argv[3]);
  if(!out) return 3;
  out<<std::setprecision(17);
  int first=-1, cycle=-1, reset0=-1, reset1=-1;
  double previous=std::numeric_limits<double>::infinity();
  for(int t=0;t<=horizon;++t) {
    double R=0; uint64_t arg=0; long double sm=0,sn=0; size_t outside=0;
    double mx0[64]={0},mx1[64]={0};
    for(const auto a:v) {
      if(a.mu>0 && a.nu<=0) throw std::runtime_error("missing comparison atom");
      double r=a.mu/a.nu;
      if(r>R){R=r;arg=a.x;}
      sm+=a.mu;sn+=a.nu;
      outside+=(a.x>2 && a.mu>0);
      int j=band(a.x);
      mx0[j]=std::max(mx0[j],a.mu);
      mx1[j]=std::max(mx1[j],a.mu-a.nu);
    }
    if(R>previous*(1+1e-12)) throw std::runtime_error("domination ratio increased");
    previous=R;
    if(first<0 && R<=A) first=t;
    if(cycle<0 && outside==0) cycle=t;
    double gamma0=0,gamma1=0;
    for(int j=0;j<64;++j){gamma0+=std::ldexp(mx0[j],j);gamma1+=std::ldexp(mx1[j],j);}
    double cost0=std::pow(kappa,K)*gamma0,cost1=std::pow(kappa,K)*(1+gamma1);
    if(reset0<0 && cost0<=.9) reset0=t;
    if(reset1<0 && cost1<=.9) reset1=t;
    out<<"{\"K\":"<<K<<",\"t\":"<<t<<",\"states\":"<<v.size()
       <<",\"mu_outside_cycle\":"<<outside
       <<",\"A\":"<<A<<",\"pointwise_ratio\":"<<R<<",\"argmax\":"<<arg
       <<",\"reset_cost_A0\":"<<cost0<<",\"reset_cost_A1\":"<<cost1
       <<",\"mass_mu\":"<<double(sm)<<",\"mass_nu\":"<<double(sn)
       <<",\"mass_ratio\":"<<double(sm/sn)<<",\"ff_coefficient\":"
       <<double(std::pow(kappa,K)*sm/sn)<<"}\n";
    if(t%20==0 || t==first || t==horizon || t==reset0 || t==reset1)
      std::cout<<"K="<<K<<" t="<<t<<" states="<<v.size()<<" R="<<R
        <<" A="<<A<<" arg="<<arg<<" outside="<<outside<<" coeff="<<double(std::pow(kappa,K)*sm/sn)
        <<" cost0="<<cost0<<" cost1="<<cost1<<std::endl;
    if(t==horizon || v.size()==2) break;
    // The even and odd image streams are separately sorted. Merge them in
    // linear time, accumulating coincident states without losing either law.
    next.clear(); size_t e=0,o=0;
    auto advance_e=[&](){while(e<v.size() && (v[e].x&1)) ++e;};
    auto advance_o=[&](){while(o<v.size() && !(v[o].x&1)) ++o;};
    advance_e();advance_o();
    while(e<v.size() || o<v.size()) {
      uint64_t ye=e<v.size()?step(v[e].x):UINT64_MAX;
      uint64_t yo=o<v.size()?step(v[o].x):UINT64_MAX;
      Atom a;
      if(ye<yo){a={ye,even*v[e].mu,even*v[e].nu};++e;advance_e();}
      else if(yo<ye){a={yo,odd*v[o].mu,odd*v[o].nu};++o;advance_o();}
      else {a={ye,even*v[e].mu+odd*v[o].mu,even*v[e].nu+odd*v[o].nu};
        ++e;++o;advance_e();advance_o();}
      next.push_back(a);
    }
    v.swap(next);
  }
  std::cout<<"K="<<K<<" first_domination="<<first<<" first_all_mu_cycle="<<cycle
    <<" first_reset_A0="<<reset0<<" first_reset_A1="<<reset1<<std::endl;
}
