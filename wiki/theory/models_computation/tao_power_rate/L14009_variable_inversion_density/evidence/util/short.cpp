// Count assigned openings using lower bounds at finite ternary precision.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <vector>
#ifdef NDEBUG
#error Enable assertions
#endif
using namespace std;
using Count=uint32_t;
constexpr Count cap=1u<<27;
const vector<int> grid{
    0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,20,22,24,26,28,30,32,
    36,40,44,48,52,56,60,64,80,96,128,160,192,256,384,512,768,1024,1536,
    2048,3072,4096,8192,16384,32768,65536
};

void verify(int b,int k,int den,int start,int lower,vector<Count> required){
    const int R=lower+int(required.size())-1;
    int P=1;
    for(int i=0;i<k;i++) P*=3;
    const int L=int(grid.size());
    auto floorIndex=[](int x){return int(upper_bound(grid.begin(),grid.end(),x)-grid.begin())-1;};
    vector<int> skip(L),mark(L);
    for(int i=0;i<L;i++){
        skip[i]=floorIndex(grid[i]*2);
        mark[i]=grid[i]*2<den ? -1 : floorIndex((grid[i]*2-den)/3);
    }
    vector<Count> minimum(R+1,cap);
    vector<Count> source((R+1)*L*P),target=source;
    auto ptr=[&](vector<Count>& table,int j,int i){
        return table.data()+(j*L+i)*P;
    };
    for(int z=1;z<27;z++) if(z%3){
        fill(source.begin(),source.end(),0);
        fill(target.begin(),target.end(),0);
        for(int i=0;i<L;i++)
            for(int t=z;t<P;t+=27) ptr(source,0,i)[t]=1;
        for(int step=1;step<=b;step++){
            for(int r=0;r<=min(R,step);r++) for(int i=0;i<L;i++){
                Count *to=ptr(target,r,i), *sk=ptr(source,r,skip[i]);
                Count *mk=r && mark[i]>=0 ? ptr(source,r-1,mark[i]) : nullptr;
                for(int t=1;t<P;t++) if(t%3){
                    int c=2*t%P;
                    Count val=sk[c];
                    if(mk && c%3==1){
                        int v=(c-1)/3;
                        val+=min({mk[v],mk[v+P/3],mk[v+2*P/3]});
                    }
                    to[t]=min(val,cap);
                }
            }
            source.swap(target);
        }
        for(int r=lower;r<=R;r++) for(int t=1;t<P;t++) if(t%3)
            minimum[r]=min(minimum[r],ptr(source,r,start)[t]);
    }
    assert(grid[start]==start);
    for(int r=lower;r<=R;r++){
        assert(minimum[r]>=required[r-lower]);
        printf("%d %d %u\n",b,r,minimum[r]);
    }
}
int main(){
    verify(57,8,64,9,6,{1668,3605,6477,9793,12690,13975,13223,10489,6772,3570});
}
