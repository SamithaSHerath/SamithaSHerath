"""Build lightweight, self-contained SVG images. Standard library only."""
from pathlib import Path
from xml.sax.saxutils import escape
import math
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'assets'/'nova-v3'; OUT.mkdir(parents=True,exist_ok=True)
W=1000
NAVY='#0b1526'; CARD='#122139'; EDGE='#3b5274'; LINE='#283b58'; WHITE='#eef4ff'; SUB='#b6c7df'; BLUE='#83d0ff'; ROSE='#ffa9d2'; LILAC='#c7b7ff'
def text(x,y,s,size=20,color=WHITE,weight=400,anchor='start',mono=False):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{weight}" text-anchor="{anchor}"'+(' font-family="monospace"' if mono else '')+'>'+escape(s)+'</text>'
def rect(x,y,w,h,fill=CARD,stroke=EDGE,r=12,sw=1.4):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def line(x,y,x2,y2,c=LINE,sw=1):return f'<path d="M{x} {y}L{x2} {y2}" fill="none" stroke="{c}" stroke-width="{sw}"/>'
def circle(x,y,r,fill): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}"/>'
def anim(attr,values,dur,extra=''):return f'<animate attributeName="{attr}" values="{values}" dur="{dur}s" repeatCount="indefinite" {extra}/>'
def heading(s,y=89,x=25,size=32):return text(x,y,s,size,'url(#shine)',700)
def panel(h,section,accent=BLUE):
    return rect(1,1,998,h-2,'url(#panel)',EDGE,21,1.7)+f'<rect x="2" y="2" width="996" height="{h-4}" rx="20" fill="url(#dots)" opacity=".27"/>'+circle(30,26,4,accent)+text(43,31,'SS / SOFTWARE ENGINEERING',12,SUB,400,mono=True)+text(975,31,section,12,SUB,400,'end',True)+line(25,44,975,44)+line(25,44,105,44,accent,2)
def progress(h,accent=BLUE):
    return line(25,h-12,975,h-12)+f'<g class="motion"><path d="M0 0h40" stroke="{accent}" stroke-width="2" stroke-linecap="round"/><circle cx="40" cy="0" r="2.5" fill="{ROSE}"/><animateTransform attributeName="transform" type="translate" values="25 {h-12};935 {h-12};25 {h-12}" dur="6s" repeatCount="indefinite" calcMode="spline" keySplines=".42 0 .58 1;.42 0 .58 1" keyTimes="0;.5;1"/></g>'
DEFS='''<defs><linearGradient id="panel" x1="0" y1="1" x2="1" y2="0"><stop stop-color="#0b1526"/><stop offset="1" stop-color="#14233b"/></linearGradient><pattern id="dots" width="24" height="24" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r=".7" fill="#466081"/></pattern><linearGradient id="shine" x1="0" x2="1" y1="0" y2="0"><stop stop-color="#eef4ff"/><stop offset=".48" stop-color="#83d0ff"><animate attributeName="offset" values=".22;.78;.22" dur="5s" repeatCount="indefinite"/></stop><stop offset="1" stop-color="#ffa9d2"/></linearGradient><linearGradient id="name" x1="0" x2="1"><stop stop-color="#eef4ff"><animate attributeName="stop-color" values="#eef4ff;#83d0ff;#eef4ff" dur="6s" repeatCount="indefinite"/></stop><stop offset=".58" stop-color="#83d0ff"/><stop offset="1" stop-color="#ffa9d2"><animate attributeName="stop-color" values="#ffa9d2;#c7b7ff;#ffa9d2" dur="6s" repeatCount="indefinite"/></stop></linearGradient></defs>'''
def svg(body,h,label,w=W):return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(label)}"><title>{escape(label)}</title>{DEFS}<g font-family="Arial, Helvetica, sans-serif">{body}</g></svg>'
def write(name,body,h,label,w=W): (OUT/f'{name}.svg').write_text(svg(body,h,label,w),encoding='utf-8')
def group(x,y,body):return f'<g transform="translate({x} {y})">{body}</g>'
def typing(x,y,s,size=15,dur=7,fullwidth=None):
    # Monospace text: clip width advances in discrete character steps, then reverses.
    cw=size*.602; width=fullwidth or math.ceil(len(s)*cw); uid=f'type{x}_{y}'; vals=';'.join(str(round(width*i/len(s),2)) for i in list(range(len(s)+1))+list(range(len(s)-1,-1,-1)))
    return f'<defs><clipPath id="{uid}"><rect x="{x}" y="{y-size}" width="0" height="{size+7}">{anim("width",vals,dur,"calcMode=\"discrete\"")}</rect></clipPath></defs><g clip-path="url(#{uid})">{text(x,y,s,size,WHITE,400,mono=True)}</g><rect x="{x}" y="{y-size+2}" width="5" height="{size}" rx="1.5" fill="{ROSE}">{anim("x",";".join(str(round(x+width*i/len(s),2)) for i in list(range(len(s)+1))+list(range(len(s)-1,-1,-1))),dur,"calcMode=\"discrete\"")}</rect>'
