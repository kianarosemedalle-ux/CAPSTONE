from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import math
out=Path('output/paper-diagrams'); out.mkdir(parents=True,exist_ok=True)
fontpath='C:/Windows/Fonts/arial.ttf'; boldpath='C:/Windows/Fonts/arialbd.ttf'
def font(n,b=False):return ImageFont.truetype(boldpath if b else fontpath,n)
def canvas(title,w=2600,h=1900):
 im=Image.new('RGB',(w,h),'white'); d=ImageDraw.Draw(im);d.text((w/2,60),title,font=font(46,True),fill='black',anchor='mt');return im,d

def text(d,xy,s,size=29,b=False):d.multiline_text(xy,s,font=font(size,b),fill='black',anchor='mm',align='center',spacing=8)
def box(d,r,s,kind='box',size=30):
 if kind=='oval':d.ellipse(r,fill='white',outline='black',width=4)
 elif kind=='process':d.rounded_rectangle(r,22,fill='white',outline='black',width=4)
 elif kind=='store':
  d.rectangle(r,fill='white',outline='black',width=4);d.line((r[0]+18,r[1],r[0]+18,r[3]),fill='black',width=3)
 else:d.rectangle(r,fill='white',outline='black',width=4)
 text(d,((r[0]+r[2])/2,(r[1]+r[3])/2),s,size,True)
def arrow(d,pts,label=None,at=None,size=24):
 d.line(pts,fill='black',width=3,joint='curve');a,b=pts[-2:];ang=math.atan2(b[1]-a[1],b[0]-a[0]);q=18
 d.polygon([b,(b[0]-q*math.cos(ang-.45),b[1]-q*math.sin(ang-.45)),(b[0]-q*math.cos(ang+.45),b[1]-q*math.sin(ang+.45))],fill='black')
 if label:
  f=font(size);bounds=d.multiline_textbbox((0,0),label,font=f,spacing=6);tw=bounds[2];th=bounds[3];x,y=at;d.rectangle((x-tw/2-8,y-th/2-8,x+tw/2+8,y+th/2+8),fill='white');text(d,at,label,size)
