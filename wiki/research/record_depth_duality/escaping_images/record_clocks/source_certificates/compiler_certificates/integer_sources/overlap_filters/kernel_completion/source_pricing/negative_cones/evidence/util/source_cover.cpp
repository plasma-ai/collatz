// Exact source-box countertest, signed 128-bit arithmetic throughout.
// No word or original source is replaced during a continuation.
#include <algorithm>
#include <stdexcept>
#include <cstdint>
#include <iostream>
#include <string>
#include <vector>
using I = __int128_t;
void require(bool ok) { if (!ok) throw std::runtime_error("source-cover obligation failed"); }
std::string dec(I x) {
    bool neg=x<0;
    if (neg) x=-x;
    std::string s;
    do {s.push_back(char('0'+x%10));x/=10;} while(x);
    if(neg)s.push_back('-');
    std::reverse(s.begin(),s.end());return s;
}
I powi(I a,int n) {I z=1;while(n--)z*=a;return z;}
struct Search {
    int k,N;
    I bound;
    std::uint64_t nodes=0,frontiers=0;
    bool counter=false;
    std::vector<std::pair<I,I>> survivors;
    explicit Search(int order):k(order),N(2*k+1),
       bound((powi(8,k+1)*(powi(2,k)-9)-1)/9) {}
    void check(I root,I endpoint,int depth) {
        if(!root)return;
        I g=endpoint;
        for(int j=depth;j<N;++j) {
            int digit=int((-g)%8);if(digit<0)digit+=8;
            if(digit>1)return;
            g=(9*g+digit)/8;
        }
        std::vector<I> f;
        g=root;
        for(int j=0;j<N;++j) {
            int digit=int((-g)%8);if(digit<0)digit+=8;
            require(digit<=1);
            I ng=(9*g+digit)/8;
            f.push_back(ng-g);g=ng;
        }
        for(int j=0;j<k;++j)
            for(int i=0;i<N-j-1;++i)f[i]=f[i+1]-f[i];
        survivors.push_back({root,f[0]});
        if(f[0]<0)counter=true;
    }
    void visit(int depth,I root,I endpoint,I q8,I p9) {
        ++nodes;
        require(root>=0 && root<q8 && root<=bound);
        if(q8>bound || depth==N) {
            ++frontiers;
            check(root,endpoint,depth);
            return;
        }
        for(int e=0;e<2;++e) {
            int u=int((-endpoint-e)%8);if(u<0)u+=8;
            I nr=root+q8*u;
            if(nr>bound)continue;
            I numerator=9*endpoint+e+9*p9*u;
            require(numerator%8==0);
            visit(depth+1,nr,numerator/8,q8*8,p9*9);
        }
    }
    void print() {
        std::cout<<"{\"k\":"<<k<<",\"N\":"<<N
          <<",\"bound\":\""<<dec(bound)<<"\",\"nodes\":"<<nodes
          <<",\"frontiers\":"<<frontiers<<",\"survivors\":[";
        bool first=true;
        for(auto [g,v]:survivors) {
            if(!first)std::cout<<",";first=false;
            std::cout<<"{\"g\":\""<<dec(g)<<"\",\"difference\":\""<<dec(v)<<"\"}";
        }
        std::cout<<"],\"counterexample\":"<<(counter?"true":"false")<<"}\n"<<std::flush;
    }
};
int main(int argc,char**argv) {
    int lo=argc>1?std::stoi(argv[1]):4;
    int hi=argc>2?std::stoi(argv[2]):20;
    require(4<=lo && lo<=hi && hi<=22); // provably below signed-128 overflow
    for(int k=lo;k<=hi;++k) {
        Search s(k);s.visit(0,0,0,1,1);s.print();
        if(s.counter)break;
    }
}
