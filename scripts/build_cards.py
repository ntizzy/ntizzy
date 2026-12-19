import math, random, xml.dom.minidom as m
import os; OUT=os.environ.get('OUT','assets/'); os.makedirs(OUT,exist_ok=True)
MONO="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
SANS="-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
BG,PANEL,ED,TX,SUB,MUT,ACC,ACC2='#07090d','#0d1119','#1c2230','#f2f4f8','#c8d0dc','#8b95a8','#ff7a59','#5ec8ff'
def esc(t): return t.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')
def wm(t,sz,ls=0): return len(t)*(0.6*sz+ls)
def ws(t,sz,bold=False): return len(t)*sz*(0.58 if bold else 0.53)
def save(n,parts):
    s='\n'.join(parts); m.parseString(s); open(OUT+n.replace('.svg','-v2.svg'),'w').write(s)
MINIS=[]; MOBILE=[]  # card() arguments, reused for the phone versions below
def open_svg(W,H,clip=True):
    p=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">']
    p.append(f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="16" fill="{BG}" stroke="{ED}" stroke-width="2"/>')
    return p
def T(x,y,t,sz=16,fill=TX,font=MONO,w=400,anchor='start',ls=0,maxw=None,extra=''):
    if maxw:
        est = wm(t,sz,ls) if font==MONO else ws(t,sz,w>=600)
        assert est<=maxw, (t,est,maxw)
    a=f' text-anchor="{anchor}"' if anchor!='start' else ''
    l=f' letter-spacing="{ls}"' if ls else ''
    return f'<text x="{x}" y="{y}" font-family="{font}" font-size="{sz}" font-weight="{w}" fill="{fill}"{a}{l}{extra}>{esc(t)}</text>'
def pulse(x,y,c=ACC,r=6):
    return (f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="{c}"/><circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="none" stroke="{c}" stroke-width="2">'
            f'<animate attributeName="r" values="{r};{r*3}" dur="1.8s" repeatCount="indefinite"/><animate attributeName="opacity" values="1;0" dur="1.8s" repeatCount="indefinite"/></circle>')

# ---------- hero ----------
random.seed(7); W,H=1000,380
p=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
 '<defs><clipPath id="c"><rect x="1" y="1" width="998" height="378" rx="16"/></clipPath>'
 f'<linearGradient id="fade" x1="0" x2="1"><stop offset="0" stop-color="{BG}" stop-opacity="1"/><stop offset="0.45" stop-color="{BG}" stop-opacity="0.85"/><stop offset="0.7" stop-color="{BG}" stop-opacity="0"/></linearGradient></defs>',
 f'<g clip-path="url(#c)"><rect width="1000" height="380" fill="{BG}"/>']
x0,y0=120,250; N=70; dx=(1000-x0)/N
for k in range(170):
    y=y0; pts=[(x0,y)]
    for i in range(N):
        y+=random.gauss(-0.2,6.5); pts.append((x0+(i+1)*dx,y))
    p.append('<path d="M'+' L'.join(f'{a:.0f},{b:.0f}' for a,b in pts)+'" fill="none" stroke="#c8d3e6" stroke-opacity="0.11" stroke-width="1"/>')
y=y0; pts=[(x0,y)]
for i in range(N):
    y+=random.gauss(-2.2,3.0); pts.append((x0+(i+1)*dx,y))
