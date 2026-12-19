// Count visible luma and chroma changes for every decoded picture, including
// changes smaller than a pixel in the geometry. Each input may have padding.
#include <cstdint>
#include <cstdlib>
#include <algorithm>
using U8=const uint8_t;
extern "C" void compare(U8* current,U8* previous,int w,int h,int s,int t,uint64_t* out){
  uint64_t sum=0,ab=0,mod=0,visible=0,bright=0;
  for(int y=0;y<h;y++){
    auto p=current+s*y;
    auto q=previous+t*y;
    int a=0,b=0,c=0,d=0,e=0;
    #pragma omp simd reduction(+:a,b,c,d,e)
    for(int x=0;x<w;x++){
      int val=p[x],dist=std::abs(val-q[x]);
      a+=val;b+=dist;c+=dist!=0;d+=dist>=6;e+=val>=98;
    }
    sum+=a;ab+=b;mod+=c;visible+=d;bright+=e;
  }
  out[0]=sum;out[1]=ab;out[2]=mod;out[3]=visible;out[4]=bright;
}