def save(im,name):im.save(out/(name+'.png'),dpi=(300,300));im.save(out/(name+'.pdf'),'PDF',resolution=300)
# Architecture
im,d=canvas('BUILDTRACK SYSTEM ARCHITECTURE',2600,1750)
for x,label in [(80,'Client'),(710,'Engineering Office'),(1340,'MPDC Personnel'),(1970,'Administrator')]:box(d,(x,200,x+550,330),label,size=31);arrow(d,[(x+275,330),(x+275,410),(1300,410),(1300,510)])
box(d,(680,510,1920,690),'BuildTrack Web Application\nNext.js / React / TypeScript',size=35)
for x,label in [(100,'Supabase\nAuthentication'),(980,'Next.js Server'),(1860,'QR Code and\nTracking Page')]:box(d,(x,880,x+640,1040),label,size=33);arrow(d,[(1300,690),(1300,790),(x+320,790),(x+320,880)])
for x,label in [(100,'Supabase PostgreSQL\nDatabase'),(980,'Supabase Storage'),(1860,'SMS Worker')]:box(d,(x,1220,x+640,1380),label,'store' if x<1800 else 'box',31);arrow(d,[(1300,1040),(1300,1130),(x+320,1130),(x+320,1220)])
box(d,(1760,1510,2180,1630),'Semaphore',size=30);box(d,(2240,1510,2570,1630),'Recipient\nMobile Phone',size=27);arrow(d,[(2180,1380),(2180,1440),(1970,1440),(1970,1510)]);arrow(d,[(2180,1570),(2240,1570)])
save(im,'01-system-architecture')
# Context
im,d=canvas('BUILDTRACK CONTEXT DIAGRAM',2700,2000)
box(d,(950,750,1750,1150),'0\nBuildTrack Online Building\nPermit Management System','process',34)
box(d,(60,810,610,1090),'Client',size=36);box(d,(990,220,1710,390),'Engineering Office',size=36);box(d,(2060,810,2620,1090),'MPDC Personnel',size=36);box(d,(1000,1550,1700,1730),'Administrator',size=36);box(d,(2080,1530,2630,1730),'Semaphore\nSMS Gateway',size=34)
arrow(d,[(610,880),(950,880)],'Application details,\nfiles and corrections',(780,785),24);arrow(d,[(950,1040),(610,1040)],'Status, revisions\nand released permit',(780,1170),24)
arrow(d,[(1190,390),(1190,750)],'Verification, technical\nfindings and routing',(980,565),24);arrow(d,[(1520,750),(1520,390)],'Applications, documents\nand notifications',(1740,565),24)
arrow(d,[(2060,880),(1750,880)],'Zoning findings and\nrevision instructions',(1900,775),24);arrow(d,[(1750,1040),(2060,1040)],'Routed applications\nand notifications',(1910,1170),24)
arrow(d,[(1170,1550),(1170,1150)],'Account, payment and\npermit processing actions',(910,1370),24);arrow(d,[(1540,1150),(1540,1550)],'Records, reports\nand audit information',(1750,1370),24)
arrow(d,[(1750,1100),(1980,1100),(1980,1580),(2080,1580)],'SMS request',(2000,1450),24);arrow(d,[(2080,1680),(1880,1680),(1880,1130),(1750,1130)],'Submission result',(1930,1800),24)
save(im,'02-context-diagram')
# DFD main decomposition, spacious rows
im,d=canvas('BUILDTRACK DATA FLOW DIAGRAM - LEVEL 0',3000,3100)
text(d,(1500,145),'Main processes and logical data stores',28)
rows=[('Client / Office Users','1.0 Manage Accounts\nand Authentication','D1 Accounts and Profiles','Credentials / account changes','Account and session result'),('Client','2.0 Manage Applications\nand Uploaded Documents','D2 Applications\nD3 Documents and Versions','Application details / files','Submission result'),('Engineering / MPDC','3.0 Verify Documents\nand Record Evaluations','D2 Applications / D3 Documents\nD4 Evaluations and Revisions','Verification / review findings','Applications and documents'),('Administrator','4.0 Process Assessments,\nPayments and Permits','D2 Applications / D4 Evaluations\nD5 Payments and Permits','Assessment / processing actions','Processing records'),('Client / Office Users','5.0 Provide Tracking\nand Notifications','D2 Applications\nD6 History and Notifications','Tracking / notification request','Status and notifications'),('Administrator','6.0 Generate Reports\nand Audit Information','D2 Applications / D4 Evaluations\nD5 Payments / D7 Audit Logs','Report request','Reports and audit records')]
for i,(actor,process,store,inflow,outflow) in enumerate(rows):
 y=260+i*410;box(d,(55,y+70,610,y+230),actor,size=28);box(d,(1110,y+40,1900,y+260),process,'process',32);box(d,(2380,y+40,2940,y+260),store,'store',26)
 arrow(d,[(610,y+110),(1110,y+110)],inflow,(860,y+60),23);arrow(d,[(1110,y+210),(610,y+210)],outflow,(860,y+285),23)
 arrow(d,[(1900,y+110),(2380,y+110)],'Record / update' if i<5 else 'Report parameters',(2140,y+60),23);arrow(d,[(2380,y+210),(1900,y+210)],'Stored information',(2140,y+285),23)
box(d,(1960,2800,2370,2960),'SMS Worker /\nSemaphore',size=28);arrow(d,[(1900,2060),(2040,2060),(2040,2740),(2165,2740),(2165,2800)],'Queued SMS / delivery result',(2440,2690),24)
text(d,(900,2930),'D7 also stores audit events. SMS messages are queued in SMS_OUTBOX.\nRepeated data-store labels refer to the same logical stores.',25)
save(im,'03-dfd-level-0')
# UML use case: separate actor columns keep associations legible.
im,d=canvas('BUILDTRACK USE CASE DIAGRAM',3600,2500)
d.rectangle((80,470,3520,2380),outline='black',width=4);text(d,(1800,520),'BuildTrack System',38,True)
groups=[('Client',['Register account','Sign in / sign out','Submit application','Upload documents and corrections','Track status / scan QR','View notifications','Access released permit']),('Engineering Personnel',['Sign in / sign out','View notifications','Review applications and documents','Verify documents','Record engineering evaluation','Request revisions','Forward to MPDC','Record signed-paper return / release']),('MPDC Personnel',['Sign in / sign out','View notifications','Review routed applications','Review supporting documents','Record zoning evaluation','Request revisions','View evaluation history']),('Administrator',['Sign in / sign out','View notifications','Manage user accounts','Monitor applications','Record assessments / payments','Process authorized approval','Manage permit issuance','View reports and audit logs'])]
for col,(name,items) in enumerate(groups):
 x=500+col*865;y=280
 d.ellipse((x-25,y-70,x+25,y-20),outline='black',width=4);d.line([(x,y-20),(x,y+60)],fill='black',width=4);d.line([(x-45,y+10),(x+45,y+10)],fill='black',width=4);d.line([(x,y+60),(x-35,y+110)],fill='black',width=4);d.line([(x,y+60),(x+35,y+110)],fill='black',width=4);text(d,(x,y+145),name,29,True)
 for j,label in enumerate(items):
  yy=680+j*210;left=x-310;right=x+310
  import textwrap
  label='\n'.join(textwrap.wrap(label,30))
  box(d,(left,yy-65,right,yy+65),label,'oval',27)
  # Each actor has an association trunk in its own column.
  rail=x-375;d.line([(x-45,290),(rail,290),(rail,yy),(left,yy)],fill='black',width=2)
