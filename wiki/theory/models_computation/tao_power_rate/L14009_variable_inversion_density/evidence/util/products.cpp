// Uniform moment bounds for inverse paths.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <vector>
#ifdef NDEBUG
#error Enable assertions
#endif
using namespace std;
using I=unsigned long long;
constexpr int M=6561;
constexpr I Q=I(1)<<31;
array<I,6> rows[M];
template<int j,int k,I scale>
void product(I bound){
    constexpr int N=129140163; // 3^17
    vector<I> f(N,Q),g(N),up(N/3);
    for(const auto& a:rows)assert(a[j]+a[k]<=2*Q);
    for(int t=1;t<=160;t++){
        for(int x=0;x<N/3;x++)up[x]=max({f[x],f[x+N/3],f[x+2*N/3]});
        I mx=0;
        bool done=true;
        // Previous maximum <= 3Q/2. Even after adding scale, the sum fits.
        for(int x=1;x<N;x++)if(x%3){
            auto& a=rows[x%M];
            int y=2*x%N;
            g[x]=(a[j]*f[y]+a[k]*up[y/3]+scale-1)/scale;
            mx=max(mx,g[x]);
            done&=g[x]<=f[x];
        }
        assert(mx<=Q*3/2);
        if(done){
            printf("column %d, steps %d, upper numerator %llu, limit %llu\n",k,t,mx,bound);
            fflush(stdout);
            assert(mx<=bound);
            return;
        }
        f.swap(g);
    }
    assert(false);
}
int main(){
    for(auto& a:rows)for(I& x:a)assert(scanf("%llu",&x)==1 && x<=2*Q);
    product<0,1,2165615541>(Q*108/100);
    product<2,3,2058690774>(Q*109/100);
    product<0,4,2154667934>(Q*103/100);
    product<0,5,2140439185>(Q*1016/1000);
}