p.append('<path d="M'+' L'.join(f'{a:.0f},{b:.0f}' for a,b in pts)+f'" fill="none" stroke="{ACC}" stroke-width="2.5"/>')
ex,ey=pts[-1]
p.append('<rect width="1000" height="380" fill="url(#fade)"/>'+pulse(ex-8,ey)+'</g>')
p.append(f'<rect x="1" y="1" width="998" height="378" rx="16" fill="none" stroke="{ED}" stroke-width="2"/>')
p.append(f'<circle cx="44" cy="44" r="4" fill="{ACC}"/>'+T(58,50,'LONDON · COMPUTING @ IMPERIAL',16,MUT,ls=2))
p.append(T(960,50,'N = 170 PATHS',16,MUT,anchor='end',ls=2))
p.append(T(40,190,'Naman Tiwari',64,TX,SANS,700,ls=-1))
p.append(f'<text x="40" y="232" font-family="{SANS}" font-size="22" fill="{SUB}"><tspan font-weight="700" fill="{TX}">Quant trader.</tspan> Queen\'s Tower Capital · hackathon builder</text>')
p.append(T(40,330,'1ST OF 20 · MILLENNIUM × AMPLIFYME',16,ACC,ls=2))
p.append(T(40,354,'1ST OF 40 · G-RESEARCH ROUND 1',16,MUT,ls=2))
p.append('</svg>'); save('hero-paths.svg',p)

# ---------- pills ----------
for name,label in [('btn-linkedin','LINKEDIN ↗'),('btn-repos','ALL REPOS ↗')]:
    W,H=round(44+wm(label,16,2)+26),48
    p=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
       f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="23" fill="{BG}" stroke="{ED}" stroke-width="2"/>',
       f'<circle cx="28" cy="24" r="4" fill="{ACC}"/>', T(44,30,label,16,TX,ls=2,maxw=160), '</svg>']
    save(name+'.svg',p)

# ---------- stats ----------
W,H=1000,180; p=open_svg(W,H)
stats=[('+13.7%','QTC · 13 TRADING DAYS','TOP P&L OF 8'),('1st/20','MILLENNIUM×AMPLIFYME','FROM 500+ APPLICANTS'),
       ('1st/40','G-RESEARCH ROUND 1','2,000+ APPLICANTS'),('10k+','A* AI USERS','£5K+ MRR')]
cw=230
for i,(v,a,b) in enumerate(stats):
    x=40+i*cw+(20 if i else 0)
    if i: p.append(f'<line x1="{x-20}" y1="36" x2="{x-20}" y2="144" stroke="{ED}" stroke-width="2"/>')
    p.append(T(x,92,v,48,ACC if i==0 else TX,SANS,700,ls=-1,maxw=210))
    p.append(T(x,124,a,16,SUB,maxw=210)); p.append(T(x,148,b,16,MUT,maxw=210))
p.append('</svg>'); save('stats.svg',p)

# ---------- project cards ----------
def card(fname,kicker,title,lines,chips,big,biglabel,illus):
    MOBILE.append((fname,kicker,title,lines,chips,big,biglabel,illus))
    W,H=1000,320; p=open_svg(W,H)
    p.append(T(40,56,kicker,16,ACC,ls=1.5,maxw=480))
    p.append(T(40,104,title,34,TX,SANS,700,ls=-0.5,maxw=480))
    for i,l in enumerate(lines): p.append(T(40,142+i*26,l,17,SUB,SANS,maxw=490))
    x=40
    for c in chips:
        w=wm(c,16,1)+28
        p.append(f'<rect x="{x}" y="226" width="{w:.0f}" height="30" rx="15" fill="none" stroke="{ED}" stroke-width="2"/>')
        p.append(T(x+14,247,c,16,SUB,ls=1)); x+=w+10
    assert x<=530, (fname,x)
    p.append(T(40,292,big,26,ACC,SANS,700))
    p.append(T(40+ws(big,26,True)+14,291,biglabel,16,MUT,ls=1.5,maxw=420-ws(big,26,True)))
    p.append(f'<rect x="560" y="24" width="416" height="272" rx="12" fill="{PANEL}" stroke="{ED}" stroke-width="1.5"/>')
    p+=illus
    p.append('</svg>'); save(fname,p)

# Millennium: golden cross
random.seed(4); xs=list(range(584,956,4)); pr=[]; v=210
for i,_ in enumerate(xs):
    drift = 0.9 if i<35 else -1.6
    v+=random.gauss(drift,3.2); pr.append(v)
