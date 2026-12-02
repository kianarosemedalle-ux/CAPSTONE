from pathlib import Path
p=Path('paper_diagrams.py');s=p.read_text()
a=s.index('# UML use case');b=s.index('images=[Image.open',a)
replacement='''# UML use case: separate actor columns keep associations legible.
im,d=canvas('BUILDTRACK USE CASE DIAGRAM',3600,2500)
d.rectangle((80,470,3520,2380),outline='black',width=4);text(d,(1800,520),'BuildTrack System',38,True)
groups=[('Client',['Register account','Sign in / sign out','Submit application','Upload documents and corrections','Track status / scan QR','View notifications','Access released permit']),('Engineering Personnel',['Sign in / sign out','View notifications','Review applications and documents','Verify documents','Record engineering evaluation','Request revisions','Forward to MPDC','Record signed-paper return / release']),('MPDC Personnel',['Sign in / sign out','View notifications','Review routed applications','Review supporting documents','Record zoning evaluation','Request revisions','View evaluation history']),('Administrator',['Sign in / sign out','View notifications','Manage user accounts','Monitor applications','Record assessments / payments','Process authorized approval','Manage permit issuance','View reports and audit logs'])]
for col,(name,items) in enumerate(groups):
 x=500+col*865;y=280
 d.ellipse((x-25,y-70,x+25,y-20),outline='black',width=4);d.line([(x,y-20),(x,y+60)],fill='black',width=4);d.line([(x-45,y+10),(x+45,y+10)],fill='black',width=4);d.line([(x,y+60),(x-35,y+110)],fill='black',width=4);d.line([(x,y+60),(x+35,y+110)],fill='black',width=4);text(d,(x,y+145),name,29,True)
 for j,label in enumerate(items):
  yy=680+j*210;left=x-310;right=x+310
  import textwrap
  label='\\n'.join(textwrap.wrap(label,30))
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
text(d,(1600,3350),'Every child has application_id -> APPLICATIONS.id. An application has zero or more child records.\\nFor NOTIFICATIONS and AUDIT_LOGS, the application reference may be absent.\\nOther FK relationships are identified inside each entity; document_id and revision_id may be null.\\nPROFILES belongs to ROLES and auth.users. Standalone SETTINGS is omitted.',27)
save(im,'05-entity-relationship-diagram')
'''
s=s[:a]+replacement+s[b:];p.write_text(s)