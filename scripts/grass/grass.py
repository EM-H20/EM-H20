"""프로필 README 첫 그림. 문구는 PROOF 에서 고친다. 글자를 새로 넣으면 font.b64(Pretendard Bold 부분 글꼴)도 다시 만들어야 한다.
잔디 변신 그림: 실제 기여 칸 → 홍의민 → 앱·웹·서버·AI → 다시 잔디. 사용법: grass3.py contrib.json 출력폴더"""
import json,math,random,sys
from pathlib import Path
SRC,OUT=sys.argv[1:3]; PX=15
# 선을 따라 칸을 같은 간격으로 놓는다. 점 = (중심 x, 중심 y, 색, 크기)
def line(p,c,s=.9,gap=12.6,closed=False):
    if closed: p=p+[p[0]]
    out=[]
    for (x0,y0),(x1,y1) in zip(p,p[1:]):
        n=max(1,round(math.hypot(x1-x0,y1-y0)/gap)); out+=[(x0+(x1-x0)*i/n,y0+(y1-y0)*i/n,c,s) for i in range(n)]
    return out if closed else out+[(*p[-1],c,s)]
def even(curve,c,s=.9,gap=12.6):  # 닫힌 곡선을 길이 기준으로 고르게 나눈다
    P=[curve(i/2000) for i in range(2001)]; L=[0]
    for a,b in zip(P,P[1:]): L.append(L[-1]+math.hypot(b[0]-a[0],b[1]-a[1]))
    n=round(L[-1]/gap); out=[]; j=0
    for i in range(n):
        while L[j]<L[-1]*i/n: j+=1
        out.append((*P[j],c,s))
    return out
oval=lambda cx,cy,rx,ry,c,**k:even(lambda t:(cx+rx*math.sin(2*math.pi*t),cy-ry*math.cos(2*math.pi*t)),c,**k)
def rrect(x,y,w,h,r,c,**k):
    q=[]
    for cx,cy,a in ((x+w-r,y+r,-90),(x+w-r,y+h-r,0),(x+r,y+h-r,90),(x+r,y+r,180)): q+=[(cx+r*math.cos(math.radians(a+d)),cy+r*math.sin(math.radians(a+d))) for d in range(0,91,10)]
    q.append(q[0]); D=[0]
    for a,b in zip(q,q[1:]): D.append(D[-1]+math.hypot(b[0]-a[0],b[1]-a[1]))
    def f(t):
        d=t*D[-1]; i=max(i for i in range(len(q)-1) if D[i]<=d+1e-9); u=(d-D[i])/((D[i+1]-D[i]) or 1); return q[i][0]+(q[i+1][0]-q[i][0])*u,q[i][1]+(q[i+1][1]-q[i][1])*u
    return even(f,c,**k)
at=lambda dx,dy,pts:[(x+dx,y+dy,c,s) for x,y,c,s in pts]; I="ink"
# 성과 장면: 트로피(대상·1위) · 오르는 그래프(사용자) · 내려받기(출시 앱) · 교회(운영 중인 홈페이지)
def path(p,c,**k):  # 꺾인 선. 이어지는 꼭짓점이 겹치지 않게 마지막 점만 남긴다
    out=[]
    for i,(u,v) in enumerate(zip(p,p[1:])): q=line([u,v],c,**k); out+=q if i==len(p)-2 else q[:-1]
    return out
mir=lambda cx,p:[(2*cx-x,y) for x,y in p]
def trophy(cx):
    side=[(cx-50,12),(cx-48,46),(cx-34,78),(cx,96)]; ear=[(cx-64,26),(cx-76,36),(cx-74,58),(cx-58,70)]
    return line([(cx-38,12),(cx+38,12)],"gold")+path(side,"gold")+path(mir(cx,side),"gold")[:-1]+path(ear,"gold")+path(mir(cx,ear),"gold")+line([(cx,110),(cx,134)],"gold")+line([(cx-26,148),(cx+26,148)],"gold")+line([(cx-40,162),(cx+40,162)],"gold")+line([(cx,32),(cx,72)],"ink",s=.75,gap=10)+[(cx-9,38,"ink",.75)]