def ma(a,n): return [sum(a[max(0,i-n+1):i+1])/len(a[max(0,i-n+1):i+1]) for i in range(len(a))]
fast,slow=ma(pr,6),ma(pr,22)
cross=max(i for i in range(25,len(xs)) if fast[i-1]>=slow[i-1] and fast[i]<slow[i])
il=[ '<path d="M'+' L'.join(f'{x},{y:.0f}' for x,y in zip(xs,pr))+'" fill="none" stroke="#c8d3e6" stroke-opacity="0.35" stroke-width="1.2"/>',
     '<path d="M'+' L'.join(f'{x},{y:.0f}' for x,y in zip(xs,fast))+f'" fill="none" stroke="{ACC}" stroke-width="2"/>',
     '<path d="M'+' L'.join(f'{x},{y:.0f}' for x,y in zip(xs,slow))+f'" fill="none" stroke="{ACC2}" stroke-width="2"/>',
     f'<circle cx="{xs[cross]}" cy="{fast[cross]:.0f}" r="9" fill="none" stroke="{TX}" stroke-width="1.5"/>',
     T(584,56,'FAST MA',16,ACC), T(680,56,'SLOW MA',16,ACC2)]
card('p-millennium-x.svg','1ST OF 20 ON P&L · NOV 2026','Millennium × AmplifyME',
     ['Live trading sim, 20 teams picked from 500+.','Golden-cross trend-following, filtering false breaks;','cut size and tightened stops around macro news.'],
     ['TREND','RISK','LIVE SIM'],'1st/20','ON P&L',il)

# G-Research: lockout threshold
random.seed(9); il=[]
x0,x1,yb,yt=590,950,270,70
pts=[]
for i in range(41):
    t=i/40; th=0.78-0.55*t**1.6; pts.append((x0+t*(x1-x0), yb-th*(yb-yt)))
il.append('<path d="M'+' L'.join(f'{a:.0f},{b:.0f}' for a,b in pts)+f'" fill="none" stroke="{ACC}" stroke-width="2.5"/>')
for i in range(36):
    t=random.random(); r=random.random(); th=0.78-0.55*t**1.6
    x=x0+t*(x1-x0); y=yb-r*(yb-yt)
    il.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="4" fill="{ACC if r>th else "#c8d3e6"}" fill-opacity="{1 if r>th else 0.3}"/>')
il+= [T(590,56,'CLAIM ABOVE THE LINE',16,MUT,ls=1), T(950,288,'ROUNDS →',16,MUT,anchor='end',ls=1)]
card('p-gresearch.svg','1ST OF 40 · ROUND 1 · NOV 2026','G-Research challenge',
     ['Claim a reward and you are locked out for 15 rounds;','if two teams claim, nobody gets paid. One-pass','lockout DP plus opponent models from public state.'],
     ['PYTHON','DP','SIMULATION'],'29/30','SIMULATED GAMES WON',il)

# Poker: bit grid
il=[]; ranks='AKQJT98765432'; suits='♠♥♦♣'
lit={(0,0),(0,1),(1,0),(2,4),(0,3),(3,7),(0,2)}
gx,gy,c=622,92,24
for j,r in enumerate(ranks): il.append(T(gx+j*c+c/2-1,80,r,16,MUT,anchor='middle'))
for i,su in enumerate(suits):
    il.append(T(gx-16,gy+i*c+c-6,su,16,'#ff7a59' if su in '♥♦' else SUB,anchor='middle'))
    for j in range(13):
        on=(i,j) in lit
        il.append(f'<rect x="{gx+j*c+2}" y="{gy+i*c+2}" width="{c-4}" height="{c-4}" rx="3" fill="{ACC if on else "#c8d3e6"}" fill-opacity="{1 if on else 0.08}"/>')
