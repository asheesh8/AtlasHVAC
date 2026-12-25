import json, re
F=json.load(open('paint/mapfit.json')); bx0,bx1,by0,by1=F['bbox']; cx0,cy0,cx1,cy1=F['crop']; lo0,lo1,la0,la1=F['real']
W,H=cx1-cx0,900; G=330
def P(lon,lat): return (G+bx0-cx0+(lon-lo0)/(lo1-lo0)*(bx1-bx0), by0-cy0+(la1-lat)/(la1-la0)*(by1-by0))
src=open('gen_map.py').read(); T=eval(re.search(r"^T=(\[.*\])$",src,re.M).group(1))
CL=['Colchester','Essex','Winooski','Essex Junction','Burlington','South Burlington','Williston','Shelburne']
# direct labels: (dx, dy, anchor)
LAB={'Northfield':(-16,10,'end'),'Montpelier':(16,2,'start'),'Barre':(16,20,'start')}
s=[f'<svg class="vt pm" viewBox="0 0 {G+W+10} {H}" role="img" aria-labelledby="vt-title vt-desc"><title id="vt-title">Painted map of the Vermont towns Atlas HVAC works in most often</title><desc id="vt-desc">Twenty towns marked on a painted winter map of Vermont: eight around Burlington on Lake Champlain, plus St. Albans, Swanton and Milton to the north, Stowe, Morrisville, Waterbury, Montpelier, Barre and Northfield in the middle, St. Johnsbury and Lyndon to the east, and Middlebury to the south.</desc>',
   f'<image href="img/paint/vtmap.webp" x="{G}" y="0" width="{W}" height="{H}"/>']
ys={n:P(lo,la)[1] for n,la,lo in T}
order=sorted(CL,key=lambda n:(ys[n], 0))
y0=ys['Colchester']-130; step=46
gy={n:y0+k*step for k,n in enumerate(order)}
leads=[];marks=[]
for i,(n,la,lo) in enumerate(T):
    x,y=P(lo,la)
    if n in CL:
        leads.append(f'<path class="lead l{i}" d="M{G-36} {gy[n]-10:.0f}L{x:.0f} {y:.0f}"/>')
        marks.append(f'<circle class="d c d{i}" cx="{x:.1f}" cy="{y:.1f}" r="7"/><text class="t g t{i}" x="{G-46}" y="{gy[n]:.0f}" text-anchor="end">{n}</text>')
    else:
        dx,dy,a=LAB.get(n,(16,10,'start'))
        marks.append(f'<circle class="d d{i}" cx="{x:.1f}" cy="{y:.1f}" r="9"/><text class="t m t{i}" x="{x+dx:.1f}" y="{y+dy:.1f}" text-anchor="{a}">{n}</text>')
s+=leads+marks
s.append(f'<text class="nb" x="{G-46}" y="{y0-62:.0f}" text-anchor="end">Around Burlington</text>')
bx,by=P(-73.228,44.381)

s.append('</svg>')
open('docs/map.svg','w').write('\n'.join(s)); print(G+W+10,H)
# phone close-up of the Burlington area: same painting, zoomed
xs=[P(lo,la)[0] for n,la,lo in T if n in CL]; yy=[P(lo,la)[1] for n,la,lo in T if n in CL]
vx,vy=min(xs)-95,min(yy)-45; vw=(max(xs)-min(xs))+270; vh=(max(yy)-min(yy))+90
C2={'Burlington':(-9,4,'end'),'Winooski':(0,-11,'middle'),'South Burlington':(8,17,'end'),'Essex Junction':(0,19,'middle')}
z=[f'<svg class="vt pm pm2" viewBox="{vx:.0f} {vy:.0f} {vw:.0f} {vh:.0f}" role="img" aria-label="Close-up of the painted map around Burlington: Colchester, Essex, Winooski, Essex Junction, Burlington, South Burlington, Williston and Shelburne">',
   f'<image href="img/paint/vtmap.webp" x="{G}" y="0" width="{W}" height="{H}"/>']
for i,(n,la,lo) in enumerate(T):
    if n in CL:
        x,y=P(lo,la); dx,dy,a=C2.get(n,(9,4,'start'))
        z.append(f'<circle class="d d{i}" cx="{x:.1f}" cy="{y:.1f}" r="4.5"/><text class="t m t{i}" x="{x+dx:.1f}" y="{y+dy:.1f}" text-anchor="{a}">{n}</text>')
z.append('</svg>')
open('docs/map2.svg','w').write('\n'.join(z)); print(vx,vy,vw,vh)

