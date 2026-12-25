import json, math
D=json.load(open('vt.json'))
S=420; K=math.cos(math.radians(43.9)); LON0=-73.47; LAT0=45.05; OX=14; OY=34
def P(lon,lat): return ((lon-LON0)*K*S+OX, (LAT0-lat)*S+OY)
def path(geom, proj=P):
    out=[]
    polys = geom['coordinates'] if geom['type'] in('MultiPolygon','MultiLineString') else [geom['coordinates']]
    if geom['type']=='MultiPolygon': rings=[r for p in polys for r in p]
    elif geom['type']=='Polygon': rings=geom['coordinates']
    elif geom['type']=='MultiLineString': rings=geom['coordinates']
    else: rings=[geom['coordinates']]
    for r in rings:
        pts=[proj(*c) for c in r]
        out.append('M'+'L'.join('%.1f %.1f'%p for p in pts)+('Z' if 'Polygon' in geom['type'] else ''))
    return ''.join(out)
T=[('Burlington',44.476,-73.212),('South Burlington',44.452,-73.165),('Colchester',44.544,-73.148),('Essex',44.512,-73.045),('Essex Junction',44.490,-73.111),('Milton',44.640,-73.110),('Williston',44.437,-73.068),('Middlebury',44.015,-73.167),('Barre',44.197,-72.502),('Winooski',44.491,-73.186),('Montpelier',44.260,-72.575),('Shelburne',44.381,-73.228),('St. Johnsbury',44.419,-72.015),('St. Albans',44.811,-73.083),('Swanton',44.918,-73.124),('Northfield',44.151,-72.657),('Morrisville',44.562,-72.598),('Lyndon',44.534,-72.003),('Waterbury',44.338,-72.756),('Stowe',44.465,-72.685)]
CL={'Burlington','South Burlington','Colchester','Essex','Essex Junction','Williston','Winooski','Shelburne'}
LEFT={'Northfield','St. Johnsbury'}
# inset: zoom of the Burlington area
Z=3.9; ilon0,ilon1,ilat0,ilat1=-73.32,-72.97,44.36,44.575
bx0,by0=P(ilon0,ilat1); bx1,by1=P(ilon1,ilat0)   # source box on main map
IX,IY=272,600; IW=(bx1-bx0)*Z; IH=(by1-by0)*Z
def Q(lon,lat):
    x,y=P(lon,lat); return (IX+(x-bx0)*Z, IY+(y-by0)*Z)
s=[]
s.append(f'<svg class="vt" viewBox="0 0 690 1040" role="img" aria-labelledby="vt-title vt-desc"><title id="vt-title">Map of the Vermont towns Atlas HVAC works in most often</title><desc id="vt-desc">Twenty towns marked on a map of Vermont: eight around Burlington, shown enlarged, plus St. Albans, Swanton and Milton to the north, Stowe, Morrisville, Waterbury, Montpelier, Barre and Northfield in the middle, St. Johnsbury and Lyndon to the east, and Middlebury to the south.</desc>')
s.append(f'<defs><clipPath id="inset-clip"><rect x="{IX:.1f}" y="{IY:.1f}" width="{IW:.1f}" height="{IH:.1f}"/></clipPath></defs>')
s.append(f'<path class="land" d="{path(D["state"])}"/>')
s.append(f'<path class="county" d="{path(D["mesh"])}"/>')
s.append('<text class="nb" x="330" y="22" text-anchor="middle">Québec</text><text class="nb" x="545" y="455" text-anchor="middle">New Hampshire</text><text class="nb" x="150" y="1030" text-anchor="middle">Massachusetts</text>')
# source box + leader lines
s.append(f'<rect class="src" x="{bx0:.1f}" y="{by0:.1f}" width="{bx1-bx0:.1f}" height="{by1-by0:.1f}"/>')

# inset
s.append(f'<rect class="inset-bg" x="{IX:.1f}" y="{IY:.1f}" width="{IW:.1f}" height="{IH:.1f}"/>')
s.append(f'<g clip-path="url(#inset-clip)"><path class="land in" d="{path(D["state"],Q)}"/><path class="county" d="{path(D["mesh"],Q)}"/></g>')
s.append(f'<rect class="inset-frame" x="{IX:.1f}" y="{IY:.1f}" width="{IW:.1f}" height="{IH:.1f}"/>')
s.append(f'<text class="cap" x="{IX+16:.1f}" y="{IY+28:.1f}">Around Burlington</text>')
INL={'Burlington':(-10,6,'end'),'Winooski':(0,-13,'middle'),'South Burlington':(20,27,'end'),'Colchester':(12,6,'start'),'Essex Junction':(0,27,'middle'),'Essex':(12,6,'start'),'Williston':(12,6,'start'),'Shelburne':(12,6,'start')}
for i,(n,la,lo) in enumerate(T):
    x,y=P(lo,la)
    if n in CL:
        s.append(f'<circle class="d d{i} sm" cx="{x:.1f}" cy="{y:.1f}" r="3.2"/>')
        qx,qy=Q(lo,la); dx,dy,a=INL[n]
        s.append(f'<circle class="d d{i}" cx="{qx:.1f}" cy="{qy:.1f}" r="7"/><text class="t ti t{i}" x="{qx+dx:.1f}" y="{qy+dy:.1f}" text-anchor="{a}">{n}</text>')
    else:
        dx,a=(-12,'end') if n in LEFT else (12,'start')
        s.append(f'<circle class="d d{i}" cx="{x:.1f}" cy="{y:.1f}" r="7"/><text class="t t{i}" x="{x+dx:.1f}" y="{y+6:.1f}" text-anchor="{a}">{n}</text>')
s.append('</svg>')
open('docs/map.svg','w').write('\n'.join(s)); print(IX,IY,IW,IH, len('\n'.join(s)))