# Hero and About are a single image: their gap is fixed at 8 design pixels.
h=365; hero=panel(h,'01 / PROFILE',BLUE)+text(30,76,'DESIGN / DEVELOP / DELIVER',14,BLUE,400,mono=True)+text(29,150,'Samitha',68,'url(#name)',700)+text(29,222,'Sandeepani',68,'url(#name)',700)+text(32,267,'IT Student @ NIBM',26,LILAC,700)+text(32,298,'Aspiring Software Engineer',22,SUB)+rect(30,323,537,27,'#0a1322',EDGE,6)+text(42,341,'$ whoami',13,BLUE,400,mono=True)+typing(140,341,'learning / building / improving',13,8)+text(968,345,'BUILD MODE',12,BLUE,400,'end',True)
cx,cy=788,196
hero+=f'<g transform="translate({cx} {cy})"><circle r="132" fill="none" stroke="#405b84" stroke-dasharray="2 8"/><circle r="114" fill="#10213a" fill-opacity=".45" stroke="#426c95"/><circle r="99" fill="none" stroke="{BLUE}" stroke-opacity=".55"/>'
for ry in (26,52,78):hero+=f'<ellipse rx="99" ry="{ry}" fill="none" stroke="#6ca8c9" stroke-opacity=".50"/>'
for rx in (31,64,87):hero+=f'<ellipse rx="{rx}" ry="99" fill="none" stroke="#6ca8c9" stroke-opacity=".55">{anim("rx",f"{rx};{max(8,99-rx)};{rx}",8)}</ellipse>'
for i,(rot,c) in enumerate([(-35,BLUE),(37,LILAC),(89,ROSE)]):
    hero+=f'<g transform="rotate({rot})"><ellipse rx="143" ry="48" fill="none" stroke="{c}" stroke-opacity=".35"/><g><circle r="8" fill="{c}" opacity=".15"/><circle r="4" fill="{c}"/><animateMotion path="M143 0 A143 48 0 1 1 -143 0 A143 48 0 1 1 143 0" dur="{5+i*1.5}s" repeatCount="indefinite" begin="-{i}s"/></g></g>'
hero+=rect(-33,-25,66,50,'#14243d',LILAC,8,1.5)+text(0,12,'SS',34,'url(#name)',700,'middle')+'</g>'
about=panel(255,'02 / ABOUT',LILAC)+heading('About me')+rect(25,103,950,131)+text(44,132,"I'm Samitha Sandeepani, an IT student at the National Institute of Business Management",21)+text(44,159,'(NIBM), Sri Lanka, interested in software engineering and full-stack development.',21)+text(44,195,'I enjoy working across user interfaces, application logic and databases to build practical,',21,SUB)+text(44,222,'maintainable applications.',21,SUB)+progress(255,LILAC)
write('intro',hero+group(0,h+8,about),h+8+255+8,'Samitha Sandeepani — profile and about me')
def sync_value(x,y,s):
    # Same normalized phase for every row; static fallback is fully readable.
    width=math.ceil(len(s)*16*.602)+4
    uid=f'value{y}'
    n=len(s)
    fractions=[i/n for i in range(n+1)]+[1]+[i/n for i in range(n-1,-1,-1)]
    times=[.34*i/n for i in range(n+1)]+[.66]+[.66+.34*(n-i)/n for i in range(n-1,-1,-1)]
    widths=';'.join(f'{width*f:.3f}' for f in fractions)
    keys=';'.join(f'{t:.6f}' for t in times)
    reveal=f'<animate attributeName="width" values="{widths}" keyTimes="{keys}" dur="8s" repeatCount="indefinite" calcMode="discrete"/>'
    return f'<defs><clipPath id="{uid}"><rect x="{x}" y="{y-17}" width="{width}" height="24">{reveal}</rect></clipPath></defs><g clip-path="url(#{uid})">{text(x,y,s,16,WHITE,400,mono=True)}</g>'

