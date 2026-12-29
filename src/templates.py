from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.units import mm
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
import numpy as np
for n,a in [('R',''),('B','-Bold')]:pdfmetrics.registerFont(TTFont(n,'/usr/share/fonts/truetype/dejavu/DejaVuSans'+a+'.ttf'))
c=Canvas('docs/CaseFit_R7.pdf',pagesize=A4)
c.setTitle('B60 • Meshify 3 XL • Full-size fit checks')
ink='#15374b';teal='#00736a';gray='#526575';orange='#b54617';light='#dfeeee';ice='#f1f6f7';blue='#375b9b'
def txt(x,y,t,size=9,b=0,col=ink,al=0):
 c.setFillColor(HexColor(col));c.setFont('B' if b else 'R',size)
 w=pdfmetrics.stringWidth(t,'B' if b else 'R',size)/mm
 assert x-w*al>=4 and x+w*(1-al)<206,(x,y,t,w)
 c.drawString((x-w*al)*mm,y*mm,t)
def line(a,b,d,e,col=ink,th=.22,dash=0):
 c.setStrokeColor(HexColor(col));c.setLineWidth(th*mm);c.setDash([4,3] if dash else []);c.line(a*mm,b*mm,d*mm,e*mm)
def box(x,y,w,h,fill=None,col=ink,th=.25):
 c.setStrokeColor(HexColor(col));c.setLineWidth(th*mm);c.setDash([])
 if fill:c.setFillColor(HexColor(fill))
 c.rect(x*mm,y*mm,w*mm,h*mm,stroke=1,fill=int(bool(fill)))
def dot(x,y,r,col=ink):
 c.setDash([]);c.setLineWidth(.2*mm);c.setStrokeColor(HexColor(col));c.circle(x*mm,y*mm,r*mm)
def head(n,s):
 txt(10,283,s,14,1);txt(200,284,'B60   /   R7     •     0'+str(n),9,1,teal,1)
 txt(10,276,'A4 at 100%   •   Verify the 100 mm line before cutting. Unplug the PC and remove all templates before power-up.',8.8,0,gray)
 line(10,11,110,11);line(10,9,10,13);line(110,9,110,13);txt(60,13,'100 mm',8,1,ink,.5)
 txt(200,10,'MESHIFY 3 XL    /    TL-B12W    /    ALL SIZES IN MM',7.2,1,gray,1)
def paras(x,y,seq):
 for title,body in seq:
  txt(x,y,title,9,1,teal);y-=5.1
  for t in body.split('|'):txt(x,y,t,8.1);y-=4.45
  y-=5
 return y
P=81.28
head(1,'Fan and rail clearance')
x=75;y=22
box(x-63.5,y,127,248,None,ink,.42)
for i,h in enumerate([y+60,y+60+42+P]):
 box(x-60,h-60,120,120,ice,gray)
 dot(x,h,56,'#a1c7c4');dot(x,h,2,teal)
 for dx in (-52.5,52.5):
  for dy in (-52.5,52.5):dot(x+dx,h+dy,2.25)
 txt(x,h+24,['LOWER    /    120 × 120','UPPER    /    120 × 120'][i],12,1,teal,.5)
 txt(x,h+16,'Fan centre',8.5,0,gray,.5)
 line(x,h+13,x,h+3,gray)
 g=h+(6 if i==0 else -36)
 line(x-60,g,x+60,g,orange,.4,1);line(x-25.5,g-4,x-25.5,g+4,orange,.65)
 txt(x+49,g+2,'GPU '+('2' if i==0 else '1')+' centre',8.8,1,orange,1)
 txt(x-25.5,g-8,'Glass-side metal edge',7.6,1,orange,.5)
