"""Comparative diagram, north up. Coordinates are illustrative, not measurements."""
import math
def plan(i):
    k=19 if i in (0,20) else i
    ink='#194545'; pale='#fdfaf0'; rust='#b64924'; wash='#f5d4af'; fine='#71918a'
    a=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 500" fill="none" stroke-linejoin="round"><defs><pattern id="h" width="9" height="9" patternUnits="userSpaceOnUse"><path d="M0 9L9 0" stroke="#bf592f" stroke-width="1.5" opacity=".55"/></pattern></defs>']
    def line(d,c=ink,w=2,f='none',dash=''):
        a.append(f'<path d="{d}" stroke="{c}" stroke-width="{w}" fill="{f}" stroke-dasharray="{dash or "none"}"/>')
    def box(x,y,w,h,f=pale,c=ink,b=4,d=''):
        line(f'M{x} {y}h{w}v{h}h-{w}Z',c,b,f,d)
    def poly(x,y,r,n=8,c=ink,b=2,f=pale):
        p=[(x+r*math.cos((2*j+1)*math.pi/n),y+r*math.sin((2*j+1)*math.pi/n)) for j in range(n)]
        line('M'+'L'.join('%.2f %.2f'%t for t in p)+'Z',c,b,f)
        return p
    def pier(x,y,r=6,c=ink):
        poly(x,y,r,8,c,1,c);poly(x,y,r*.45,8,pale,.7,c)
    def bays(x,y,n,w,h,c=ink,vertical=False):
        for j in range(n):
            X=x+(0 if vertical else j*w);Y=y+(j*h if vertical else 0)
            line(f'M{X} {Y}l{w} {h}m0 -{h}l-{w} {h}',fine,1)
            box(X,Y,w,h,'none',fine,.8)
            for u,v in [(X,Y),(X+w,Y+h),(X+w,Y),(X,Y+h)]:pier(u,v,4,c)
    def label(x,y,s,clr=ink):
        a.append(f'<text x="{x}" y="{y}" text-anchor="middle" fill="{clr}" font-family="Arial,sans-serif" font-size="14" font-weight="600" letter-spacing="1.6">{s}</text>')
    def focus(x,y,w,h):
        box(x,y,w,h,'url(#h)',rust,3)
    if k>=3:
        # West front with paired lateral wings until the later Middle Ages
        for top in [True,False]:
            y=108 if top else 290
            if top and k>=12:
                line('M110 170V108H198V170',rust if i==12 else fine,2,'none','6 6')
                label(154,93,'LOST WING',rust if i==12 else fine)
                continue
            box(110,y,88,102,wash if i==3 else pale)
            bays(110,y,2,88,51,vertical=True)
            for x in (110,198):pier(x,108 if top else 392,12)
            if not top:
                line('M198 322H238V383H198',ink,4,pale)
                bays(198,322,1,40,61)
        box(110,206,88,88,wash if i==3 else pale)
        for x in (110,198):
            for y in (206,294):pier(x,y,12)
        if k>=11:poly(154,250,35,8,rust if i==11 else ink,4,wash if i==11 else pale)
        if k>=4:
            box(24,214,86,72,wash if i==4 else pale,rust if i==4 else ink)
            bays(24,214,2,43,72)
            line('M24 238V262M110 238V262',pale,6)
            label(65,313,'PORCH')
    start=198 if k>=2 else 548
    east=788 if k<5 else 956
    box(start,170,east-start,160,pale)
    if k<5:
        line('M788 170A80 80 0 0 1 788 330',ink,4,pale)
        line('M788 210A40 40 0 0 1 788 290',ink,2)
        line('M788 173V327',pale,6)
    for y in (35,330):
        box(548,y,160,135,wash if i==2 else pale)
        sy=170 if y==35 else 330
        line(f'M551 {sy}h154',pale,6)
        for x in (548,668):bays(x,y,4,40,33.75,vertical=True)
        for x in (548,708):
            for j in range(5):box(x-6,y+j*33.75-3,12,6,ink,ink,1)
    if i==1:
        box(550,171,235,158,wash,'none',0)
        label(305,245,'EAST END IN USE',rust)
        line('M393 240H506L585 252',rust,1.5)
        for y in (33,330):box(540,y,174,137,'#f8f6efd9','none',0)
    if 2<=k<8:
        for y in (170,290):bays(548,y,1,40,40)
    if i==2:box(201,173,347,154,wash,'none',0)
    if i==5:box(789,173,164,154,wash,'none',0)
    if i==9:box(708,173,82,154,wash,'none',0)
    if k>=2:
        for y in (170,290):bays(198,y,12,350/12,40)
        for j in range(13):
            x=198+j*350/12
            for y in (170,330):
                box(x-3,y-7,6,14,ink,ink,1)
                if j<12:line(f'M{x+7} {y}h15',pale,2)
            for y in (210,290):pier(x,y,7 if j%2==0 else 5)
        label(372,255,'NAVE')
    for y in (170,290):
        bays(708,y,3,80/3,40)
        if k>=5:bays(788,y,6,28,40)
        for j in range(7 if k>=5 else 1):
            x=788+28*j;box(x-4,160 if y==170 else 326,8,14,ink,ink,1)
    if k>=5:
        for x in range(788,956,28):
            line(f'M{x} 210l28 80m0 -80l-28 80',fine,.85)
        box(796,236,151,28,pale,'none',0);label(872,255,'PRESBYTERY')
    if k<7:
        box(588,210,80,80,wash if i==1 else pale,ink,3)
        for x in (588,668):
            for y in (210,290):pier(x,y,10)
    elif k==7:
        focus(584,206,88,88)
        line('M592 217L665 283M665 217L592 283',rust,5)
    else:
        c=rust if i in (8,9,16,17) else ink
        p=poly(628,250,86.6,8,c,3,wash if i in (8,9) else pale)
        if k>=9:
            q=poly(628,250,39,8,c,2)
            for j,(x,y) in enumerate(p):
                for n in [j]:
                    u,v=q[n];line(f"M{x} {y}L{u} {v}",c,1.8)
            poly(628,250,30,8,c,1)
        for x,y in p:pier(x,y,8,c)
    if k>=6:
        c=rust if i in (6,10) else ink
        if k<10:
            box(732,37,200,92,'url(#h)',rust,2,'7 6')
            box(755,69,154,27,pale,'none',0)
        else:
            box(708,86,24,22,pale,ink,3)
            box(732,37,200,92,wash if i==10 else pale,c)
            bays(732,37,5,40,92,c)
            for x in range(732,933,40):
                for y in (37,129):box(x-4,y-8,8,16,c,c,1)
            box(755,69,154,27,wash if i==10 else pale,'none',0)
        label(832,88,'LADY CHAPEL',c)
    if k>=12:
        for y,t in [(170,12),(290,13)]:
            if k>=t:
                c=rust if i==t else ink
                box(916,y,40,40,wash if i==t else pale,c,3)
                poly(936,y+20,15,8,c,1.5)
                for j in range(4):line(f'M936 {y+20}l{17*(-1)**j} {17*(-1)**(j//2)}',c,1)
    if i==14:line('M830 227h50',rust,6);line('M845 217l20 20m0 -20l-20 20',rust,3)
    if i==15:focus(542,28,47,43)
    if i==16:focus(788,173,164,36)
    if k>=17:
        for y in (213,272):
            for x in range(701,787,9):box(x,y,7,15,rust if i==17 else ink,'none',0)
    if i==17:box(209,218,330,64,'none',rust,2,'5 4')
    if i==18:
        line('M201 166H543V30H713V166H961V334H713V470H543V334H201',rust,3,'none','8 4')
    if k >= 19:
        if i == 19:
            box(848, 129, 24, 41, wash, rust, 4)
        else:
            box(848, 129, 24, 41)
    if i in (0,20):
        label(370,137,'WEST TOWER');line('M302 132H154V210',fine,1.5)
        label(407,402,'OCTAGON');line('M460 397H493L568 311',fine,1.5)
    return ''.join(a)+'</svg>'
