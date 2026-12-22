// For every three-mark unit class, check four differences of short words.
// Offsets have been divided by 3^4 after subtracting a fixed representative.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <vector>
#ifdef NDEBUG
#error Assertions required
#endif
using namespace std;
using Word=uint64_t;

int main(){
    vector<int> offsets[81];
    for(int a=0;a<31;a++)for(int b=a+1;b<31;b++)for(int c=b+1;c<31;c++){
        Word n=(Word(9)<<a)+(Word(3)<<b)+(Word(1)<<c);
        offsets[n%81].push_back(int(n/81));
    }
    constexpr int target=(1<<26)/27+20;
    constexpr int m=4*((target+4096+63)/64);
    vector<Word> f(2*m),g(2*m);
    int worst=0;
    for(int v=0;v<81;v++)if(v%3){
        auto& s=offsets[v];
        assert(!s.empty());
        int base=*min_element(s.begin(),s.end());
        worst=max(worst,base);
        assert(base<=12);
        fill(f.begin(),f.end(),0);
        f[m]=1;
        for(int j=0;j<8;j++){
            g=f;
            for(int r:s){
                int t=r-base;
                if(t<=0||t>=128*m)continue;
                int u=t/64,k=t%64;
                if(j%2==0){
                    for(int i=u;i<2*m;i++)g[i]|=f[i-u]<<k;
                    if(k)for(int i=u+1;i<2*m;i++)g[i]|=f[i-u-1]>>(64-k);
                }else{
                    for(int i=u;i<2*m;i++)g[i-u]|=f[i]>>k;
                    if(k)for(int i=u+1;i<2*m;i++)g[i-u-1]|=f[i]<<(64-k);
                }
            }
            f.swap(g);
        }
        for(int j=64*m-target;j<=64*m+target;j++)assert((f[j/64]>>(j%64))&1);
    }
    printf("covered both signs through %d, maximum anchor quotient %d\n",target,worst);
}
