// Check the weighted cost of short chains of common-output pairs.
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

constexpr int width=1<<21,target=width/27+20;
constexpr int m=4*((target+4096+63)/64);
vector<Word> temp(2*m);

void add(vector<Word>& f,const vector<int>& s,bool positive){
    temp=f;
    for(int t:s){
        if(t<=0||t>=128*m)continue;
        int u=t/64,k=t%64;
        if(positive){
            for(int i=u;i<2*m;i++)temp[i]|=f[i-u]<<k;
            if(k)for(int i=u+1;i<2*m;i++)temp[i]|=f[i-u-1]>>(64-k);
        }else{
            for(int i=u;i<2*m;i++)temp[i-u]|=f[i]>>k;
            if(k)for(int i=u+1;i<2*m;i++)temp[i-u-1]|=f[i]<<(64-k);
        }
    }
    f.swap(temp);
}

int main(){
    vector<int> offsets[81];
    int baseclass[81],delta[81];
    for(int a=0;a<26;a++)for(int b=a+1;b<26;b++)for(int c=b+1;c<26;c++){
        Word n=(Word(9)<<a)+(Word(3)<<b)+(Word(1)<<c);
        offsets[n%81].push_back(int(n/81));
    }
    for(int v=0;v<81;v++)if(v%3){
        auto& s=offsets[v];
        assert(!s.empty());
        int base=*min_element(s.begin(),s.end());
        baseclass[v]=base; assert(base<=12);
        for(int &t:s)t-=base;
    }
    for(int v=0;v<81;v++)if(v%3)delta[v]=baseclass[(v+27)%81]-baseclass[v]-(v+27)/81;
    Word worst=0;
    for(int v=0;v<81;v++)if(v%3){
        vector<Word> f(2*m);
        f[m]=1;
        add(f,offsets[v],true);
        vector<Word> g(2*m);g[m]=1;
        add(g,offsets[(v+27)%81],true);
        Word cost=0;
        for(int j=1;j<=3;j++){
            auto h=f;
            add(f,offsets[v],false);
            add(f,offsets[v],true);
            add(h,offsets[(v+27)%81],false);
            add(h,offsets[(v+27)%81],true);
            for(int k=0;k<2*m;k++)f[k]|=h[k];

            if(j<=2){
                auto q=g;
                add(g,offsets[v],false);
                add(g,offsets[v],true);
                add(q,offsets[(v+27)%81],false);
                add(q,offsets[(v+27)%81],true);
                for(int k=0;k<2*m;k++)g[k]|=q[k];
                const int lo=m-(target+63)/64;
                const int hi=m+(target+63)/64;
                vector<Word> b(hi-lo);
                for(int r=v%3;r<81;r+=3){
                    fill(b.begin(),b.end(),0);
                    for(int y=0;y<=int(j==1);y++){
                        auto &vec= y ? g : f;
                        for(int t:offsets[(r+27*y)%81]){
                            t+=y*(delta[r]-delta[v]);
                            int a=(t+64)/64-1,k=(t+64)%64;
                            for(int o=lo;o<min(hi,2*m-a);o++)b[o-lo]|=vec[o+a]>>k;
                            if(k)for(int o=lo;o<min(hi,2*m-a-1);o++)b[o-lo]|=vec[o+a+1]<<(64-k);
                        }
                    }
                    for(int i=lo;i<hi;i++){
                        Word x=~b[i-lo];
                        while(x){
                            int k=(i-m)*64+__builtin_ctzll(x);
                            cost+=max(0,width+351-27*abs(k));
                            x&=x-1;
                        }
                    }
                }
            }else{
                for(int k=-target;k<=target;k++){
                    int index=64*m+k;
                    if((f[index/64]>>(index%64))&1)continue;
                    assert(j<3);
                    cost+=27*max(0,width+351-27*abs(k));
                }
            }
        }
        worst=max(worst,cost);

    }
    Word denom=Word(width)*width;
    printf("worst cost 2 + %llu/%llu\n",(unsigned long long)worst,(unsigned long long)denom);
    assert(worst*1000<=190*denom);
}
