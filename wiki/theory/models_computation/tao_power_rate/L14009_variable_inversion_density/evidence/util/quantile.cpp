// Evaluate each convex maximum and round the resulting failure fraction up.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <vector>

using Word=unsigned long long;
using Wide=__uint128_t;
constexpr Word scale=1ULL<<52;
#ifdef NDEBUG
#error Assertions required
#endif
struct Line { int i, j; Word t; };

int main(){
    int count,mesh;
    assert(scanf("%d%d",&count,&mesh)==2 && count>0 && mesh>0);
    std::vector<std::vector<Word>> cells(mesh,std::vector<Word>(count));
    for(int i=0;i<count;++i)for(auto& h:cells) {
        Word z;
        assert(scanf("%llu",&z)==1 && z<=scale && (i>0 || z==scale));
        h[i]=i ? std::min(z,h[i-1]) : z;
    }
    int q, grids;
    while(scanf("%d%d",&q,&grids)==2){
        std::vector<Word> best(mesh,scale);
        for(int s=0;s<grids;++s) {
            Word t0;
            int n;
            assert(scanf("%llu%d",&t0,&n)==2 && n>0 && t0<scale);
            std::vector<Line> lines(n);
            for(auto &l:lines) {
                assert(scanf("%d%d%llu",&l.i,&l.j,&l.t)==3);
                assert(0<=l.i && l.i<l.j && l.j<count && t0<=l.t && l.t<=scale);
            }
            for(int a=0;a<mesh;++a){
                const auto &h=cells[a];
                Wide w=0;
                for(const auto &l:lines) {
                    Wide y=Wide(l.t-t0)*h[l.i]+Wide(scale-l.t)*h[l.j];
                    w=std::max(w,y);
                    if(w>=(Wide(best[a])<<52))break;
                }
                best[a]=std::min(best[a],t0+Word((w+scale-1)>>52));
            }
        }
        for(int a=0;a<mesh;++a)printf("%d %d %llu\n",q,a,best[a]);
    }
}
