// Convert packed RGBX scanlines to limited-range BT.601 YUV420P.
// The renderer owns the row pointers and FFmpeg owns the destination.
#include <cstdint>
using byte=unsigned char;
extern "C" void yuv(byte** rgb,byte* Y, byte* U,byte* V, int sy,int sc,int w,int h){
 for(int y=0;y<h;y+=2) {
  const byte * __restrict a=rgb[y],* __restrict b=rgb[y+1];
  byte * __restrict l=Y+y*sy,* __restrict m=l+sy,* __restrict u=U+(y/2)*sc,* __restrict v=V+(y/2)*sc;
  #pragma omp simd
  for(int i=0;i<w;i++) {
   l[i]=16+((66*a[4*i]+129*a[4*i+1]+25*a[4*i+2]+128)>>8);
   m[i]=16+((66*b[4*i]+129*b[4*i+1]+25*b[4*i+2]+128)>>8);
  }
  #pragma omp simd
  for(int i=0;i<w/2;i++){
   int k=8*i;
   int R=a[k]+a[k+4]+b[k]+b[k+4],G=a[k+1]+a[k+5]+b[k+1]+b[k+5],B=a[k+2]+a[k+6]+b[k+2]+b[k+6];
   u[i]=128+((-38*R-74*G+112*B+512)>>10);
   v[i]=128+((112*R-94*G-18*B+512)>>10);
  }
 }
}
extern "C" void crossfade(byte** a,byte** b,byte** dst,int t,int w,int h){
 for(int j=0;j<h;++j) {
  const byte* __restrict aa=a[j],* __restrict bb=b[j];
  byte* __restrict d=dst[j];
  if(!__builtin_memcmp(aa,bb,4*w)){ __builtin_memcpy(d,aa,4*w); continue;}
  #pragma omp simd
  for(int i=0;i<4*w;++i)
    d[i]=(aa[i]*(256-t)+bb[i]*t+128)>>8;
 }
}
