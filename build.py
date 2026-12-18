import io,struct,tomllib,functools,sys
from pathlib import Path

import resvg_py
from PIL import Image,ImageFilter
P=Path(__file__).resolve().parent/'Codex'
P.mkdir(exist_ok=True)
B=P.parent/'vendor/bibata'
cfg=tomllib.loads((B/'configs/normal/win_lg.build.toml').read_text())['cursors']
names='Arrow Help AppStarting Wait Crosshair IBeam NWPen No SizeNS SizeWE SizeNWSE SizeNESW SizeAll UpArrow Hand Pin Person Pan Grabbing Zoom-in Zoom-out'.split()
keys='left_ptr question_arrow left_ptr_watch wait crosshair xterm pencil circle sb_v_double_arrow sb_h_double_arrow bd_double_arrow fd_double_arrow move right_ptr hand2 pin person hand1 grabbing zoom_in zoom_out'.split()
sources=[sorted(p for g in ['modern','modern-arrow','shared','hand'] for p in (B/'svg/groups'/g).rglob(cfg[key]['png'].replace('.png','.svg'))) for key in keys]
print(list(map(len,sources)))
@functools.lru_cache(2)
def src(k,t):
 svg=sources[k][t].read_text()
 if k in (0,13):
  tr='translate(256 0) scale(-1 1)' if k==13 else ''
  svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" width="256" height="256"><path transform="{tr}" d="M22 47 Q10 10 47 22 L219 82 Q252 95 220 111 L158 130 Q137 135 130 158 L111 220 Q96 252 82 219 Z" fill="#080809" stroke="white" stroke-width="17" stroke-linejoin="round"/></svg>'
 for c,r in [('00FF00','080809'),('FF0000','080809'),('0000FF','FFFFFF')]:svg=svg.replace('#'+c,'#'+r)
 return Image.open(io.BytesIO(resvg_py.svg_to_bytes(svg_string=svg,width=512,height=512))).convert('RGBA')
def render(k,t,s):
 v=cfg[keys[k]]
 if k in (0,13):v=dict(x_hotspot=232 if k else 24,y_hotspot=24)
 if k==1:v=dict(x_hotspot=128,y_hotspot=207)
 w=round(s*.805)
 off=(s-w)//2
 im=src(k,t).resize((w,w),1)
 z=Image.new('RGBA',(s,s))
 z.paste(im,(off,off))
 sh=Image.new('RGBA',z.size);sh.putalpha(z.getchannel('A').filter(ImageFilter.GaussianBlur(s*.028)).point(lambda x:x*.24))

 out=Image.new('RGBA',z.size);out.alpha_composite(sh,(0,round(s*.032)));out.alpha_composite(z)
 return out,tuple(off+round(v.get(j+'_hotspot',128)*w/256) for j in 'xy')
def pack(fmt,*v):return struct.pack('<'+fmt,*v)
sheet=Image.new('RGB',(588,252),'#ced8e3')
def cur(k,t):
 sizes=[96] if k in (2,3) else [32,40,48,56,64,80,96,128];data=b'';head=pack('HHH',0,2,len(sizes))
 for s in sizes:
  im,h=render(k,t,s)
  if (s==64 or s==96 and k in (2,3)) and not t:sheet.paste(im.resize((64,64),1),(10+k%7*84,10+k//7*84),im.resize((64,64),1))
  im=im.transpose(Image.Transpose.FLIP_TOP_BOTTOM)
  mask=im.getchannel('A').point(lambda i:255 if not i else 0).convert('1').tobytes('raw','1',((s+31)//32)*4)
  raw=im.tobytes('raw','BGRA')+mask
  blob=pack('IIIHHIIIIII',40,s,s*2,1,32,0,len(raw),0,0,0,0)+raw
  head+=pack('BBBBHHII',s,s,0,0,*h,len(blob),6+16*len(sizes)+len(data));data+=blob
 return head+data
def chunk(n,b):return n+pack('I',len(b))+b+b'\0'*(len(b)%2)
for k,n in enumerate(names):
 if k in (2,3):
  b=b'ACON'+chunk(b'anih',pack('9I',36,54,54,0,0,0,0,1,1))+chunk(b'LIST',b'fram'+b''.join(chunk(b'icon',cur(k,t)) for t in range(54)))
  (P/(n+'.ani')).write_bytes(chunk(b'RIFF',b))
 else:(P/(n+'.cur')).write_bytes(cur(k,0))
sheet.save(P.parent/'preview.png')



