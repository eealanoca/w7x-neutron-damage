import av,ctypes as c
from pathlib import Path
native=None
if Path('builds/convert.so').exists():
    native=c.CDLL('builds/convert.so').yuv
    native.argtypes=[c.c_void_p]*4+[c.c_int]*4
    native.restype=None
def convert(m):
    if native and m.mode=='RGB' and hasattr(m.im,'unsafe_ptrs'):
        w,h=m.size
        a=av.VideoFrame(w,h,'yuv420p')
        y,u,v=a.planes
        ptr=dict(m.im.unsafe_ptrs).get('image32')
        if ptr and u.line_size==v.line_size:
            native(ptr,y.buffer_ptr,u.buffer_ptr,v.buffer_ptr,y.line_size,u.line_size,w,h)
            return a
    return av.VideoFrame.from_image(m).reformat(format='yuv420p')
from PIL import Image
if native:
    cross=c.CDLL('builds/convert.so').crossfade
    cross.argtypes=[c.c_void_p]*3+[c.c_int]*3
    cross.restype=None
def dissolve(a,b,u):
    if a is b or u<=0:return a.copy()
    if u>=1:return b.copy()
    if native and hasattr(a.im,'unsafe_ptrs') and a.mode=='RGB' and b.mode=='RGB' and a.size==b.size:
        out=Image.new('RGB',a.size)
        ptr=[dict(z.im.unsafe_ptrs)['image32'] for z in (a,b,out)]
        if all(ptr):
            cross(*ptr,round(256*u),*a.size)
            return out
    return Image.blend(a,b,u)