# Terminal: all four value lines type and delete together.
terminal=panel(260,'03 / TERMINAL',ROSE)+rect(25,55,950,187,'#081322',EDGE,12)
for x,c in [(45,ROSE),(63,'#f2c4a5'),(81,LILAC)]:terminal+=circle(x,72,5,c)
terminal+=text(500,77,'samitha@dev ~ profile',13,SUB,400,'middle',True)+line(25,88,975,88)+text(44,114,'$',16,BLUE,400,mono=True)+typing(65,114,'cat profile.txt',16,6)
for i,(k,v) in enumerate([('education','IT Student at NIBM, Sri Lanka'),('focus','Software Engineering & Full-Stack Development'),('approach','Build practical software. Learn continuously.'),('goal','Create reliable, maintainable applications.')]):
    y=143+i*26;terminal+=text(44,y,k,15,LILAC,400,mono=True)+text(182,y,':',15,SUB,400,mono=True)+sync_value(202,y,v)
terminal+=progress(260,ROSE);write('terminal',group(0,5,terminal),273,'Animated developer terminal')
for name in ('terminal-text','terminal-sync-v33'):
    (OUT/f'{name}.svg').write_bytes((OUT/'terminal.svg').read_bytes())
    (ROOT/'docs'/'media').mkdir(parents=True,exist_ok=True)
    (ROOT/'docs'/'media'/f'{name}.svg').write_bytes((OUT/'terminal.svg').read_bytes())