txt(x-42,258,'GLASS',8,1);txt(x+42,258,'BOARD',8,1,ink,1)
txt(x,29,'Measure floor gap H below this edge',8.6,1,teal,.5)
paras(144,264,[('01   Cut the outline','The 127 × 248 rectangle|allows for both rails. View|from the front fans looking|back towards the cards.|Hold the sheet square to|the card lengths.'),('02   Align the marks','Project the upper B60|centre onto the top orange|line. The small cross marks|its glass-side metal edge.|Use the same references|for the lower card.'),('03   Check spacing','The lower card is assumed|81.28 below the upper.|If the spacing differs, hold|the lower edge fixed and|move the upper fan by the|difference. The two rails|allow 80–86 card pitch.'),('04   Sweep for hoses','Measure from the bare|GPU tail towards the front.|Try the sheet at 110, 140.4|and 146.4. Allow space for|bolts, legs, cables and the|closed glass panel.'),('05   Check the floor','The compact legs need|53–79 below the lower fan.|Aim for 5 or more above|the rails. Keep both hoses|free in their resting position.')])
c.showPage()
head(2,'Side profile and cable check')
X=45;Y=22;G=Y+66
def profile(n,base):
 a=np.load('work/'+n+'.npz');v=a['v'];tri=v[a['f']];e=tri[:,[0,1,2,1,2,0],:].reshape(-1,2,3) if False else np.concatenate([tri[:,[i,(i+1)%3],:] for i in range(3)])
 lo=[];hi=[]
 for z in np.linspace(.0001,133.9999,538):
  q=e[(e[:,:,2].min(1)<z)&(e[:,:,2].max(1)>z)];p=q[:,0];d=q[:,1]-p
  u=p[:,0]+(z-p[:,2])*d[:,0]/d[:,2]
  hi.append((X+z-24,base-u.min()));lo.append((X+z-24,base-u.max()))
 pp=c.beginPath()
 for i,(x,y) in enumerate(hi+lo[::-1]):(pp.lineTo if i else pp.moveTo)(x*mm,y*mm)
 pp.close();c.setStrokeColor(HexColor(ink));c.setFillColor(HexColor(ice));c.setLineWidth(.25*mm);c.setDash([]);c.drawPath(pp,fill=1)
for i,base in enumerate([G,G+P]):
 profile('R711' if i==0 else 'R710',base)
 f=base+(-6 if i==0 else 36)
 box(X+110,f-60,4.8,120,'#c1dcdf',teal)
 box(X+114.8,f-60,25.6,120,light,teal)
 box(X-27.6,base-17.55,3.6,35.1,'#ffc7a6',orange)
 box(X-34,base-9.375,34,18.75,'#dce3e7',gray)
 line(X-34,base,X+16,base,orange,.2,1)
 box(X-14,base-16,67,32,None,orange)
 line(X+34.5,base-16,X+34.5,base+16,orange,.28,1)
 txt(X+16,base+6,'8-pin bay',8.5,1,orange,.5)
 txt(X+16,base-8,'Exit at +34.5',8,1,orange,.5)
 txt(X-17,base+3,'GPU '+str(2-i),8,1,ink,.5)
 txt(X+127.6,f+2,'120 mm',10,1,teal,.5)
 txt(X+127.6,f-4,'fan',9,1,teal,.5)
box(X+140.4,Y,6,248,None,ink)
for yy,zz in [(21,24),(51,72),(104,125),(141,153),(186,218),(245,260)]:line(X,yy,X,zz,orange,.25,1)
txt(14,263,'GPU TAIL',8,1,orange);txt(X+4,263,'0 mm',8,1,orange)
txt(16,240,'Check both hoses',11,1,teal)
txt(16,233,'The upper housing rises',8.5)
txt(16,228,'toward the radiator tubes.',8.5)
txt(16,223,'Leave a free gap at rest.',8.5)
txt(16,135,'UPPER FAN    +36',8,1,teal);txt(16,129,'LOWER FAN      −6',8,1,teal)
txt(16,47,'Test the real lead',10,1,teal)
for j,t in enumerate(['The orange box marks the cable bay.','The lead exits towards the glass.','Use the 80 mm test sleeve before the','full duct. Never run with the sample.']):txt(16,40-4.6*j,t,8.2)
for a,b in [(X,0),(X+110,110),(X+140.4,140.4),(X+146.4,146.4)]:line(a,20,a,24)
line(X,20,X+146.4,20)
txt(115,15,'140.4 to intake    /    146.4 to rail face',8,1,ink,.5)
txt(80,124,'FRONT   →',8.3,1,gray)
c.showPage()
head(3,'Compact stand and pump holes')
x=105;y=101
txt(105,265,'GPU TAILS    /    REAR OF CASE',9,1,gray,.5)
txt(105,256,'From the tail, measure 140.4 towards the case front to locate the fan intake.',9,0,ink,.5)
box(22,179,166,36,ice,'#a2b4ba')
line(22,206.2,188,206.2,teal,.42)
txt(105,209,'Example intake at D = 105.2',9,1,teal,.5)
for d in range(78,115,2):
 line(22,y+d,22+(9 if d%10==0 else 5),y+d,gray)
 if d%10==0:txt(33,y+d-1,str(d),7.5,1)