il+= [T(600,236,'7 CARDS → 52-BIT MASK',16,SUB,ls=1), T(600,264,'RANK KEY → O(1) LOOKUP',16,MUT,ls=1)]
card('p-poker.svg','FINAL TABLE OF 200+ · IMPERIAL AI HACKATHON','Poker bot',
     ['8-max no-limit hold\'em agent under a 10 ms limit.','O(1) bitwise 7-card evaluator: 49,205 rank keys,','8,192 flush masks; Beta-Binomial opponent ranges.'],
     ['PYTHON','BITWISE','MONTE CARLO'],'<1 ms','2,000 EQUITY TRIALS',il)

# Aftershock: room allocation grid
random.seed(2); il=[T(590,56,'ROOMS · LIVE ALLOCATION',16,MUT,ls=1)]
for i in range(5):
    for j in range(8):
        x=592+j*46; y=74+i*38
        st=random.random()
        fill,op=(ACC,1) if (i,j)==(2,5) else (('#c8d3e6',0.35) if st<0.55 else ('#c8d3e6',0.08))
        il.append(f'<rect x="{x}" y="{y}" width="38" height="30" rx="4" fill="{fill}" fill-opacity="{op}"/>')
il.append(T(592,288,'■ HELD  ■ FULL  ■ FREE',16,MUT))
il[-1]=f'<text x="592" y="288" font-family="{MONO}" font-size="16"><tspan fill="{ACC}">■</tspan><tspan fill="{MUT}"> HELD   </tspan><tspan fill="#c8d3e6" fill-opacity="0.6">■</tspan><tspan fill="{MUT}"> FULL   </tspan><tspan fill="#c8d3e6" fill-opacity="0.25">■</tspan><tspan fill="{MUT}"> FREE</tspan></text>'
card('p-aftershock.svg','1ST · VOICE & VIDEO TRACK · BUILD CIRCUIT','Aftershock',
     ['Voice agents roll-call residents after an earthquake','in 25 languages. An atomic hold_room() in Postgres','stops double-booking while the allocator re-plans.'],
     ['TYPESCRIPT','SUPABASE','ELEVENLABS'],'340','RESIDENTS · 133 HOMES',il)

# Clawback: price gap bars
il=[T(590,56,'SAME PRODUCT, TWO PRICES',16,MUT,ls=1),
    f'<rect x="600" y="90" width="330" height="44" rx="6" fill="#c8d3e6" fill-opacity="0.35"/>', T(612,119,'YOU PAY',16,TX),
    f'<rect x="600" y="160" width="210" height="44" rx="6" fill="#c8d3e6" fill-opacity="0.12"/>', T(612,189,'NEW CUSTOMER',16,SUB),
    f'<line x1="810" y1="146" x2="930" y2="146" stroke="{ACC}" stroke-width="2"/><line x1="810" y1="140" x2="810" y2="152" stroke="{ACC}" stroke-width="2"/><line x1="930" y1="140" x2="930" y2="152" stroke="{ACC}" stroke-width="2"/>',
    T(870,240,'THE GAP',16,ACC,anchor='middle',ls=1), T(870,264,'FEE: 20% OF IT',16,MUT,anchor='middle')]
card('p-clawback.svg','NS27 ARCTIC EXPRESS · 1 OF 200 FROM 1,500+','Clawback',
     ['Shows loyal customers what new customers pay.','Keenable fetches prices, Claude extracts them and','code checks every quote word for word.'],
     ['NEXT.JS','CLAUDE','CREEM'],'139','COMMITS · TOP COMMITTER',il)