def growth(cx):  # 막대 넷과 그 위로 오르는 화살표
    bars=[(cx-60+i*36+dx,150-k*12.6,"web",.9) for i,n in enumerate((2,4,6,8)) for k in range(n) for dx in (0,12.6)]
    return bars+line([(cx-74,164),(cx+74,164)],"ink",s=.7,gap=10.6)+path([(cx-62,98),(cx-26,72),(cx+6,52),(cx+34,16)],"t4",s=.8,gap=11)+path([(cx+10,14),(cx+36,12),(cx+40,38)],"t4",s=.8,gap=11)
def church(cx):
    return line([(cx,4),(cx,38)],"gold",s=.85,gap=11)+line([(cx-12,15),(cx+12,15)],"gold",s=.85,gap=12)[::2]+path([(cx-64,92),(cx,48),(cx+64,92)],"ai")+path([(cx-50,104),(cx-50,162),(cx+50,162),(cx+50,104)],"ai")+path([(cx-13,150),(cx-13,122),(cx,110),(cx+13,122),(cx+13,150)],"ai",s=.8,gap=11)
proof=trophy(133)+growth(400)+church(667)
PROOF=[(133,"대상·1위 5회","그 외 수상·선정 10건"),(400,"경찰과도둑 2,000명","최근 1,000명은 약 40일"),(667,"2곳 운영 중","교회 홈페이지")]
app=rrect(50,6,100,182,18,"app")+[(x,24,"app",.6) for x in (91,100,109)]+[(x,y,c,1.7) for (x,y),c in zip([(x,y) for y in (62,96,130) for x in (83,117)],("t1","t2","t3","t4","t2","t1"))]+[(x,168,"app",.6) for x in (88,96,104,112)]
web=rrect(212,26,176,142,12,"web")+line([(225,58),(375,58)],"web")+[(x,42,c,.8) for x,c in ((232,"t4"),(246,"t3"),(260,"t2"))]+line([(268,88),(242,113),(268,138)],"web")+line([(311,84),(289,142)],"web")+line([(332,88),(358,113),(332,138)],"web")
srv=[p for y in (12,74,136) for p in rrect(428,y,144,48,10,"srv")+[(450,y+24,"t2",.95),(466,y+24,"t3",.95)]+line([(504,y+24),(548,y+24)],"srv",s=.7)]
def star(cx,cy,R,p=7.6,k=.62,e=.56):  # 작은 칸으로 채운 오목한 네 꼭지 별
    n=int(R/p)+1; return [(cx+i*p,cy+j*p,"ai",k) for i in range(-n,n+1) for j in range(-n,n+1) if abs(i*p)**e+abs(j*p)**e<=R**e*1.01]
AI={
"chip":rrect(640,38,120,120,12,"ai")+[(x,y,"ai",.8) for q in (670,700,730) for x,y in ((q,24),(q,12),(q,172),(q,184))]+[(x,y,"ai",.8) for q in (68,98,128) for x,y in ((626,q),(614,q),(774,q),(786,q))]
  +line([(661,130),(686,66),(711,130)],"ai",s=.72,gap=9.2)+line([(680,113),(692,113)],"ai",s=.72,gap=9.2)+line([(735,66),(735,130)],"ai",s=.72,gap=9.2),
"spark":star(686,112,82,8.2,.64)+star(758,42,32,8.2,.64),
"chat":rrect(616,18,168,130,20,"ai")+line([(650,160),(650,184),(678,160)],"ai")+star(692,86,50)+star(744,50,20)}
ai=AI["chip"]
icons=app+web+srv+ai; LABEL=[(100,"앱"),(300,"웹"),(500,"서버"),(700,"AI")]
cal=json.load(open(SRC))["data"]["user"]["contributionsCollection"]["contributionCalendar"]
lv={"NONE":"g0","FIRST_QUARTILE":"g1","SECOND_QUARTILE":"g2","THIRD_QUARTILE":"g3","FOURTH_QUARTILE":"g4"}
graph=[(i*PX+6,(d["weekday"]+5.5)*PX+6,lv[d["contributionLevel"]],1) for i,w in enumerate(cal["weeks"]) for d in w["contributionDays"]]
print("cells",len(graph),"proof",len(proof),"icons",len(icons))
def assign(pts):  # 남는 칸은 먼지처럼 작게 흩어진다
    assert len(pts)<=len(graph),len(pts)
    pts=pts+[(random.uniform(0,792),random.uniform(0,264),random.choice(["g1","g2","g3"]),.2) for _ in range(len(graph)-len(pts))]
    return sorted(pts,key=lambda p:p[0]+random.uniform(-70,70))