(ROOT/'docs'/'media'/'terminal.svg').write_bytes((OUT/'terminal.svg').read_bytes())
# Skills and tool cards
tech=[('C#','C#','Programming'),('Py','Python','Programming'),('Jv','Java','Programming'),('C','C','Programming'),('DB','SQL','Database'),('JS','JavaScript','Web'),('</>','HTML','Web'),('#','CSS','Web'),('Rx','React','UI library'),('php','PHP','Web')]
stack=panel(301,'04 / STACK',BLUE)+heading('Technical toolkit')+text(975,84,'LANGUAGES / FRAMEWORKS / DATA',12,SUB,400,'end',True)
for i,(abbr,name,kind) in enumerate(tech):
    x=25+(i%5)*191;y=104+(i//5)*83; c=[BLUE,LILAC,ROSE][i%3]
    stack+=rect(x,y,181,74)+f'<rect x="{x}" y="{y}" width="181" height="74" rx="12" fill="none" stroke="{c}" stroke-width="1.6" opacity=".12">{anim("opacity",".12;.85;.12",5, f"begin=\"-{i*.5}s\"")}</rect>'+rect(x+10,y+10,38,36,'#20334d',LINE,7)+text(x+29,y+33,abbr,13,c,700,'middle',True)+text(x+55,y+26,name,17,WHITE,700)+text(x+55,y+44,kind,13,SUB)+line(x+11,y+63,x+169,y+63)
stack+=text(25,280,'CONTINUOUS LEARNING',12,SUB,400,mono=True)+text(975,280,'10 TECHNOLOGIES',12,SUB,400,'end',True)
write('stack',group(0,5,stack),314,'Technical toolkit: ten technologies')
tools=panel(362,'05 / STACK DETAILS',LILAC)+heading('Development toolkit')
for i,(a,b) in enumerate([('Programming','C#  ·  Python  ·  Java  ·  C'),('Web development','HTML  ·  CSS  ·  JavaScript  ·  React  ·  PHP'),('Databases','SQL  ·  MySQL  ·  SQL Server'),('Desktop development','C#  ·  .NET  ·  WPF'),('Development tools','Git  ·  GitHub  ·  Visual Studio  ·  VS Code  ·  IntelliJ IDEA')]):
    y=103+i*46;tools+=rect(25,y,950,39)+rect(35,y+6,35,27,'#20334d',LINE,6)+text(52,y+25,f'{i+1:02}',13,LILAC,400,'middle',True)+text(83,y+25,a,19,WHITE,700)+text(335,y+25,b,19,SUB)
tools+=progress(362,LILAC);write('toolkit',group(0,5,tools),375,'Development toolkit')
projects=panel(321,'06 / PROJECTS',ROSE)+heading('Project portfolio')
for i,(a,b) in enumerate([('DESKTOP','Database-driven applications'),('WEB','Full-stack development'),('MOBILE','Application development')]):
    x=25+i*320;projects+=rect(x,103,310,71)+text(x+13,126,a,14,[BLUE,LILAC,ROSE][i],700)+text(x+13,153,b,18)
projects+=rect(25,185,950,81)+text(43,210,'Current coursework focus',21,WHITE,700)+text(43,234,'Object-oriented programming, database-connected desktop applications, role-based access',19,SUB)+text(43,257,'and real-world software requirements.',19,SUB)+text(25,292,'EXPLORE MY PUBLIC REPOSITORIES  →',17,'url(#shine)',700)+progress(321,ROSE);write('projects',group(0,5,projects),334,'Project portfolio')
git=panel(218,'07 / VERSION CONTROL',BLUE)+heading('Git & engineering workflow')
for i,s in enumerate(['Branch','Commit','Review','Merge','Deliver']):
    x=25+i*192;c=[BLUE,LILAC,ROSE][i%3];git+=rect(x,104,164,55)+f'<rect x="{x}" y="104" width="164" height="55" rx="12" fill="none" stroke="{c}" opacity=".15" stroke-width="2">{anim("opacity",".15;1;.15",5,f"begin=\"-{i}s\"")}</rect>'+text(x+82,138,s,21,c,700,'middle')
    if i<4:git+=text(x+178,138,'→',17,SUB,700,'middle')
git+=text(25,186,'Version control  ·  Clear commit history  ·  Branching  ·  Collaboration',20,SUB)+progress(218);write('git',group(0,5,git),231,'Git engineering workflow')
activity=panel(112,'08 / LIVE ACTIVITY',BLUE)+heading('GitHub activity')+text(975,83,'DAILY REFRESH / GITHUB ACTIONS',13,BLUE,400,'end',True);write('activity',group(0,5,activity),120,'GitHub activity')
connect=panel(183,'09 / CONNECT',ROSE)+heading("Let's connect")+text(25,123,"I'm interested in collaborating, learning from other developers and growing my practical",21,SUB)+text(25,150,'software engineering experience.',21,SUB)+progress(183,ROSE);write('connect',group(0,5,connect),193,'Let’s connect')
for name,label,value,accent,abbr in [('email','EMAIL','samithasdissanayake@gmail.com',ROSE,'@'),('github','GITHUB','@SamithaSHerath',BLUE,'<>')]:
    body=rect(1,1,488,86,'url(#panel)',EDGE,14)+rect(14,14,52,58,'#20334d',LINE,9)+text(40,50,abbr,22,accent,400,'middle',True)+text(80,30,label,13,accent,700)+text(80,56,value,19,WHITE,700)+text(466,51,'→',23,accent,700,'middle');write(name,body,92,label+' '+value,490)
footer=panel(142,'10 / SIGN OFF',LILAC)+heading('BUILD WITH PURPOSE.',89,25,29)+text(25,114,'Learn with curiosity / Improve with consistency',19,SUB)+progress(142,LILAC);write('footer',group(0,5,footer),155,'Build with purpose')
