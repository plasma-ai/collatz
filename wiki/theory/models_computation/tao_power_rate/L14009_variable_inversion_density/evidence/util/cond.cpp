// Conditional minima for all ternary targets at binary widths up to 100.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <vector>
using Word=uint64_t;
using Big=__uint128_t;
using namespace std;
constexpr int T=14,K=22,N=100,E=11,D=8;
constexpr int power3(int n){return n==0?1:3*power3(n-1);}
constexpr Word cap=Word(1)<<61, denominator=Word(1)<<54;
constexpr Big sat=Big(1)<<120;

template<typename A> void add(vector<A>& y,const vector<A>& x,int shift,A bound){
    int size=y.size(), j=shift%size;
    if(size==3*x.size()){
        for(A z:x){ y[j]=min(bound,y[j]+z); j+=3; if(j>=size)j-=size; }
    }else{
        assert(size==x.size());
        const int R=size/3;
        for(int i=0;i<R;i++){
            A z=min(x[i],min(x[i+R],x[i+2*R]));
            y[j]=min(bound,y[j]+z);
            j+=3; if(j>=size)j-=size;
        }
    }
}

vector<Word> project(const vector<Word>& x,int m){
    vector<Word> out(m,cap);
    assert(x.size()%m==0);
    for(int j=0;j<x.size();j+=m)
        for(int i=0;i<m;i++)out[i]=min(out[i],x[j+i]);
    return out;
}
Word choose(int n,int k){
    if(n<k)return 0;
    Big a=1;
    for(int i=1;i<=k;i++)a=a*(n-k+i)/i;
    assert(a<=denominator);
    return Word(a);
}
Word parity(int h,int j){
    if(j==0)return 1;
    Word a=0,b=0;
    for(int i=0;i<h;i++) (i%2?b:a)+=choose(i,j-1);
    return max(a,b);
}
void printBig(Big x){
    if(x>=10) printBig(x/10);
    putchar('0'+x%10);
}
int main(){
    vector<Word> hist[K+1],low[K+1];
    for(int k=0;k<=K;k++)hist[k].resize(power3(k<=T?k+1:E));
    hist[0][0]=1;
    for(int n=1,p=1;n<=N;n++,p=2*p%power3(T+1)){
        for(int k=K;k>0;k--){
            if(k==T+1)add(hist[k],project(hist[k-1],power3(E)),p,cap);
            else add(hist[k],hist[k-1],p,cap);
        }
        for(int k=1;k<=K;k++)low[k]=project(hist[k],power3(min(D,k+1)));
        for(int q=12;q<=K;q++)for(int h: {54,58,64,70,81}){
            int last=h<=58?12:h<=70?11:10;
            int start=max(1,q-last);
            vector<Big> hi[K+1];
            for(int k=start;k<=q;k++){
                Big w=denominator/parity(h,q-k);
                hi[k].reserve(low[k].size());
                for(Word x:low[k])hi[k].push_back(w*x);
            }
            int z=2*p%power3(D);
            for(int b=0;b<h;b++,z=2*z%power3(D))
                for(int k=q;k>start;k--)add(hi[k],hi[k-1],z,sat);
            Big a=sat;
            for(int i=0;i<hi[q].size();i+=3)a=min(a,min(hi[q][i+1],hi[q][i+2]));
            printf("%d %d %d ",n,q,h);printBig(a);puts("");
        }
        fflush(stdout);
    }
}
