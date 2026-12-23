// Arithmetic for the whole-row transfer. Compile with -O3 -std=c++17.
// See six.md and eighteen.md for mathematical inputs and rounding conventions.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <map>
#include <string>
#include <vector>

#ifdef NDEBUG
#error Assertions are required
#endif

using namespace std;
using Wide = __int128_t;
using Int = int64_t;
constexpr int U=65536, nMin=200, N=4500, dc=31, C=1840, L=240;
constexpr int den=U;
static_assert(L*dc>=7200);
int dp[C][N+1]={};
// Rounded upper probabilities. A pair (a,e) means a*2^e, with 2^30 <= a < 2^31.
using Word = uint64_t;
struct Mass{
    int a, e;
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
int lookup[1<<17];
void prepare_log(){
    int l=U;
    for(int j=65536;j<131072;j++){
        while(l>0 && lo[l]<Int(j)*(1LL<<35))--l;
        lookup[j]=l;
    }
}
int units(Mass x){
    assert(x.a>=(1<<30) && abs(x.e)<2000);
    Int y=Int(x.a)<<21;
    int l=lookup[x.a>>14];
    while(l>0 && lo[l]<y)--l;
    return l-(x.e+31)*U;
}
struct Mix{
    int len=0;
    int q[24];
    Word a[24];
    void add(int i,Int w){
        if(w==0)return;
        assert(w>0 && len<24 && w<=(1LL<<57));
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
};
int endNoise(int n){return ((n-1)*317+199)/200+15;}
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
int end_times[]={62,93,115,130,160};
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
Mass known[7][N+1];
Line window(int i,int n,int j){
    Line& z=cached[j][n];
    if(z.step==i)return z;
    Int best=1LL<<60;
    int B=dp[i-1][n];
    int D=min(900,B/U+3);
    int c=i-(end_times[j]+dc-1)/dc;
    assert(c>0 && i-c<=6);
    Int ref=B+1000+B/850;
    for(const Window& w:options[j]){
        if(w.cap<D)continue;
        Int W=units(w.mix.sum(known[c%7]+n));
        int gap=min(w.cap-D,20);
        Int l=1000LL<<gap;
        Int extra=w.cap==1000?0:(532*U+l-1)/l;
        Int slope=(den*Int(w.b)+w.t-1)/w.t;
        Int credit=slope*W-den*extra;
        Int price=ref*slope-credit;
        if(price<best)z={slope,credit,i},best=price;
    }
    assert(z.step==i);
    return z;
}

#ifdef THREE_TRITS
constexpr int deletion=48,level=2344,num=8;
int opening[num]={88,110,125,155,57,57,57,57};
int first[num]={1,1,1,1,6,7,8,9};
int limits[num]={40,56,67,89,900,900,900,900};
int win[num]={1,2,3,4};
#else
constexpr int deletion=40;
constexpr int level=2344,num=5;
int opening[num]={88,110,125,155,88};
int first[num]={1,1,1,1,8};
int limits[num]={40,56,67,89,900};
int win[num]={1,2,3,4,1};
#endif
// A separate delayed table for each discount.
struct Price{
    Mix step;
    int z[L][N+1];
    Price(int w0,int w1){
        step.add(0,Int(w0)<<26);
        step.add(1,Int(w1)<<26);
        assert(w0>0 && w1>0 && w0+w1>=(1<<30) && w0+w1<=(1<<30)+2);
    }
    // Geometric sum along precision. Below level use only X=0.
    void price(int i){
        Mass pair[2];
        pair[0]=prob(0);
        for(int n=level;n<=N;n++){
            pair[1]=known[i%7][n];
            pair[0]=step.sum(pair+1);
            z[i%L][n]=units(pair[0]);
        }
    }
};
map<int,Price*> geom;
struct Row{
    int p,g,a,loss[num];
    Price* table;
};
vector<Row> rows;
void prepare(const char* name){
    ifstream f(name);Row r;int w0,w1;
    while(f>>r.p>>r.g>>r.a>>w0>>w1){
        assert(0<r.p && 0<r.g && r.g<100 && r.a>=0);
        for(int& v:r.loss)assert(f>>v && v>=0);
        if(!geom.count(r.p))geom[r.p]=new Price(w0,w1);
        r.table=geom[r.p];
        rows.push_back(r);
    }
    assert(f.eof()&&!rows.empty());
}
void consume(int i,int n,bool adaptive){
    int T=endNoise(n),delay=(T+5+dc-1)/dc;
    assert(delay<=L && T>155 && T<=7200);
    int O=i-delay;
    if(O<=0)return;
    int bound=min(900,dp[i-1][n]/U+3)*U;
    int& best=dp[i][n];
    if(best>=bound)return;
    if(bound==3*U)return;
    Line a=window(i,n,0);
    Int slope=270271+a.slope;
    Int credit=270271LL*dp[i-1][n-5]-118LL*den+a.credit;
    if(adaptive){
        // Select one of two valid bounds at a trial deficit. The chosen
        // line is then used at the actual deficit, whatever its value.
        Int ref=dp[i-1][n]+1000+dp[i-1][n]/850;
        Int next=3LL*U*dp[i-1][n-7]-4LL*den+a.credit;
        if((3*U+a.slope)*ref-next<slope*ref-credit){
            slope=3*U+a.slope;
            credit=next;
        }
    }
    // P_b <= (slopes[k]*delta - credits[k])/U, in units of 1/U bit.
    int caps[num];Int credits[num],slopes[num];
    for(int k=0;k<num;k++){
        caps[k]=min(bound,limits[k]*U);
        if(caps[k]<=best+deletion)continue;
        Line e=opening[k]==57 ? Line{} : window(i,n,win[k]);
        credits[k]=credit+e.credit;
        slopes[k]=slope+e.slope;
    }
    for(auto& row:rows){
        Int g=row.g;
        auto z=row.table->z[O%L];
        if(100LL*z[n-1]<=(100-g)*best)continue;
        for(int k=0;k<num;k++){
            if(caps[k]<=best+deletion)continue;
            Int H=z[n-first[k]]-row.loss[k]-(Int(row.a)*(T-opening[k])*U+99999999)/100000000;
            Int bottom=(100-g)*U+g*slopes[k];
            Int top=100LL*H*U+g*credits[k];
            if(top<=bottom*(best+deletion))continue;
            // Reserve the deletion allowance even on uncapped rows.
            int v=min<Int>(caps[k],top/bottom)-deletion;
            if(v>best)best=v;
        }
    }
}
int main(int argc,char**argv){
#ifdef THREE_TRITS
    assert(argc==4 || argc==5);
#else
    assert(argc==4);
#endif
    bool adaptive=argc==5;
    init();prepare_log();prepare_windows(argv[3]);prepare(argv[1]);seed(argv[2]);
    Int best=Int(C)*dc*200000;
    int clockBest=0, nBest=0;
    for(int i=1;i<C;i++){
        int clock=i*dc;
        for(int n=nMin;n<=N;n++){
            dp[i][n]=max(dp[i][n],dp[i-1][n]);
            for(int k=1;k<=12 && n-k>=nMin;k++)dp[i][n]=max(dp[i][n],dp[i-1][n-k]);
        }
        if(clock>=6000)for(int n=2500;n<=N;n++)consume(i,n,adaptive);
        for(int n=nMin;n<=N;n++)known[i%7][n]=prob(dp[i][n]);
        if(adaptive && clock==22258){
            ifstream cells(argv[4]);
            int q,d,r,count=0;
            while(cells>>q>>d>>r){
                assert(q>=2958 && q<=3271 && d>=21731 && d<=clock && d%dc==0);
                assert(dp[d/dc][q]==r);
                ++count;
            }
            assert(cells.eof() && count==165);
            printf("Matched all %d continuation cells.\n",count);
            return 0;
        }
        if(clock>25000){
            for(int n=N;n>=3000;n--){
                if(Int(dp[i][n]-62*U)*40000<=11LL*317*n*U)continue;
                Int price=200000LL*(clock+65+266)-316992LL*(n-2400)+17435LL*n;
                if(price<best)clockBest=clock,nBest=n,best=price;
                break;
            }
        }
        if(clockBest && clock>clockBest+2000)break;
        for(auto& kv:geom)kv.second->price(i);
    }
    assert(nBest>=3000);
    printf("n=%d clock=%d units=%d\n",nBest,clockBest,dp[clockBest/dc][nBest]);
}
