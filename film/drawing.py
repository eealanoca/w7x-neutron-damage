"""Line and marker coverage for the 1920 by 1080 RGB canvas."""
import ctypes as c
from functools import lru_cache
import numpy as np
from pixels import native as converter
native=c.CDLL('builds/convert.so') if converter else None
from PIL import Image
v,f,i=c.c_void_p,c.c_float,c.c_int
def api(name,*args):
    fn=getattr(native,name)
    fn.argtypes=[v,*args];fn.restype=None
    return fn
enabled=native is not None and hasattr(native,'disc') and hasattr(Image.new('RGB',(1,1)).im,'unsafe_ptrs')
if enabled:
    disc=api('disc',f,f,f,i,i,f)
    box=api('boxfill',f,f,f,f,i)
    stroke=api('stroke',f,f,f,f,f,i)
    strokes=api('strokes',v,i,f,i)
@lru_cache(512)
def rgb(color):
    if color is None:return -1
    if isinstance(color,str):return int(color[1:],16)
    return (color[0]<<16)+(color[1]<<8)+color[2]
def line(dest,pts,color,width):
    if len(pts)==2:
        a,b=pts
        stroke(dest,a[0],a[1],b[0],b[1],width,rgb(color))
    elif len(pts)>2:
        a=np.ascontiguousarray(np.asarray(pts,dtype='f4')[:,:2])
        strokes(dest,a.ctypes.data,len(a),width,rgb(color))
