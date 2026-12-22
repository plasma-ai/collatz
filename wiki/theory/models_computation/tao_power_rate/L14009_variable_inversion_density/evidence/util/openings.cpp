// Lower counts on every incoming residue and prescribed unit modulo 9 or 27.
// An odd inversion consumes one known trit. Take the minimum over its lifts.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <vector>

#ifdef NDEBUG
#error Assertions required
#endif

using namespace std;
#ifdef THREE_TRITS
constexpr int workMod=2187, targetMod=27, slack=11;
#else
constexpr int workMod=243, targetMod=9, slack=13;
#endif
constexpr int limit=339000;
using Counts=array<int,workMod>;

void check(int b,int L,int first,int last,int target){
    int worst=limit;
    for(int a=1;a<targetMod;a++)if(a%3){
        for(int r=first;r<=last;r++){
            vector<Counts> paths(r+1);
            for(int x=a;x<workMod;x+=targetMod)paths[r][x]=1;
            for(int t=b;t>=1;t--){
                // j counts marks strictly before t. Ascending order leaves
                // the entry at j+1 on the previous time layer.
                for(int j=0;j<=r;j++){
                    Counts v{};
                    for(int x=1;x<workMod;x++)if(x%3){
                        int z=2*x%workMod;
                        int c=paths[j][z];
                        if(j<r && 200*(t-L)>=317*(j+1) && z%3==1){
                            int w=(z-1)/3;
                            auto& p=paths[j+1];
                            c+=min({p[w],p[w+workMod/3],p[w+2*workMod/3]});
                        }
                        v[x]=min(c,limit);
                    }
                    paths[j]=v;
                }
            }
            for(int x=1;x<workMod;x++)if(x%3)worst=min(worst,paths[0][x]);
        }
    }
    assert(worst>=target);
    printf("%d positions, slack %d, marks %d through %d, at least %d openings\n",
           b,L,first,last,worst);
}
int main(){
    check(88,slack,1,24,1);
    check(110,slack,1,33,1);
    check(125,slack,1,39,1);
    check(155,slack,1,51,1);
    if(targetMod==9)check(88,11,8,22,339000);
}
