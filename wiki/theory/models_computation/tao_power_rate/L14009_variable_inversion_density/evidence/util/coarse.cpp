// Compile with a C++17 compiler supporting 128-bit integers. Leave assertions on.
#include <algorithm>
#include <iterator>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <utility>
#include <vector>
#ifdef NDEBUG
#error Assertions required
#endif
using namespace std;
using I=int64_t;
using H=__int128_t;
constexpr I T=1LL<<36, U=65536, R=4503551994910841LL, Q=1LL<<52;
constexpr int M=1450, L=714, C=920;
I a[C+1][M+1],out[C+1][M+1],lo[U+1];
using Point=pair<I,I>;
vector<Point> curves[2305];
int indexG[2305][4097];

void readCurves(const char* name){
    ifstream f(name); int m; I x,y;
    while(f>>m>>x>>y){
        assert(m>=192&&m<=2304&&0<y&&y<x&&x<T);
        curves[m].emplace_back(x,y);
    }
    assert(f.eof());
    for(int m=192;m<=2304;m+=64){
        auto &r=curves[m];
        if(r.empty())continue;
        r.emplace_back(0,0);r.emplace_back(T,T);
        sort(r.begin(),r.end());
        int j=0;
        for(int i=0;i<=4096;i++){
            while(j+1<int(r.size())&&r[j+1].first<=i*(T/4096))j++;
            indexG[m][i]=j;
        }
    }
    lo[0]=Q;
    for(int j=0;j<U;j++)lo[j+1]=H(lo[j])*R/Q;
}

// Lower bound for T times the gain at input failure fraction 1-x/T.
I gain(int m,I x){
    auto &r=curves[m];int j=indexG[m][x/(T/4096)];
    assert(!r.empty()&&0<x&&x<T);
    while(j+1<int(r.size())&&r[j+1].first<=x)j++;
    auto [u,v]=r[j];auto [A,B]=r[j+1];assert(u<=x&&x<A&&v<=B);
    return x-v-(H(x-u)*(B-v)+A-u-1)/(A-u);
}
I debit(I y,int k){return y-(min(y,T-y)+k-1)/k;}

// The first test can choose either digit at the crossing.
constexpr I C1=2435, C2=1177, C3=1100, B=1000, S=C1+C2+C3;
constexpr I D2=300000,D3=300000,D4=300000; // matched high words
I test(int m,I low,I Y,I W){
    auto ok=[&](I x){
        H b=H(B)*x*(T-x);
        I err=(min(x,T-x)+65535)/65536;
        H v=b-H(S*x-W+B*err)*T;
        return v>0&&v*gain(m,x)>b*(x-Y);
    };
    if(low>=T-1||!ok(low+1))return low;
    I best=low+1, high=min(T,(W+T*B/4)/S+2);
    while(high>best+1){
        I z=(best+high)/2;
        if(ok(z))best=z;else high=z;
    }
    assert(best<T&&ok(best));
    return best;
}

void extend(int left,int right,int endtime,I weight,int start=28){
    assert(start>0&&left>=155);
    for(int i=start;i<=endtime;i++)for(int n=left;n<=min(right,left+12*(i-start));n++){
        auto &v=a[i][n];
        for(int k=0;k<=12;k++)v=max(v,a[i-1][n-k]);
        int d=((n*317+199)/200+21+30)/31;
        int m=(d*31-155+63)/64*64;
        if(n>=left+22&&i>=start+d){
            assert(m>=192&&m<=2304&&!curves[m].empty());
            I Y=debit(a[i-d][n-22],D4);
            I W=C1*a[i-1][n-3]+C2*debit(a[i-2][n-5],D2)
                              +C3*debit(a[i-5][n-8],D3);
            if(v>0&&Y>0)v=test(m,v,Y,W);
        }
        out[i][n]+=v*weight;
    }
}

void layer(I x,I weight){
    assert(0<x&&x<=1LL<<40);
    constexpr int endtime=200,right=510;
    static I support[endtime+1][right+1];
    if(!curves[192].empty()&&!support[28][155]){
        a[28][155]=H(T)*696364753/10000000000LL;
        extend(155,right,endtime,0);
        for(int i=28;i<=endtime;i++)for(int n=155;n<=right;n++)
            support[i][n]=a[i][n];
    }
    for(auto &row:a)fill(begin(row),end(row),0);
    if(support[28][155])for(int i=28;i<=endtime;i++)for(int n=155;n<=right;n++)
        a[i][n+559]=H(support[i][n])*x/(1LL<<40);
    // Input x has denominator 2^40 and the support fraction is >= .0696364753.
    a[28][L]=H(x)*696364753/(16LL*10000000000);
    extend(L,M,C,weight);
}

I deficit(I failures){
    int l=0,h=20*U;
    assert(0<failures&&failures<=Q);
    while(l+1<h){
        int j=(l+h)/2;
        if((lo[j%U]>>(j/U))>=failures)l=j;else h=j;
    }
    return l;
}

#ifndef QUANTILE_GRID
int main(int argc,char**av){
    assert(argc==3);
    readCurves(av[1]);
    ifstream f(av[2]);int q,b;I x;
    while(f>>q>>b){
        assert(2170<=q&&q<=2400&&b>=1&&b<=15);
        for(auto &row:out)fill(begin(row),end(row),0);
        for(int j=0;j<b;j++){
            assert(f>>x);
            layer(x,1LL<<(b-1-j));
        }
        for(int n=L;n<=M;n++){
            I prev=0;
            for(int i=28;i<=C;i++){
                I z=deficit(Q-(out[i][n]<<(16-b)));
                if(z>prev+300||(prev==0&&z>0)){
                    printf("%d %d %lld\n",n+q-600,i*31,(long long)z);
                    prev=z;
                }
            }
        }
    }
    assert(f.eof());
    return 0;
}


#endif
