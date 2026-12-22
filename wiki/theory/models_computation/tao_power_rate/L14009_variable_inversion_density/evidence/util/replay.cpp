// See sweep.md for the clock recurrence and directed rounding.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <map>
#include <sstream>
#include <string>
#include <vector>
#ifdef __APPLE__
#include <dispatch/dispatch.h>
#endif

#if defined(NDEBUG)
#error Assertions are required
#endif

using namespace std;
using Wide = __int128_t;
using Int = int64_t;
constexpr int U=65536, nMin=2400, N=7564, dc=62, C=2754, L=245;
constexpr int q0=5, duration=186, shortTime=31, num=235, den=20;
constexpr int high=132, first=155, capGap=5;
constexpr int charges=525, preliminary=12911; // .008 and .197 rounded up in units of 1/U

static_assert(dc<=duration && L*dc>2*N);
int dp[C][N+1]={};
// Rounded upper probabilities. A pair (a,e) means a*2^e, with 2^30 <= a < 2^31.
using Word = uint64_t;
struct Mass{
    int a, e;
    bool operator<(Mass w) const {return e<w.e || (e==w.e && a<w.a);}
};
constexpr Int unit=1LL<<52, root=4503551994910841LL;
Int up[U+1],lo[U+1];

void init(){
    Int low=unit, highVal=unit;
    for(int j=0;j<=U;j++){
        lo[j]=low;
        up[j]=highVal;
        low=Wide(low)*root/unit;
        highVal=(Wide(highVal)*(root+1)+unit-1)/unit;
    }
    assert(lo[U]<unit/2 && up[U]>unit/2);
}

