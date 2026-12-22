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
constexpr I T=1LL<<36, Q=1LL<<52;
#ifdef SHORT_GRID
constexpr int projection=456;
#else
constexpr int projection=600;
#endif
constexpr int M=1450, L=projection+114, C=920;
I a[C+1][M+1];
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

constexpr I B=1000,C1=2190,C2=1107,C3=1099;
constexpr I D2=10000,D3=300000,D4=300000;
I test(int m,I low,I Y,I X1,I X2,I X3){
    // All tested failure fractions are bounded by a/T. Check each
    // denominator tilt against the terminal width and failure cap.
    I a=T-low;
    int r=a*1000<=T&&m>=1664?3:a*100<=T&&m>=1408?2:a*8<=T&&m>=1152?1:0;
    I c1=C1,c2=r==3?406:r==2?457:r==1?601:C2;
    I c3=r==3?396:r==2?445:r==1?588:C3;
    I S=c1+c2+c3, W=c1*X1+c2*X2+c3*X3;
    auto ok=[&](I x){
        H b=H(B)*x*(T-x);
        I err=(min(x,T-x)+65535)/65536;
        H v=b-H(S*x-W+B*err)*(T+r*(T-x));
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

void extend(int left,int right,int endtime,int start){
    assert(start>0&&left>=155);
    // b[i][n] is a success bound at clock 23*i+n-right.
    static I b[1310][M+1];
    int upper=(31*endtime+right-left+22)/23;
    assert(upper<1310&&endtime<=C&&right<=M);
    for(int i=0;i<=upper;i++)fill(b[i]+left,b[i]+right+1,0);
    for(int j=start;j<=endtime;j++)for(int n=left;n<=right;n++)
        b[(31*j+right-n+22)/23][n]=a[j][n];
    for(int i=1;i<=upper;i++)for(int n=left;n<=right;n++){
        auto &v=b[i][n];
        for(int k=0;k<=min(12,n-left);k++)v=max(v,b[i-1][n-k]);
        int d=((n*317+199)/200+21)/23; // duration 23*d+22
        int m=(23*d+22-146+63)/64*64;
        if(n>=left+22&&i>d&&v>0){
            assert(m>=192&&m<=2304&&!curves[m].empty());
            I Y=debit(b[i-d][n-22],D4);
            if(Y>0)v=test(m,v,Y,b[i-1][n-3],debit(b[i-2][n-5],D2),debit(b[i-6][n-8],D3));
        }
    }
    for(int j=start;j<=endtime;j++)for(int n=left;n<=right;n++){
        auto &v=a[j][n];
        v=max(v,b[(31*j+right-n)/23][n]);
    }
}

// As in fast.cpp, the two growth calculations use the same starts.
constexpr int depth=510,ticks=200;
int first=28;
I support[ticks+1][depth+1];

void prepare() {
    int n,i;
    long long p;
    while(true) {
        assert(scanf("%d",&n)==1);
        if(!n)break;
        assert(scanf("%d%lld",&i,&p)==2 && 12<=i && i<=ticks);
        assert(n>=155 && n<=depth && p>0 && p<=T);
        a[i][n]=max<I>(p,a[i][n]);
        first=min(first,i);
    }
    extend(155,depth,ticks,first);
    for(i=first;i<=ticks;i++)for(n=155;n<=depth;n++)
        support[i][n]=a[i][n];
}

void selective(I p) {
    assert(0<p&&p<=1LL<<40);
    for(auto& r:a)fill(begin(r),end(r),0);
    for(int i=first;i<=ticks;i++)for(int n=155;n<=depth;n++)
        a[i][n+projection-41]=(H(p)*support[i][n])>>40;
    extend(L,M,C,first);
}

int main(int argc,char **argv) {
    assert(argc==3);
    readCurves(argv[1]);
    prepare();
    int count;
    assert(scanf("%d",&count)==1 && count>=2);
    const int stride=3,step=2;
    int width=(C-28)/step+1;
    int size=((M-L)/stride+1)*width;
    vector<I> cells(count*size,Q);
    for(int j=1;j<count;j++) {
        long long p;
        assert(scanf("%lld",&p)==1);
        selective(p);
        int t=0;
        for(int n=L;n<=M;n+=stride)
            for(int i=28;i<=C;i+=step) {
                cells[size*j+t]=Q-(a[i][n]<<16);
                assert(0<cells[size*j+t]&&cells[size*j+t]<=Q);
                t++;
            }
        assert(t==size);
    }
    vector<int> used;
    for(int t=0;t<size;t++)if(cells[size*(count-1)+t]<Q/16)used.push_back(t);
    printf("%d %d\n",count,int(used.size()));
    for(int t:used)printf("%d %d\n",L+stride*(t/width),31*(28+step*(t%width)));
    for(int j=0;j<count;j++){
        for(int t:used)printf("%lld ",(long long)cells[size*j+t]);
        puts("");
    }
}