# mini cards
def mini(fname,kicker,title,lines,art,dx):
    MINIS.append((fname,kicker,title,lines,dx))
    # 490-wide card on a 500-wide canvas, so two of them fill a row with a 20px gutter
    W,H=490,190; p=open_svg(W,H)
    p[0]=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{-dx} 0 500 {H}" width="500" height="{H}">'
    p.append(T(28,46,kicker,16,ACC,ls=1,maxw=430)); p.append(T(28,84,title,26,TX,SANS,700,maxw=300))
    for i,l in enumerate(lines): p.append(T(28,118+i*24,l,16,SUB,SANS,maxw=300))
    p+=art; p.append('</svg>'); save(fname,p)
# kinetic ring: pose skeleton dots
sk=[(400,70),(400,96),(376,100),(424,100),(362,124),(438,118),(352,148),(452,104),(388,140),(412,140),(384,170),(416,170)]
bones=[(0,1),(1,2),(1,3),(2,4),(4,6),(3,5),(5,7),(1,8),(1,9),(8,10),(9,11)]
art=[f'<line x1="{sk[a][0]}" y1="{sk[a][1]}" x2="{sk[b][0]}" y2="{sk[b][1]}" stroke="#c8d3e6" stroke-opacity="0.4" stroke-width="2"/>' for a,b in bones]
art+=[f'<circle cx="{x}" cy="{y}" r="4" fill="{ACC if i==7 else "#c8d3e6"}"/>' for i,(x,y) in enumerate(sk)]
mini('mini-kinetic.svg','SNOWFLAKE · NOV 2026','kinetic-ring',['MediaPipe pose drives a three.js','boxing game. I added goalkeeper','difficulty, grades, replay tests.'],art,0)
# delay repay: clock
art=[f'<circle cx="400" cy="100" r="50" fill="none" stroke="#c8d3e6" stroke-opacity="0.4" stroke-width="2"/>',
     f'<path d="M400,100 L400,50 A50,50 0 0,1 450,100 Z" fill="{ACC}" fill-opacity="0.35"/>',
     f'<line x1="400" y1="100" x2="400" y2="60" stroke="{TX}" stroke-width="2"/><line x1="400" y1="100" x2="436" y2="100" stroke="{ACC}" stroke-width="2"/>',
     T(400,176,'+15 MIN',16,ACC,anchor='middle')]
mini('mini-delay.svg','CORGI CAFE HACK · NOV 2026','delay-repay-bot',['Reads e-ticket emails and','works out the Delay Repay','refund band for each trip.'],art,10)

# ---------- experience ----------
W,H=1000,380; p=open_svg(W,H)
rows=[('OCT 26 – NOW',"Queen's Tower Capital",'Quant trader/researcher · 1 of 8 first-years','+13.7%','IN 13 TRADING DAYS'),
      ('MAR – SEP 26','NewDay','AI · ML · data engineering intern','6k+','ACCOUNTS SCORED DAILY'),
      ('DEC 25 – JUN 26','A* AI','Lead AI developer · team of 15','10k+','USERS · £5K+ MRR')]
p.append(f'<line x1="56" y1="60" x2="56" y2="280" stroke="{ED}" stroke-width="2"/>')
for i,(d,org,role,v,l) in enumerate(rows):
    y=64+i*112
    if i==0: p.append(pulse(56,y-6,ACC,5))
    else: p.append(f'<circle cx="56" cy="{y-6}" r="5" fill="{PANEL}" stroke="#c8d3e6" stroke-width="2"/>')
    p.append(T(84,y,d,16,MUT,ls=1))
    p.append(T(84,y+34,org,26,TX,SANS,700,maxw=420)); p.append(T(84,y+60,role,17,SUB,SANS,maxw=560))
    p.append(T(960,y+30,v,30,ACC if i==0 else TX,SANS,700,anchor='end')); p.append(T(960,y+56,l,16,MUT,anchor='end',ls=1))
    if i<2: p.append(f'<line x1="84" y1="{y+82}" x2="960" y2="{y+82}" stroke="{ED}" stroke-width="1"/>')
p.append('</svg>'); save('experience-rows.svg',p)

