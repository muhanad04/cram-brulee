"""The drawings of the programming example. Run: python figures.py"""
from pathlib import Path

B,O,INK,SOFT="#24507a","#b8530f","#222","#6b6b6b"
BL,OL="#e3ecf5","#fbe6d6"
M="DejaVu Sans Mono, Consolas, monospace"
def T(x,y,s,size=15,fill=INK,anchor="middle",w=400,mono=False):
    f=f' font-family="{M}"' if mono else ''
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-weight="{w}"{f}>{s}</text>'
def R(x,y,w,h,fill="#fff",stroke=INK,sw=1.4,rx=4,dash=""):
    d=f' stroke-dasharray="{dash}"' if dash else ''
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>'
def head(x,y,dx,dy,c):  # arrow head pointing along unit (dx,dy)
    px,py=-dy,dx
    return f'<path d="M{x:.1f} {y:.1f} L{x-9*dx+5*px:.1f} {y-9*dy+5*py:.1f} L{x-9*dx-5*px:.1f} {y-9*dy-5*py:.1f} Z" fill="{c}"/>'
def save(name,w,h,body):
    Path(__file__).with_name("figures").joinpath(name).write_text(
     f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="Calibri, Carlito, sans-serif">'+"\n".join(body)+'</svg>',encoding="utf-8")
def num(x,y,n,c):
    return f'<circle cx="{x}" cy="{y}" r="10" fill="{c}"/>'+T(x,y+5,n,14,"#fff",w=700)

# 1 bakery queue
b=[]
xs=[90,245,400,555]; want=[4,7,2]; G=196
def person(x,kind,n):
    s=[]
    skin=["#e8c3a0","#8a5a3c","#c99570"][kind]; coat=["#7d93a8","#9a8f7a","#8a7d95"][kind]
    s.append(f'<path d="M{x-10} {G} L{x-9} {G-34} L{x+9} {G-34} L{x+11} {G}" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>')
    s.append(f'<path d="M{x-17} {G-26} Q{x-20} {G-72} {x} {G-74} Q{x+20} {G-72} {x+17} {G-26} Z" fill="{coat}" stroke="{INK}" stroke-width="1.3"/>')
    s.append(f'<circle cx="{x}" cy="{G-88}" r="14" fill="{skin}" stroke="{INK}" stroke-width="1.3"/>')
    if kind==0: s.append(f'<path d="M{x-15} {G-92} Q{x} {G-112} {x+15} {G-92} L{x+15} {G-94} Z" fill="{INK}"/><path d="M{x-14} {G-97} L{x-27} {G-91} L{x-6} {G-91} Z" fill="{INK}"/>')
    if kind==1: s.append(f'<path d="M{x-15} {G-86} Q{x-17} {G-106} {x} {G-105} Q{x+17} {G-106} {x+15} {G-86} Q{x+9} {G-97} {x} {G-97} Q{x-9} {G-97} {x-15} {G-86}Z" fill="#3b2a22"/>')
    if kind==2: s.append(f'<path d="M{x-14} {G-92} Q{x} {G-114} {x+14} {G-92} Z" fill="{O}" stroke="{INK}" stroke-width="1"/><circle cx="{x}" cy="{G-106}" r="4" fill="{INK}"/>')
    # paper bag with the number
    s.append(f'<path d="M{x+15} {G-58} l4 -4 l4 4 l4 -4 l4 4 l4 -4 l4 4 l0 32 l-24 0 Z" fill="#efe0c4" stroke="{INK}" stroke-width="1.2"/>')
    s.append(T(x+27,G-35,n,17,w=700))
    return "".join(s)
b.append(f'<path d="M14 {G+2} H626" stroke="{INK}" stroke-width="1.4"/>')
for i,x in enumerate(xs[:3]): b.append(person(x,i,want[i]))
b.append(f'<path d="M{xs[3]-18} {G-4} V{G-70} Q{xs[3]-14} {G-104} {xs[3]} {G-104} Q{xs[3]+14} {G-104} {xs[3]+18} {G-70} V{G-4}" fill="none" stroke="{SOFT}" stroke-width="1.4" stroke-dasharray="4 4"/>')
b.append(T(xs[3]+26,G-46,"nobody",15,SOFT,"start"))
b.append(T(xs[0]-60,24,"Questions go back: “How many from you to the end?”",16,B,"start",700))
for i in range(3):
    x1,x2=xs[i]+10,xs[i+1]-10; y=78
    b.append(f'<path d="M{x1} {y} Q{(x1+x2)/2} {y-44} {x2-3} {y-5}" fill="none" stroke="{B}" stroke-width="2.6"/>'+head(x2,y,0.62,0.78,B))
    b.append(num((x1+x2)/2,y-22,i+1,B))
vals=[13,9,2,0]
for i in range(3):   # answers under the ground
    x1,x2=xs[i]+6,xs[i+1]-6; y=212
    b.append(f'<path d="M{x2} {y} Q{(x1+x2)/2} {y+44} {x1+3} {y+5}" fill="none" stroke="{O}" stroke-width="2.6"/>'+head(x1,y,-0.62,-0.78,O))
    b.append(num((x1+x2)/2,y+22,6-i,O)); b.append(T((x1+x2)/2,y+50,f"“{vals[i+1]}”",17,O,w=700))
b.append(T(xs[0]-10,232,"4 + 9 = 13",16,O,"end",700).replace(f'x="{xs[0]-10}"','x="14"').replace('"end"','"start"'))
b.append(T(553,236,"Answers",14,O,"start",700)+T(553,253,"go forward",14,O,"start",700))
for x,s in zip(xs,["total([4, 7, 2])","total([7, 2])","total([2])","total([])"]): b.append(T(x,288,s,13,INK,mono=True))
save("queue.svg",640,298,b)

# 2 stack of frames, seven moments
b=[]; W=84; X0=22; base=196; H=34
mom=[[3],[3,2],[3,2,1],[3,2,1,0],[3,2,1],[3,2],[3]]; ret=[None,None,None,"1","1","2","6"]
b.append(f'<path d="M14 {base+1} H626" stroke="{INK}" stroke-width="1.4"/>')
for i,(st,r) in enumerate(zip(mom,ret)):
    x=X0+i*86.5
    for k,n in enumerate(st):
        y=base-(k+1)*H; top=k==len(st)-1; going=top and r
        b.append(R(x,y+2,74,H-4,OL if going else BL,O if going else B,1.8 if top else 1.1))
        b.append(T(x+37,y+22,f"n = {n}",15,INK,w=700 if top else 400))
    b.append(num(x+37,base+18,i+1,O if r else B))
    if r:
        y=base-len(st)*H
        b.append(f'<path d="M{x+20} {y-2} V{y-20}" stroke="{O}" stroke-width="2.6"/>'+head(x+20,y-26,0,-1,O)+T(x+30,y-10,f"gives {r}",15,O,"start",700))
b.append(T(22,24,"Calls pile up",16,B,"start",700)); b.append(T(618,24,"Calls finish, the top one first",16,O,"end",700))
save("stack.svg",640,226,b)

# 3 tree of fib(4)
b=[]
nodes={1:(4,330,34,3),2:(3,200,98,2),3:(2,122,162,1),4:(1,62,226,1),5:(0,182,226,0),6:(1,302,162,1),7:(2,482,98,1),8:(1,422,162,1),9:(0,542,162,0)}
edges=[(1,2),(2,3),(3,4),(3,5),(2,6),(1,7),(7,8),(7,9)]
b.append(f'<rect x="10" y="140" width="234" height="110" rx="14" fill="#efefef"/><rect x="370" y="75" width="234" height="111" rx="14" fill="#efefef"/>')
for a,c in edges:
    x1,y1=nodes[a][1:3]; x2,y2=nodes[c][1:3]
    b.append(f'<path d="M{x1} {y1+15} L{x2} {y2-15}" stroke="{B}" stroke-width="1.8"/>')
for k,(n,x,y,v) in nodes.items():
    leaf=n<2
    b.append(R(x-31,y-15,62,30,OL if leaf else "#fff",O if leaf else B,1.7,6))
    b.append(T(x,y+5,f"fib({n})",15,INK,w=700))
    b.append(num(x-38,y,k,B))
    b.append(T(x+36,y+5,f"= {v}",16,O,"start",700))
b.append(T(470,208,"The two grey parts are the same work, done twice.",14,"#555")); 
b.append(T(420,30,"blue: order in which the calls start",14,B,"start")); b.append(T(420,48,"orange: what each call returns",14,O,"start"))
save("tree.svg",640,256,b)

b=[]
n3={1:(3,212,30,2),2:(2,122,92,1),3:(1,62,154,1),4:(0,182,154,0),5:(1,302,92,1)}
for a,c in [(1,2),(2,3),(2,4),(1,5)]:
    x1,y1=n3[a][1:3]; x2,y2=n3[c][1:3]; b.append(f'<path d="M{x1} {y1+15} L{x2} {y2-15}" stroke="{B}" stroke-width="1.8"/>')
for k,(n,x,y,v) in n3.items():
    b.append(R(x-31,y-15,62,30,OL if n<2 else "#fff",O if n<2 else B,1.7,6)+T(x,y+5,f"fib({n})",15,INK,w=700)+num(x-38,y,k,B)+T(x+36,y+5,f"= {v}",16,O,"start",700))
save("tree3.svg",376,184,b)
# 4 copies made by slicing
b=[]
rows=[("total([4, 7, 2])",[4,7,2],"the list you made"),("total([7, 2])",[7,2],"new list, 2 items copied"),("total([2])",[2],"new list, 1 item copied"),("total([])",[],"new list, empty")]
for r,(c,it,note) in enumerate(rows):
    y=10+r*36
    b.append(T(14,y+21,c,14,INK,"start",mono=True))
    off=3-len(it)
    for k,v in enumerate(it):
        x=180+(off+k)*42
        b.append(R(x,y,42,30,"#fff" if r==0 else OL,INK if r==0 else O,1.5,0)+T(x+21,y+21,v,16,w=700))
    if not it: b.append(R(306,y,10,30,OL,O,1.5,0))
    b.append(T(340,y+20,note,15,INK if r==0 else O,"start",400 if r==0 else 700))
save("slices.svg",560,156,b)

# 5 flatten: boxes in boxes -> one row
b=[]
def item(x,y,v): return R(x,y,34,34,"#fff",INK,1.3,2)+T(x+17,y+23,v,17,w=700)
b.append(R(14,14,264,94,"#fff",B,2,8)); b.append(item(26,44,1))
b.append(R(72,24,150,74,BL,B,2,8)); b.append(item(82,44,2))
b.append(R(128,33,84,56,"#c9d9ea",B,2,8)); b.append(item(135,44,3)); b.append(item(172,44,4))
b.append(item(234,44,5))
b.append(T(146,130,"[1, [2, [3, 4]], 5]",15,mono=True))
b.append(f'<path d="M146 142 V166" stroke="{O}" stroke-width="3"/>'+head(146,176,0,1,O)+T(160,164,"flatten",16,O,"start",700))
b.append(R(49,186,194,46,"#fff",B,2,8))
for k in range(5): b.append(item(57+k*36,192,k+1))
b.append(T(146,254,"[1, 2, 3, 4, 5]",15,mono=True))
save("flatten.svg",292,264,b)
