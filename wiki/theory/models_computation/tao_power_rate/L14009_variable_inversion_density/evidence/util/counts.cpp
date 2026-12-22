#include <cstdio>
#include <algorithm>
#include <vector>
#include <cstdint>
#include <cassert>
using Word=uint64_t;
using namespace std;
constexpr int K=12,W=112;
int main(){
    vector<Word> hist[K+1];
    for(int k=0,M=3;k<=K;k++,M*=3)hist[k].resize(M);
    hist[0][0]=1;
    for(int m=1, p=1;m<=W;m++,p=2*p%hist[K].size()){
        printf("%d",m);
        for(int k=K;k>=1;k--){
            auto &v=hist[k];int M=v.size(),j=p%M;
            for(auto x:hist[k-1]){
                v[j]+=x;
                j+=3;if(j>=M)j-=M;
            }
            Word low=~Word(0);
            for(int a=0;a<M;a+=3){
                assert(v[a]==0);
                low=min(low,min(v[a+1],v[a+2]));
            }
            printf(" %llu",(unsigned long long)low);
        }
        puts("");
    }
}