# ---------- footer ----------
W,H=1000,300; p=open_svg(W,H)
p.append(T(40,52,'TOOLBOX',16,MUT,ls=2))
tools=['PYTHON','TYPESCRIPT','SQL','REACT','NEXT.JS','POSTGRES','SUPABASE','AWS','DOCKER','SNOWFLAKE','AIRFLOW','LIGHTGBM','PANDAS','SAGEMAKER','HASKELL']
x,y=40,70
for t in tools:
    w=wm(t,16,1)+28
    if x+w>960: x=40; y+=42
    p.append(f'<rect x="{x}" y="{y}" width="{w:.0f}" height="30" rx="15" fill="none" stroke="{ED}" stroke-width="2"/>'); p.append(T(x+14,y+21,t,16,SUB,ls=1)); x+=w+10
y+=72
p.append(T(40,y,'ASK ME ABOUT',16,MUT,ls=2)); p.append(T(220,y,'optimal stopping · O(1) hand evaluators · ML in prod · RAG evals',16,SUB,maxw=740))
y+=30
p.append(T(40,y,'OFF SCREEN',16,MUT,ls=2)); p.append(T(220,y,'Zetamac 80 · cricket & football 1st XI · PokerSoc · surfing',16,SUB,maxw=740))
y+=44
p.append(f'<text x="40" y="{y}" font-family="{MONO}" font-size="16" fill="{TX}" letter-spacing="2">CURRENTLY · <tspan fill="{SUB}">BUILDING SYSTEMATIC STRATEGIES AT QTC</tspan></text>')
p.append(f'<rect x="{40+wm("CURRENTLY · BUILDING SYSTEMATIC STRATEGIES AT QTC",16,2)+6:.0f}" y="{y-15}" width="10" height="18" fill="{ACC}"><animate attributeName="opacity" values="1;0;1" dur="1.1s" repeatCount="indefinite"/></rect>')
assert y<H-20
p.append('</svg>'); save('footer.svg',p)
# ---------- phone versions (500 wide, served under 600px by <picture>) ----------
def wrap(t,sz,maxw):
    out=['']
    for w in t.split():
        c=(out[-1]+' '+w).strip()
        if ws(c,sz)<=maxw: out[-1]=c
        else: out.append(w)
    return out
def chiprow(p,items,x0,y,right):
    x=x0
    for c in items:
        w=wm(c,16)+24
        if x+w>right: x=x0; y+=40
        p.append(f'<rect x="{x:.0f}" y="{y}" width="{w:.0f}" height="30" rx="15" fill="none" stroke="{ED}" stroke-width="2"/>')
        p.append(T(round(x+12),y+21,c,16,SUB)); x+=w+8
    return y+30
# hero
random.seed(7); W,H=500,360
p=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
   f'<defs><clipPath id="c"><rect x="1" y="1" width="{W-2}" height="{H-2}" rx="16"/></clipPath></defs><g clip-path="url(#c)"><rect width="{W}" height="{H}" fill="{BG}"/>']
def walk(mu,sd):
    y=270; pts=[(20,y)]
    for i in range(48): y+=random.gauss(mu,sd); pts.append((20+(i+1)*10,y))
    return pts