Mass prob(int x){
    assert(0<=x && x<=900*U);
    return {int((up[x%U]+(1<<22)-1)>>22),-30-x/U};
}
int units(Mass x){
    assert(x.a>=(1<<30) && abs(x.e)<2000);
    Int y=Int(x.a)<<21;
    int l=0,h=U;
    while(l+1<h){
        int m=(l+h)/2;
        if(lo[m]>=y)l=m;else h=m;
    }
    return l-(x.e+31)*U;
}
struct Mix{
    int len=0;
    int q[23];
    Word a[23];
    void add(int i,Int w){
        if(w==0)return;
        assert(w>0 && len<23 && w<=(1LL<<57));
        q[len]=i;
        a[len]=(w+(1LL<<26)-1)>>26;
        ++len;
    }
    void apply(const Mass* __restrict x,Mass* __restrict y,int l,int u) const{
        for(int n=l;n<=u;n++) {
            const Mass* r=x+n;
            int e=r[-q[0]].e;
            for(int j=1;j<len;j++)e=max(e,r[-q[j]].e);
            Word v=0;
            for(int j=0;j<len;j++){
                Mass z=r[-q[j]];
                int k=min(31,e-z.e);
                v+=a[j]*(((z.a-1)>>k)+1);
            }
            // v is positive, below 2^63 by the sum-of-weights check.
            int shift=33-__builtin_clzll(v);
            assert(shift>=0 && shift<=32);
            Word top=((v-1)>>shift)+1;
            if(top==(1u<<31))top>>=1,++shift;
            y[n]=min(y[n],Mass{int(top),e-30+shift});
        }
    }
};
struct Row{
    int d,h,cap,t,b;
    vector<Mix> policies;
    vector<Int> pending;
    Int& at(int i,int n){return pending[(i%L)*(N+1)+n];}
};
vector<Row> rows;
int endNoise(int n){return ((n-1)*317+199)/200+3;}
int span(int n,int h){return endNoise(n)-(first-h);}
int cost(int n){return (endNoise(n)+shortTime+dc-1)/dc;}
void prepare(const char *path){
    ifstream f(path);
    string s;
    map<array<int,5>,vector<Mix>> groups;
    while(getline(f,s)){
        istringstream input(s);
        int d,h,cap,t,b,scale;
        assert(input>>d>>h>>cap>>t>>b>>scale);
        assert(scale==56 && (h==70||h==81||h==high) && d>h+14 && d>=139 && d<=800);
        assert(0<t&&1000*t<=613*b&&b<=512&&cap>12&&cap<=1000);
        assert(5*t*(d-h)<=2*d*b);
        Mix a{};
        Int w;
        for(int q=0;q<=22;q++){
            assert(input>>w);
            a.add(q,w);
        }
        assert(!(input>>w));
        assert(a.len>0);
        Word total=0;
        for(int j=0;j<a.len;j++)total+=a.a[j];
        assert(total<=(1LL<<32));
        groups[{d,h,cap,t,b}].push_back(a);
    }
    for(auto &it:groups){
        auto [d,h,cap,t,b]=it.first;
        rows.push_back({d,h,cap,t,b,it.second,vector<Int>(L*(N+1))});
    }
    assert(!rows.empty());
    printf("Read %zu policy families.\n",rows.size());
}
void seed(const char *path){
    ifstream f(path);
    int n,c,x;
    while(f>>n>>c>>x){
        int i=(c+dc-1)/dc;
        if(i>=C)continue;
        assert(n>=nMin && x>=0 && c>0);
        for(int j=n;j<=N && c+6*(j-n)<=dc*i;j++)dp[i][j]=max(dp[i][j],x);
    }
    assert(f.eof());
}
void sweep(Row& s,int i,const Mass* input,int lower,int upper){
    int d=s.d,h=s.h,cap=min(900,s.cap-capGap)*U;
    while(upper>=lower && dp[i][upper]>=cap)upper--;
    if(upper<lower)return;
    int maxJ=(span(upper,h)+2*d-2*h-2)/d;
    assert(maxJ<=88);
    // Ignore initial precisions for which some histories could run out of trits.
    lower=max(lower,nMin+22*maxJ);
    if(upper<lower)return;
    assert(cost(upper)<L);
    int start=lower-22*maxJ;
    Mass p[2][N+1];
    Mass *x=p[0],*y=p[1];
    copy(input+start,input+upper+1,x+start);
    for(int j=1;j<=maxJ;j++){
        start+=22;
        fill(y+start,y+upper+1,Mass{1<<30,5000});
        for(const Mix& a:s.policies)a.apply(x,y,start,upper);
        swap(x,y);
        // A phase has j active rows only in the precision interval below.
        int l=max(lower, ((j-2)*d+2*h+first-h)*200/317-6);
        int u=min(upper, (j*d+2*h+first-h)*200/317+6);
        assert(l==lower || span(l-1,h)+d-2*h-1 <= (j-1)*d);
        assert(u==upper || span(u+1,h)+d-2*h-1 >= (j+1)*d);
        for(int n=l;n<=u;n++){
            int weight=d-abs(span(n,h)+d-2*h-1-j*d);
            if(weight<=0||dp[i][n]>=cap)continue;
            Int &dst=s.at(i+cost(n),n);
            Int v=Int(dst)+Int(weight)*units(x[n]);
            assert(abs(v)<(1LL<<50));
            dst=v;
        }
    }
}
void consume(Row& s,int i){
    Int g=Int(s.d-s.h)*s.t,m=Int(s.d)*s.b;
    for(int n=2700;n<=N-q0;n++){
        Int& H=s.at(i,n);
        if(H>0){
            Int level=dp[i-(duration+dc-1)/dc][n];
            Int bonus=max<Int>(0,(6*g-m)*den);
            Int bottom=(m-g)*den+g*num+bonus;
            Wide base=Wide(H-Int(charges)*s.d)*s.b*den-Wide(g)*preliminary*den
                      +Wide(level)*g*num+Wide(dp[i-(shortTime+dc-1)/dc][n])*bonus;
            int J=(span(n,s.h)+2*s.d-2*s.h-2)/s.d;
            for(int gap=capGap;gap<=12;gap++){
                int cap=min(900,s.cap-gap)*U;
                if(cap<=dp[i][n+q0])break;
                Int a=532LL*U*J*s.t, b=1000LL*s.b*(1<<gap);
                Int err=s.cap>=s.d-s.h?0:(a+b-1)/b;
                Wide top=base-Wide(err)*m*den;
                if(top>0){
                    int val=min<Wide>(cap,top/bottom);
                    dp[i][n+q0]=max(dp[i][n+q0],val);
                }
                if(err==0)break;
            }
        }
        H=0;
    }
}
int main(int argc,char**argv){
    assert(argc>=3);
    init();prepare(argv[1]);seed(argv[2]);
    static_assert((C-1)*dc==170686);
    for(int i=1;i<C;i++){
        int clock=i*dc;
        for(int n=nMin;n<=N;n++){
            dp[i][n]=max(dp[i][n],dp[i-1][n]);
            if(n>=nMin+dc/6)dp[i][n]=max(dp[i][n],dp[i-1][n-dc/6]);
        }
        if(clock<33000)continue;
        for(auto& s:rows)consume(s,i);
        if(i==C-1)break;
        // Pruning only skips the offer of some complete sweeps.
        int lower=3100,upper=min(N-q0,3650+max(0,clock-30000)/37);
        while(lower<upper && dp[i][lower]<U)lower++;
        if(lower>=upper)continue;
        Mass input[N+1];
        for(int n=nMin;n<=upper;n++)input[n]=prob(dp[i][n]);
#ifdef __APPLE__
        const Mass* ip=input;
        dispatch_apply(rows.size(),dispatch_get_global_queue(QOS_CLASS_USER_INITIATED,0),
            ^(size_t j){sweep(rows[j],i,ip,lower,upper);});
#else
        for(auto& s:rows)sweep(s,i,input,lower,upper);
#endif
    }
    printf("n=7108 clock=170686 units=%d\n",dp[C-1][7108]);
    assert(dp[C-1][7108]>=48490392);
    return 0;
}
