#include <algorithm>
#include <stdexcept>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>

// Exact source multiplicities for the first M parities after a whole band
// crosses its K-bit horizon. No future beyond K+M is represented or inferred.
struct State { uint64_t key, count; };
int main(int argc, char **argv) {
    if (argc != 4) return 2;
    const int K=std::atoi(argv[1]), M=std::atoi(argv[2]);
    if (K<1 || K>36 || M<1 || M>12) return 2;
    const int B=K+M;
    const uint64_t fullmask=(uint64_t(1)<<B)-1;
    uint64_t p3[38]={1};
    for (int j=1;j<=37;j++) p3[j]=3*p3[j-1];
    std::vector<State> a={{0,1}};
    size_t peak=1;
    for(int j=0;j<K;j++) {
        const uint64_t mask=(uint64_t(1)<<(B-j-1))-1;
        std::vector<State> b;
        b.reserve(2*a.size());
        for(const auto &s:a) {
            const int o=s.key>>B;
            const uint64_t r=s.key&fullmask;
            const uint64_t even=(r&1)?r+p3[o]:r;
            const uint64_t odd=(r&1)?r:r+p3[o];
            b.push_back({(uint64_t(o)<<B)|((even/2)&mask),s.count});
            b.push_back({(uint64_t(o+1)<<B)|(((3*odd+1)/2)&mask),s.count});
        }
        std::sort(b.begin(),b.end(),[](const State &x,const State &y){return x.key<y.key;});
        size_t n=0;
        for(size_t i=0;i<b.size();i++) {
            if(n && b[n-1].key==b[i].key) b[n-1].count+=b[i].count;
            else b[n++]=b[i];
        }
        b.resize(n);
        a.swap(b);
        uint64_t mass=0;
        for(const auto &s:a) mass+=s.count;
        if(mass!=(uint64_t(1)<<(j+1))) throw std::runtime_error("lost source multiplicity");
        peak=std::max(peak,a.size());
        std::fprintf(stderr,"K=%d M=%d level=%d states=%zu mass=%llu\n",K,M,j+1,a.size(),(unsigned long long)mass);
    }
    uint64_t hist[13][49]={};
    const uint64_t mask=(uint64_t(1)<<M)-1;
    for(const auto &s:a) {
        int o=s.key>>B, ot=o;
        uint64_t r=((s.key&fullmask)+p3[o])&mask;
        hist[0][ot]+=s.count;
        for(int t=1;t<=M;t++) {
            if(r&1) {r=(3*r+1)/2;ot++;} else r/=2;
            hist[t][ot]+=s.count;
        }
    }
    if(K<=15) {
        uint64_t direct[13][49]={};
        for(uint64_t E=uint64_t(1)<<K;E<(uint64_t(1)<<(K+1));E++) {
            uint64_t x=E; int o=0;
            for(int t=0;t<=K+M;t++) {
                if(t>=K) direct[t-K][o]++;
                if(x&1) {x=(3*x+1)/2;o++;} else x/=2;
            }
        }
        for(int t=0;t<=M;t++) for(int o=0;o<=K+M;o++) if(hist[t][o]!=direct[t][o]) throw std::runtime_error("direct histogram mismatch");
    }
    FILE *out=std::fopen(argv[3],"w");
    if(!out) return 3;
    std::fprintf(out,"{\"K\":%d,\"M\":%d,\"peak_states\":%zu,\"hist\":[",K,M,peak);
    for(int t=0;t<=M;t++) {
        std::fprintf(out,"%s[",t?",":"");
        for(int o=0;o<=K+M;o++) std::fprintf(out,"%s%llu",o?",":"",(unsigned long long)hist[t][o]);
        std::fprintf(out,"]");
    }
    std::fprintf(out,"]}\n");
    std::fclose(out);
    for(double q:{0.25,0.49,0.75}) {
        long double z=std::pow(3.0L,q), maxr=0; int at=0;
        for(int t=1;t<=M;t++) {
            long double sum=0;
            for(int o=0;o<=K+M;o++) sum+=hist[t][o]*std::pow(z,o);
            const long double ratio=std::ldexp(sum,t)/std::pow(1+z,K+t);
            if(ratio>maxr) {maxr=ratio;at=t;}
        }
        std::printf("K=%d M=%d q=%.2f max_window_ratio=%.15Lg at=%d peak=%zu\n",K,M,q,maxr,at,peak);
    }
}