def line(pts): return '<path d="M'+' L'.join(f'{a:.0f},{b:.0f}' for a,b in pts)
for k in range(90): p.append(line(walk(0,3.6))+'" fill="none" stroke="#c8d3e6" stroke-opacity="0.12" stroke-width="1"/>')
pts=walk(-1.5,1.8); p.append(line(pts)+f'" fill="none" stroke="{ACC}" stroke-width="3"/>'+pulse(pts[-1][0]-8,pts[-1][1])+'</g>')
p.append(f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="16" fill="none" stroke="{ED}" stroke-width="2"/>')
p.append(T(30,46,'LONDON · COMPUTING @ IMPERIAL',17,MUT)); p.append(T(30,108,'Naman Tiwari',56,TX,SANS,700,ls=-1))
p.append(T(30,144,'Quant trader. Queen\'s Tower Capital',23,TX,SANS)); p.append(T(30,174,'and hackathon builder',23,SUB,SANS))
p.append('</svg>'); save('hero-paths-sm.svg',p)
# stats
W,H=500,310; p=open_svg(W,H)
for i,(v,a,b) in enumerate(stats):
    x=30+(i%2)*236; y=74+(i//2)*146
    p+=[T(x,y,v,46,ACC if i==0 else TX,SANS,700,ls=-1),T(x,y+32,a,17,SUB,maxw=216),T(x,y+56,b,17,MUT,maxw=216)]
p.append(f'<line x1="30" y1="155" x2="470" y2="155" stroke="{ED}" stroke-width="2"/></svg>'); save('stats-sm.svg',p)
# project cards
for fname,kicker,title,lines,chips,big,biglabel,illus in MOBILE:
    body=[T(30,48,kicker,16,ACC,maxw=445),T(30,94,title,34,TX,SANS,700,ls=-0.5,maxw=450)]
    y=130
    for l in wrap(' '.join(lines),20,455): body.append(T(30,y,l,20,SUB,SANS)); y+=29
    y=chiprow(body,chips,30,y-8,474)+42
    body+=[T(30,y,big,30,ACC,SANS,700),T(30+ws(big,30,True)+14,y-1,biglabel,17,MUT)]
    y+=24
    body.append(f'<g transform="translate({42-560},{y-24})"><rect x="560" y="24" width="416" height="272" rx="12" fill="{PANEL}" stroke="{ED}" stroke-width="1.5"/>'+'\n'.join(illus)+'</g>')
    p=open_svg(500,y+272+28); p+=body; p.append('</svg>'); save(fname.replace('.svg','-sm.svg'),p)
# small cards, still two to a row
for fname,kicker,title,lines,dx in MINIS:
    W,H=244,250; p=open_svg(W,H)
    p[0]=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{-dx*0.6:.0f} 0 250 {H}" width="250" height="{H}">'
    p+=[T(18,36,kicker.split(' · ')[0],16,ACC),T(18,70,title,25,TX,SANS,700,maxw=222)]
    for i,l in enumerate(wrap(' '.join(lines),18,222)): p.append(T(18,102+i*25,l,18,SUB,SANS)); assert 102+i*25<H-14,(fname,i)
    p.append('</svg>'); save(fname.replace('.svg','-sm.svg'),p)
# experience
W,H=500,500; p=open_svg(W,H)
for i,(d,org,role,v,l) in enumerate(rows):
    y=50+i*158
    p+=[T(30,y,d,17,MUT),T(30,y+36,org,30,TX,SANS,700),T(30,y+66,role,20,SUB,SANS),
        T(30,y+104,v,28,ACC if i==0 else TX,SANS,700),T(30+ws(v,28,True)+14,y+103,l,17,MUT)]
    if i<2: p.append(f'<line x1="30" y1="{y+126}" x2="470" y2="{y+126}" stroke="{ED}" stroke-width="2"/>')
p.append('</svg>'); save('experience-rows-sm.svg',p)
# toolbox
body=[T(30,48,'TOOLBOX',17,MUT)]; y=chiprow(body,tools,30,68,474)+44
for head,txt in [('ASK ME ABOUT','optimal stopping, O(1) hand evaluators, ML in production, RAG evals'),('OFF SCREEN','Zetamac 80, cricket & football 1st XI, PokerSoc, surfing'),('CURRENTLY','Building systematic strategies at QTC')]:
    body.append(T(30,y,head,17,MUT)); y+=28
    for l in wrap(txt,20,450): body.append(T(30,y,l,20,TX,SANS)); y+=28
    y+=16
p=open_svg(500,y-10); p+=body; p.append('</svg>'); save('footer-sm.svg',p)
print('ok')