for d in (78,114):line(22,y+d,188,y+d,gray,.2,1)
txt(105,193,'Allowed intake band',9,1,ink,.5);txt(105,186,'D = 78 to 114 measured from the pump centre',8,0,gray,.5)
txt(23,220,'GLASS',8,1);txt(187,220,'BOARD',8,1,ink,1)
for s in [1,-1]:
 by=y+s*33.5
 box(23,by-18,164,36,ice,ink)
 for xx in [x-42.5,x+42.5]:
  yy=y+42.5*s
  dot(xx,yy,1.8,teal);dot(xx,yy,5.8,gray);line(xx-3,yy,xx+3,yy,teal);line(xx,yy-3,xx,yy+3,teal)
 txt(x,by+5*s,['FRONT BAR','REAR BAR'][s==1],9,1,ink,.5)
 txt(x,by-9*s,'Slots face the centre',8,0,gray,.5)
line(105,85,105,89,teal,.24,1);line(105,111,105,115,teal,.24,1)
line(85,y,125,y,teal,.28)
for i in [-20,-10,0,10,20]:line(x+i,y-1.5,x+i,y+1.5,teal)
txt(x,y+5,'Pump centre   /   85 × 85 hole pattern',9,1,teal,.5)
txt(x,y-8,'Fan centre may shift up to 20 either way',8,0,gray,.5)
txt(105,42,'FRONT FANS',9,1,teal,.5)
txt(105,35,'Check all four centres and both 164 × 36 bar footprints. Leave the filter path clear.',8.7,0,ink,.5)
txt(105,29,'From the intake, allow the larger of 150 and D + 51.5 towards the front, plus clearance.',8.7,0,ink,.5)
txt(105,23,'The template checks fit only. Do not drill the case or load the cards.',8.7,1,orange,.5)
c.showPage()
head(4,'Fit the integrated cable bay')
txt(10,260,'Use the short test pieces with the PC unplugged.',13,1,orange)
txt(10,250,'Each 80 mm sample includes the 24 mm collar overlap and cable passage. Remove before power-up.',9)
for y,n,h,ls in [
 (231,'01','Start with the gauge and split plug',['Use ASA plate 01 for the 20 × 33 opening. Check that the loose plug and latch pass freely.', 'Try TPU plate 01. Pick the smallest oval that clears the relaxed lead without any squeeze.', 'Wrap it around the cable and work the lip through the test opening. Check both sides.']),
 (192,'02','Test the bare sleeve',['ASA plates 11 and 12 are the upper and lower unpowered fit samples. Support the sleeve', 'by hand. Slide it over the metal housing up to 24 mm, with the opening towards the glass.', 'Check clearance at the PCB, motherboard heatsinks and PCIe latch. Stop if it binds.']),
 (153,'03','Prepare the perimeter seal',['Trial-tap the eight printed pilots M3 × 0.5 off the PC. Clear chips and reject splits. Fit one', '0.6 mm TPU seal under one rigid frame. Start with 18.8 mm and align its relief to the PCB.', 'Trial eight M3 × 10 screws per retainer. Check depth. No screw enters the GPU.']),
 (114,'04','Route the power lead',['Pass the loose power plug through the port and out of the GPU end. Fully engage the latch.', 'Ease the supported sleeve into position. The oval centre sits 34.5 mm ahead of the metal tail.', 'Leave the cable relaxed. Stop if the plug, latch or sleeve is loaded during assembly.']),
 (75,'05','Check retention and removal',['With the split towards the fan, seat the TPU plug from the glass side. The broad face stays', 'outside. Inspect the lip from inside and check the glass, cables and hoses. Remove the plug', 'before moving the shroud. Repeat with full ducts only after the short samples pass.'])]:
 txt(11,y,n,12,1,teal);txt(24,y,h,11.5,1)
 for j,t in enumerate(ls):txt(24,y-7-5.5*j,t,9.1)
 line(10,y-29,200,y-29,'#cddce1')
txt(10,26,'The stand must support both fans independently of the cards. Check the top restraint before running.',9.2,1,orange)
c.showPage();c.save()
