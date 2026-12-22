// Arithmetic for the variable inversion sweep. Compile with -O3 -std=c++17.
// See opening.md for 62-step ticks and variance.md for 31-step ticks.
// The latter schedule includes the carry costs in its opening weights.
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

#ifdef NDEBUG
#error Assertions are required
#endif

using namespace std;
using Wide = __int128_t;
using Int = int64_t;
#ifdef VARIANCE
constexpr bool variance=true;
#else
constexpr bool variance=false;
#endif
constexpr int U=65536, N=7490, nMin=variance?200:2400;
constexpr int dc=variance?31:62, C=variance?4430:2470, L=variance?389:194;
constexpr int first=variance?2500:2700, history=variance?7:4;
constexpr int startClock=variance?6000:20000;
constexpr int shortTime=5, den=U;
constexpr int high=132, capGap=2;
// Ceiling, in units of 1/U, of the main error allowance.
int charges(int h){if(variance)return h==70?15:4; return h<=81?14:(h==100?92:332);}
static_assert(L*dc>=12000);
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
    Mass sum(const Mass* r) const{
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
            return Mass{int(top),e-30+shift};
    }
    void apply(const Mass* __restrict x,Mass* __restrict y,int l,int u) const{
        for(int n=l;n<=u;n++)y[n]=min(y[n],sum(x+n));
    }
};
struct Row{
    int d,h,cap,t,b;
    vector<Mix> policies;
    vector<Int> pending;
    Int& at(int i,int n){return pending[(i%L)*(N-first+1)+n-first];}
};
vector<Row> rows;
int endNoise(int n){return ((n-1)*317+199)/200+(variance?15:7);}
int span(int n,int h){return endNoise(n)-((h<=70?(variance?88:100):(h==81?110:(h==100?125:155)))-h);}
int cost(int n){return (endNoise(n)+shortTime+dc-1)/dc;}
void prepare(const char *path){
    ifstream f(path);
    string s;
    map<array<int,5>,vector<Mix>> groups;
    while(getline(f,s)){
        istringstream input(s);
        int d,h,cap,t,b,scale;
        assert(input>>d>>h>>cap>>t>>b>>scale);
        assert(scale==56 && h>=54 && h<=high && d>h+14 && d>=(variance?106:119) && d<=800);
        assert(0<t&&t<b&&b<=512&&cap>capGap&&cap<=1000);
        assert(2*t*(d-h)<=d*b && 100*t<=(variance&&h<=81?80:62)*b);
        assert(h==54 || h==58 || h==64 || h==70 || h==81 || h==100 || h==132);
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
        rows.push_back({d,h,cap,t,b,it.second,vector<Int>(L*(N-first+1))});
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
        assert(n>=nMin && x>=0 && c>0 && x<=900*U);
        for(int j=n;j<=N && c+6*(j-n)<=dc*i;j++)dp[i][j]=max(dp[i][j],x);
    }
    assert(f.eof());
}
void sweep(Row& s,int i,const Mass* input,int lower,int upper){
    int d=s.d,h=s.h,cap=min(900,s.cap-capGap)*U;
    while(upper>=lower && dp[i][upper]>=cap)upper--;
    if(upper<lower)return;
    int maxJ=(span(upper,h)+2*d-2*h-2)/d;
    assert(maxJ<=(variance?114:104) && cost(upper)<L);
    // Ignore initial precisions for which some histories could run out of trits.
    lower=max(lower,nMin+22*maxJ);
    if(upper<lower)return;
    int start=lower-22*maxJ;
    Mass p[2][N+1];
    Mass *x=p[0],*y=p[1];
    copy(input+start,input+upper+1,x+start);
    for(int j=1;j<=maxJ;j++){
        start+=22;
        fill(y+start,y+upper+1,Mass{1<<30,5000});
        for(const Mix& a:s.policies)a.apply(x,y,start,upper);
        swap(x,y);
        int l=max(lower, ((j-2)*d+2*h+(endNoise(1)-span(1,h)))*200/317-(variance?12:6));
        int u=min(upper, (j*d+2*h+(endNoise(1)-span(1,h)))*200/317+6);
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
struct Line{
    Int slope=0, credit=0; // (slope*delta - credit) / den, delta measured in units
    int step=0;
};
struct Window{
    Mix mix;
    int t,b,cap;
};
vector<Window> options[5];
Line cached[5][N+1];
int end_times[]={62,variance?93:105,115,130,160};
int slot(int h){return h<=70?1:(h==81?2:(h==100?3:4));}
void prepare_windows(const char* path){
    ifstream f(path);
    int d,h,K,t,b,scale;
    while(f>>d>>h>>K>>t>>b>>scale){
        int j=0;
        while(j<5 && end_times[j]!=d)++j;
        assert(j<5 && scale==56 && 0<t && t<b && b<=512);
        Window a{{},t,b,K>=d-h?1000:K};
        Int w;
        for(int q=0;q<=22;q++){
            assert(f>>w);
            a.mix.add(q,w);
        }
        assert(a.mix.len);
        Word total=0;
        for(int k=0;k<a.mix.len;k++)total+=a.mix.a[k];
        assert(total<=(1LL<<32));
        options[j].push_back(a);
    }
    assert(f.eof());
    for(auto& x:options)assert(!x.empty());
}
Mass known[history][N+1];
Line window(int i,int n,int j){
    Line& z=cached[j][n];
    if(z.step==i)return z;
    Int best=1LL<<60;
    int B=dp[i-1][n];
    int D=min(900,B/U+3);
    int c=i-(end_times[j]+dc-1)/dc;
    assert(c>0 && i-c<history);
    Int ref=B+1000+B/1000;
    int loss=variance?0:(j==0?4313:247);
    for(const Window& w:options[j]){
        if(w.cap<D)continue;
        Int W=units(w.mix.sum(known[c%history]+n));
        int gap=min(w.cap-D,20);
        Int l=1000LL<<gap;
        Int extra=w.cap==1000?0:(532*U+l-1)/l;
        Int slope=(den*Int(w.b)+w.t-1)/w.t;
        Int credit=slope*(W-loss)-den*extra;
        Int price=ref*slope-credit;
        if(price<best)z={slope,credit,i},best=price;
    }
    assert(z.step==i);
    return z;
}

void consume(Row& s,int i){
    Int g=Int(s.d-s.h)*s.t,m=Int(s.d)*s.b;
    for(int n=first;n<=N;n++){
        Int& H=s.at(i,n);
        if(H>0){
            int B=dp[i-1][n];
            int bound=min(900,B/U+3)*U;
            if(bound<=dp[i][n]||H*s.b<=Int(dp[i][n])*(m-g)) {H=0;continue;}
            Line firstWin=window(i,n,0), lastWin=window(i,n,slot(s.h));
            Int slope=270271+firstWin.slope+lastWin.slope;
            Int bottom=(m-g)*den+g*slope;
            Int credit=270271LL*dp[i-1][n-5]-118LL*den+firstWin.credit+lastWin.credit;
            Wide base=Wide(H-Int(charges(s.h))*s.d)*s.b*den+Wide(g)*credit;
            for(int gap=capGap;gap<=12 && gap<s.cap;gap++){
                int cap=min(bound,(s.cap-gap)*U);
                if(cap<=dp[i][n])break;
                Int sa=U*g*1444,sb=1000*m*(1<<gap);
                Int err=s.cap>=s.d-s.h?0:(sa+sb-1)/sb;
                Wide top=base-Wide(err)*m*den;
                if(top>0){
                    int val=min<Wide>(cap,top/bottom);
                    dp[i][n]=max(dp[i][n],val);
                }
                if(err==0)break;
            }
        }
        H=0;
    }
}
int main(int argc,char**argv){
    assert(argc==4);
    init();prepare_windows(argv[3]);prepare(argv[1]);seed(argv[2]);
    Int best=Int(C)*dc*200000;
    int clockBest=0, nBest=0;
    for(int i=1;i<C;i++){
        int clock=i*dc;
        for(int n=nMin;n<=N;n++){
            dp[i][n]=max(dp[i][n],dp[i-1][n]);
            for(int k=1;k<=(variance?12:26) && n-k>=nMin;k++)dp[i][n]=max(dp[i][n],dp[i-1][n-k]);
        }
        if(clock>=startClock)for(auto& s:rows)consume(s,i);
        for(int n=nMin;n<=N;n++)known[i%history][n]=prob(dp[i][n]);
        if(clock<startClock)continue;
        // Among states meeting the crossing margin, minimize the final cost.
        if(clock>(variance?90000:124000)){
            for(int n=N;n>=5200;n--){
                if(Int(dp[i][n]-(variance?64:74)*U)*40000<=11LL*317*n*U)continue;
                Int price=200000LL*(clock+(variance?67:78)+266)-316992LL*(n-2400)+17435LL*n;
                if(price<best){
                    clockBest=clock;
                    nBest=n;
                    best=price;
                }
                break;
            }
        }
        int lower=2750,upper=min(N,3400+max(0,clock-26000)/30);
        if(variance){
            if(clockBest && clock>clockBest+2000)break;
            if(clock>104000)continue;
            lower=max(first,1700+max(0,clock-14500)/26);
            upper=min(N,3690+max(0,clock-12700)/22);
        }
        while(lower<upper && dp[i][lower]<U/2)lower++;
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
    assert(nBest>=5200);
    printf("n=%d clock=%d units=%d\n",nBest,clockBest,dp[clockBest/dc][nBest]);
    return 0;
}
