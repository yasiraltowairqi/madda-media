icons=['''<svg viewBox="0 0 200 200"><rect x="30" y="30" width="140" height="140" rx="22" fill="#fff" stroke="#1E2228" stroke-width="7"/><circle cx="100" cy="86" r="34" fill="#1FA9C4"/><path d="M78 92 C 86 70, 96 70, 100 86 S 114 102, 122 80" fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round"/><circle cx="72" cy="142" r="11" fill="#1E2228"/><circle cx="100" cy="142" r="11" fill="#1FA9C4"/><circle cx="128" cy="142" r="11" fill="#FF7A2F"/></svg>''']+open('/tmp/svc/icons.txt').read().split('\n=====\n')
voice_js=open('/tmp/svc/index.html').read().split('<script>')[1].split('</script>')[0]
S=[("هوية بصرية","شعار وألوان وخطوط لمشروعك","#E2F4F8"),("تصاميم","إعلانات وعروض لحسابك","#FFEDE2"),("مونتاج","قص وترتيب ولمسات","#E2F4F8"),("موشن جرافيك","نصوص وأشكال تتحرك","#FFEDE2"),("تعليق صوتي","صوت يعرّف بمشروعك","#E2F4F8"),("منيو إلكتروني","يفتح بالباركود ويطلبون منه","#FFEDE2")]
ys=[372,516,660,804,948,1092]; xs=[830,750,830,750,830,750]
TR=640  # text right edge (px from left)
pts=[(1110,240),(960,280)]+list(zip(xs,ys))+[(840,1178)]
def cr(p):
    d=f"M{p[0][0]} {p[0][1]}"
    for i in range(len(p)-1):
        p0=p[i-1] if i>0 else p[i]; p1=p[i]; p2=p[i+1]; p3=p[i+2] if i+2<len(p) else p2
        c1=(p1[0]+(p2[0]-p0[0])/6,p1[1]+(p2[1]-p0[1])/6); c2=(p2[0]-(p3[0]-p1[0])/6,p2[1]-(p3[1]-p1[1])/6)
        d+=f" C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {p2[0]} {p2[1]}"
    return d
stops="".join(f'<div class="ic" style="left:{x-60}px;top:{y-60}px;background:{c}">{icons[i]}</div><div class="tx" style="top:{y-56}px"><div class="t">{t}</div><div class="s">{s}</div></div>' for i,((t,s,c),x,y) in enumerate(zip(S,xs,ys)))
html=f'''<!DOCTYPE html><html lang="ar"><head><meta charset="utf-8"><link rel="stylesheet" href="fonts/local.css"><style>
*{{margin:0;padding:0;box-sizing:border-box}}html{{overflow:hidden}}
body{{width:1080px;height:1350px;overflow:hidden;background:#1E2228;font-family:"Reem Kufi";position:relative}}
.blob{{position:absolute;border-radius:50%}}
h1{{direction:rtl;position:absolute;top:84px;right:100px;font-family:Lalezar;font-weight:400;font-size:108px;line-height:1.12;color:#fff;text-align:right}}
h1 span{{color:#1FA9C4}}
.ic{{position:absolute;width:120px;height:120px;border-radius:50%;display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 10px #1E2228,0 18px 40px rgba(0,0,0,.35)}}
.ic svg{{width:102px;height:102px}}
.tx{{position:absolute;right:{1080-TR}px;width:560px;direction:rtl;text-align:right}}
.t{{font-family:Lalezar;font-size:54px;line-height:1.12;color:#fff}}
.s{{font-size:28px;font-weight:500;color:#A7AEB6;margin-top:2px}}
.cta{{direction:rtl;position:absolute;top:1196px;left:50%;transform:translateX(-50%);height:104px;border-radius:52px;background:#FF7A2F;color:#fff;display:flex;align-items:center;gap:20px;padding:0 46px;font-family:Lalezar;font-size:50px;white-space:nowrap;box-shadow:0 18px 44px rgba(255,122,47,.35)}}
.cta svg{{width:58px;height:58px}}.cta .n{{font-family:Syne;font-weight:700;font-size:40px;direction:ltr}}
</style></head><body>
<div class="blob" style="left:420px;top:-460px;width:1200px;height:1200px;background:radial-gradient(circle,#1FA9C4 0%,transparent 66%);opacity:.20"></div>
<div class="blob" style="left:-600px;top:620px;width:1300px;height:1300px;background:radial-gradient(circle,#FF7A2F 0%,transparent 66%);opacity:.12"></div>
<h1>وش نسوي <span>لمشروعك؟</span></h1>
<svg width="1080" height="1350" style="position:absolute;left:0;top:0">
<path d="{cr(pts)}" fill="none" stroke="#1FA9C4" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"/>
<g transform="translate(830 1168) rotate(80)"><path d="M-18 -30 L34 0 L-18 30 Z" fill="#FF7A2F" stroke="#FF7A2F" stroke-width="14" stroke-linejoin="round"/></g>
</svg>
{stops}
<div class="cta"><svg viewBox="0 0 100 100"><path d="M50 10 C27 10 10 26 10 46 c0 9 3 17 9 23 L14 90 l22 -9 c4 1 9 2 14 2 c23 0 40 -16 40 -37 S73 10 50 10Z" fill="#fff"/><circle cx="33" cy="46" r="6" fill="#FF7A2F"/><circle cx="50" cy="42" r="6" fill="#FF7A2F"/><circle cx="67" cy="46" r="6" fill="#FF7A2F"/></svg><span>كلّمنا واتساب</span><span class="n">055 348 3899</span></div>
<script>{voice_js}</script></body></html>'''
open('/tmp/v3/index.html','w').write(html)