def grass(theme,font):
    L=theme=="light"
    C=dict(g0="#ebedf0",g1="#9be9a8",g2="#40c463",g3="#30a14e",g4="#216e39",ink="#0f1010",gold="#d99400",app="#3346d3",web="#0969da",srv="#1a7f37",ai="#7c3aed") if L else dict(g0="#161b22",g1="#0e4429",g2="#006d32",g3="#26a641",g4="#39d353",ink="#f0f3f6",gold="#ffc933",app="#8c9bff",web="#58b4ff",srv="#4ac26b",ai="#b794ff")
    C|=dict(t1="#54a8ff",t2="#34c759",t3="#ffb800",t4="#ff5f57")
    random.seed(3); order=sorted(graph,key=lambda p:p[0]+random.uniform(-60,60)); css=[];rects=[]
    tf=lambda p:f"translate({p[0]-6*p[3]:.1f}px,{p[1]-6*p[3]:.1f}px) scale({p[3]})"
    mid=lambda p,q,s:f"translate({(p[0]+q[0])/2+random.uniform(-50,50):.0f}px,{(p[1]+q[1])/2+s*random.uniform(20,90):.0f}px) rotate({random.choice([-180,180])}deg) scale(.6)"
    for i,(g,a,b) in enumerate(zip(order,assign(proof),assign(icons))):
        o=g[0]/792*5; G,N,K=(f"transform:{tf(p)};fill:{C[p[2]]}" for p in (g,a,b))
        css.append(f"@keyframes k{i}{{0%,{9+o:.1f}%,100%{{{G}}}{12+o:.1f}%{{transform:{mid(g,a,-1)}}}{16+o:.1f}%,{44+o:.1f}%{{{N}}}{47+o:.1f}%{{transform:{mid(a,b,1)}}}{51+o:.1f}%,{79+o:.1f}%{{{K}}}{82+o:.1f}%{{transform:{mid(b,g,-1)}}}{88+o:.1f}%{{{G}}}}}#c{i}{{animation-name:k{i};{G}}}")
        rects.append(f'<rect id="c{i}" width="12" height="12" rx="2.5"/>')
    lab1="".join(f'<text x="{x}" y="212" text-anchor="middle">{t}</text><text x="{x}" y="246" text-anchor="middle" class="s">{u}</text>' for x,t,u in PROOF)
    lab="".join(f'<text x="{x}" y="244" text-anchor="middle">{t}</text>' for x,t in LABEL)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-8 -8 808 286"><style>@font-face{{font-family:P;src:url(data:font/woff2;base64,{font})}}rect{{animation:18s cubic-bezier(.6,0,.25,1) infinite}}text{{font:700 34px P,sans-serif;fill:{C["ink"]}}}.m text{{font-size:30px}}.m .s{{font-size:22px;opacity:.72}}.m,.n{{opacity:0;animation:m 18s infinite}}.n{{animation-name:n}}@keyframes m{{0%,17%,48%,100%{{opacity:0}}22%,44%{{opacity:1}}}}@keyframes n{{0%,52%,84%,100%{{opacity:0}}57%,80%{{opacity:1}}}}{"".join(css)}@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>{"".join(rects)}<g class="m">{lab1}</g><g class="n">{lab}</g></svg>'
if __name__=="__main__":
    font=Path(__file__).with_name("font.b64").read_text().strip()
    out={}
    for t in ("light","dark"):
        random.seed(7); out[t]=grass(t,font)  # 둘 다 만든 뒤에 쓴다: 중간에 실패하면 기존 그림이 그대로 남는다
    for t,v in out.items(): Path(OUT,f"grass-{t}.svg").write_text(v)