text(d,(1800,2440),'Approval and user-management actions are restricted by assigned permissions.',27)
save(im,'04-use-case-diagram')
# ERD with explicit Application relationships and foreign-key attributes.
im,d=canvas('BUILDTRACK ENTITY RELATIONSHIP DIAGRAM',3200,3600)
text(d,(1600,140),'Core transactional schema; PK = primary key, FK = foreign key',27)
def entity(x,y,name,fields,w=1120):
 d.rectangle((x,y,x+w,y+300),fill='white',outline='black',width=4);d.line((x,y+65,x+w,y+65),fill='black',width=3);text(d,(x+w/2,y+32),name,29,True)
 for j,f in enumerate(fields):d.text((x+20,y+85+j*43),f,font=font(26),fill='black')
entity(1040,250,'APPLICATIONS',['PK id | FK applicant_id -> PROFILES.id','reference_number | status | current_office','applicant / project / property (JSON)'])
entity(100,250,'PROFILES',['PK/FK id -> auth.users.id','FK role -> roles.name','full_name | contact_number'],w=760)
arrow(d,[(860,400),(1040,400)],'1 : 0..*',(950,350),23)
children=[('APPLICATION_DOCUMENTS',['PK id | FK application_id','kind | verified | remarks']),('DOCUMENT_VERSIONS',['PK id | FK application_id | FK document_id','FK uploaded_by -> PROFILES | FK revision_id','file_name | storage_path | version']),('EVALUATIONS',['PK id | FK application_id','FK evaluator_id -> PROFILES','office | status | comments']),('REVISION_REQUESTS',['PK id | FK application_id','FK requested_by -> PROFILES','office | instructions | resolved_at']),('PAYMENTS',['PK id | FK application_id','amount | status | reference']),('PERMITS',['PK id | FK application_id','reference_number | storage_path','approved_at | released_at']),('APPLICATION_STATUS_HISTORY',['PK id | FK application_id','FK actor_id -> PROFILES (nullable)','status | office | remarks']),('SMS_OUTBOX',['PK id | FK application_id','FK history_id -> APPLICATION_STATUS_HISTORY']),('NOTIFICATIONS',['PK id | FK application_id (nullable)','FK user_id -> PROFILES','title | message | read_at']),('AUDIT_LOGS',['PK id | FK application_id (nullable)','FK user_id -> PROFILES (nullable)','activity | details'])]
# Application fan-out runs outside the entity boxes.
for i,(name,fields) in enumerate(children):
 col=i%2;row=i//2;x=250 if col==0 else 1830;y=850+row*490
 rail=80 if col==0 else 3120;end=x if col==0 else x+1120
 arrow(d,[(1600,550),(1600,680),(rail,680),(rail,y+150),(end,y+150)])
 text(d,(170 if col==0 else 3030,y+100),'0..*',23)
 entity(x,y,name,fields)
text(d,(1600,3350),'Every child has application_id -> APPLICATIONS.id. An application has zero or more child records.\nFor NOTIFICATIONS and AUDIT_LOGS, the application reference may be absent.\nOther FK relationships are identified inside each entity; document_id and revision_id may be null.\nPROFILES belongs to ROLES and auth.users. Standalone SETTINGS is omitted.',27)
save(im,'05-entity-relationship-diagram')
images=[Image.open(p).convert('RGB') for p in sorted(out.glob('*.png'))]
images[0].save(out/'BuildTrack-All-Diagrams.pdf',save_all=True,append_images=images[1:],resolution=220)
print('Created five PNG diagrams, five PDFs, and a combined PDF in '+str(out.resolve()))