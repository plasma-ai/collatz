// Diagnostic Green masses, complete cycle tails and deterministic binary
// deletion resolvent. All orbit states are uint64 with checked overflow.
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <vector>

double a = std::pow(2., -.25), b = std::pow(1.5, .25);
uint64_t step(uint64_t x) {
    if (!(x & 1)) return x / 2;
    if (x > (std::numeric_limits<uint64_t>::max()-1)/3)
        throw std::runtime_error("orbit overflow");
    return (3*x+1)/2;
}
unsigned run(uint64_t x) {
    unsigned n=0; ++x;
    while (!(x&1)) {++n; x/=2;}
    return n;
}
// 0 E0, 1 E2, 2 C, 3 R.
unsigned type(uint64_t x) {
    if (!(x&1)) return x%4 ? 1 : 0;
    unsigned n=run(x); uint64_t v=(x+1)>>n;
    return (((n%2 ? 3 : 1)*(v%4))%4==1) ? 2 : 3;
}
double D(unsigned n) {
    double A=1-a-a*a+(1+a)*b;
    return (1-a)*(std::pow(b,n-1)-1)/(b-1)+A*std::pow(b,n-1);
}
int main(int argc, char** argv) {
    const unsigned L=argc>1 ? std::stoul(argv[1]) : 25;
    const uint64_t lim=uint64_t(1)<<L;
    std::vector<double> g(lim);
    g[1]=(1+b)/(1-a*b);
    uint64_t max_steps=0, max_state=0;
    for(uint64_t x=2;x<lim;++x) {
        uint64_t y=x, t=0; double p=0,w=1;
        do {
            if(++t>100000) throw std::runtime_error("unpaid first descent");
            p+=w; w*=y&1 ? b : a; y=step(y);
            if(y>max_state) max_state=y;
        } while(y>=x);
        g[x]=p+w*g[y];
        if(t>max_steps) max_steps=t;
    }
    std::cout<<std::setprecision(15);
    std::cout<<"K,G,FR,tail5_share,tail10_share,tail20_share,Rtail5_share,Rtail10_share,Rtail20_share,max_g,argmax\n";
    for(unsigned K=9;K<L;++K) {
        uint64_t lo=uint64_t(1)<<K, hi=2*lo, arg=0;
        double sum=0, rs=0, mx=0;
        for(uint64_t x=lo;x<hi;++x) sum+=g[x];
        double mu=sum/lo, sums[3]={}, rss[3]={};
        for(uint64_t x=lo;x<hi;++x) {
            bool residual=type(x)==3;
            if(residual) rs+=g[x];
            if(g[x]>mx) {mx=g[x];arg=x;}
            for(unsigned j=0;j<3;++j) {
                if(g[x]>mu*(5<<j)) {sums[j]+=g[x];if(residual)rss[j]+=g[x];}
            }
        }
        std::cout<<K<<","<<mu<<","<<rs/lo;
        for(double v:sums)std::cout<<","<<v/sum;
        for(double v:rss)std::cout<<","<<v/sum;
        std::cout<<","<<mx<<","<<arg<<"\n";
    }
    std::cerr<<"max descent steps "<<max_steps<<" max checked state "<<max_state<<"\n";
    // A targeted shifted-band coarsening falsification. M>10 is omitted,
    // so values are lower bounds only. Compare full Green values already
    // calculated by exact first descents, at integer and half-integer starts.
    const uint64_t N2min=1024,N2max=131072;
    std::vector<double> totals(N2max-N2min+1);
    std::vector<double> op(lim/2+1);
    for(uint64_t j=0;j<lim/2;++j)op[j+1]=op[j]+g[2*j+1];
    auto ceildiv=[](uint64_t n,uint64_t d){return (n+d-1)/d;};
    for(unsigned M=1;M<=10;++M) {
        uint64_t p3=1;for(unsigned k=0;k<M;++k)p3*=3;
        uint64_t p2=uint64_t(1)<<M, stride=2*p3;
        uint64_t res=(p3*(M%2 ? 1:3)-1)/2;
        uint64_t len=(lim-1-res)/stride+1;
        std::vector<double> cp(len+1);
        for(uint64_t j=0;j<len;++j)cp[j+1]=cp[j]+g[res+stride*j];
        for(uint64_t t=N2min;t<=N2max;++t) {
            uint64_t lo=ceildiv(p3*t-2*p2,4*p2);
            uint64_t hi=ceildiv(p3*t-p2,2*p2);
            uint64_t upper=ceildiv(p3*t,2*p2);
            auto idx=[&](uint64_t z){return z<=res ? uint64_t(0):ceildiv(z-res,stride);};
            double num=cp[idx(hi)]-cp[idx(lo)];
            double den=op[upper/2]-op[lo/2];
            double N=t/2.;
            totals[t-N2min]+=std::pow(b/2,M)*(1+std::pow(2./3,M)/N)*p3*num/den;
        }
    }
    double maximum_sum=0;uint64_t argN=0;
    for(uint64_t t=N2min;t<=N2max;++t)if(totals[t-N2min]>maximum_sum) {
        maximum_sum=totals[t-N2min];argN=t;
    }
    std::cout<<"partial coarsening M<=10: max "<<maximum_sum<<" at N "<<argN/2.
             <<"; starts 512..65536 in steps of 0.5; no omitted-tail upper bound\n";
    auto green=[&](uint64_t x) {
        double p=0,w=1; uint64_t t=0;
        while(x>=lim) {
            if(++t>100000)throw std::runtime_error("unpaid external atom");
            p+=w;w*=x&1 ? b:a;x=step(x);
        }
        return p+w*g[x];
    };
    std::vector<uint64_t> atoms={13,20,27,31,81809,63728127,319804831};
    std::cout<<"atoms: x,g,macro_steps,macro_max,macro_weight_max,deleted_bits,max_deleted_block\n";
    for(uint64_t x:atoms) {
        uint64_t y=x, maximum=x, t=0, bits=0, maxd=0;
        double w=1,p=0,wmax=1;
        while(y!=1) {
            if(++t>100000)throw std::runtime_error("unpaid macro atom");
            unsigned d=0;
            while(type(y)!=3) {
                if(y==0)throw std::runtime_error("zero projection");
                p+=w*(y&1 ? D(run(y)):1.);
                w*=a;y/=2;++d;++bits;
            }
            if(d>maxd)maxd=d;
            if(y==1)break;
            unsigned M=run(y);
            for(unsigned j=0;j<=M;++j) {
                p+=w;w*=y&1 ? b:a;y=step(y);
                if(y>maximum)maximum=y;
                if(w>wmax)wmax=w;
            }
        }
        double actual=green(x), macro=p+w*g[1];
        if(std::abs(actual-macro)>1e-9*actual)throw std::runtime_error("macro Green mismatch");
        std::cout<<x<<","<<actual<<","<<t<<","<<maximum<<","<<wmax<<","<<bits<<","<<maxd<<"\n";
    }
}
