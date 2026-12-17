import matplotlib
matplotlib.use('Agg')
from matplotlib import pyplot as plt
from matplotlib.patches import FancyBboxPatch
from pathlib import Path
import pandas as pd
out=Path(__file__).resolve().parent/'results'
navy='#11374D';teal='#006F73';blue='#285887';rust='#973F21';grey='#425766'
def panel(h):
 global fig,ax
 fig=plt.figure(figsize=(10,h));ax=fig.add_axes([0,0,1,1]);ax.set(xlim=(0,10),ylim=(0,h));ax.axis('off')
def tx(x,y,s,size=13,c=navy,b=False,ha='left'):
 ax.text(x,y,s,color=c,va='center',ha=ha,fontsize=size,weight='bold' if b else 'normal',linespacing=1.25)
def box(x,y,w,h,fill):
 ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0,rounding_size=.07',linewidth=0,facecolor=fill))
def arrow(x,y,z,col=teal):
 ax.annotate('',xy=(z,y),xytext=(x,y),arrowprops=dict(arrowstyle='-|>',lw=2,mutation_scale=15,color=col))
def save(k):
 fig.savefig(out/f'figure_{k}.png',dpi=240,facecolor='white');plt.close(fig)
panel(4.25)
for x,s in [(0.12,'Input'),(3.45,'Learned operation'),(6.98,'What the learner receives')]:tx(x,4,s,14,navy,True)
for i,(label,items,c,fill) in enumerate([
 ('During practice   •   Both readers coded the answer',['Learner’s spoken\nquestion','Generate a\ncontextual answer','Spoken explanation\nin the VR lesson'],teal,'#E3F2F1'),
 ('Between trials   •   Authors’ interpretation only',['Assessment\nperformance','Estimate which\nskill needs work','Practice focused on\nthe identified gap'],blue,'#E8F0F8')]):
 y=2.26-i*1.83
 tx(.12,y+1.21,label,14,c,True)
 for x,w,s in zip([.08,3.42,6.94],[2.8,2.97,2.97],items):
  box(x,y-.04,w,1,fill);tx(x+.15,y+.46,s,14.6)
 if i:
  for x,end in [(2.88,3.42),(6.39,6.94)]:
   ax.plot([x,end-.085],[y+.46]*2,color=c,ls=(0,(2.7,1.8)),lw=2.1)
   ax.plot(end-.07,y+.46,marker='>',ms=8,color=c)
 else:
  arrow(2.89,y+.46,3.41,c);arrow(6.4,y+.46,6.94,c)
save(2)
panel(3.77)
tx(.15,3.51,'A spatial cue can arrive too late even when the prediction is correct',14.5,navy,True)
for x,s in [(2.43,'Capture'),(4.25,'Available'),(5.81,'Decision'),(7.85,'Target moves')]:
 tx(x,2.99,s,13.6,grey,True,'center');ax.plot([x,x],[.42,2.7],ls='--' if x>7 else ':',color=rust if x>7 else '#A1B2BD',lw=1.25)
for i,(s,x,col,lab) in enumerate([('Timely',6.94,teal,'First frame'),('Late',8.93,rust,'First frame'),('Canceled',6.63,grey,'No frame')]):
 y=2.32-i*.84;tx(.13,y,s,13.7,col,True)
 ax.plot([2.43,5.81],[y,y],color=navy,lw=2)
 for t in [2.43,4.25,5.81]:ax.plot(t,y,'o',color=navy,ms=7)
 ax.plot([5.81,x],[y,y],color=col,lw=2)
 ax.plot(x,y,'s' if i!=2 else 'x',color=col,ms=8,mew=2)
 tx(x,y-.29,lab,13.7,col,True,'center')
save(4)
# Nominal print width 3.3 inches. Text 8–10 pt at this size.
from matplotlib.patches import Rectangle
def start(height):
 global fig,ax
 fig=plt.figure(figsize=(3.3,height));ax=fig.add_axes([0,0,1,1])
 ax.set_xlim(0,3.3);ax.set_ylim(height,0);ax.axis('off')
def rect(x,y,w,h,c):
 ax.add_patch(Rectangle((x,y),w,h,facecolor=c,edgecolor='none'))
def label(x,y,t,s=8.5,c=navy,b=False,ha='left'):
 ax.text(x,y,t,fontsize=s,color=c,weight='bold' if b else 'normal',va='center',ha=ha)
start(2.28)
rect(0,0,3.3,.3,navy);label(.09,.15,'Case collection  /  four rounds',9,'white',True)
for i,(title,num) in enumerate([('Initial reports','45'),('Follow-up','+9'),('Named cases','+5'),('Targeted checks','+3')]):
 y=.30+.21*i
 rect(0,y,3.3,.21,['#EEF4F7','#F7FAFB'][i%2]);label(.09,y+.105,title);label(3.18,y+.105,num,9,teal,True,'right')
rect(0,1.14,3.3,.3,teal);label(.09,1.29,'62 reports   /   65 records → 64 decisions',8.5,'white',True)
label(.09,1.65,'Separate discovery inventory',9,blue,True)
label(.09,1.89,'14,381 records less 4,597 linkage reductions',8.2)
label(.09,2.11,'9,784 provisional publication groups',8.5,navy,True)
save(1)
panel(3.62)
tx(.08,3.35,'One opportunity to adapt',16,navy,True)
for x,n,body,sub in [(.06,'Observe','Capture  c','Check availability'),(2.65,'Decide','Action at  t','Log options and p(a)'),(5.24,'Deliver','First onset  v','Check expiry  m'),(7.83,'Assess','User response','Record veto and cost')]:
 box(x,1.97,2.10,1.08,'#E5F2F1' if x<5 else '#EAF1F8')
 tx(x+.12,2.8,n,14,teal,True);tx(x+.12,2.49,body,13,navy,True);tx(x+.12,2.19,sub,11.9)
 if x<7:arrow(x+2.12,2.51,x+2.56)
box(1.45,.79,7.04,.94,navy)
tx(4.97,1.49,'Record each operation in the order observed',13.7,'white',True,'center')
tx(4.97,1.07,'Infer intent, then write a cue    •    Create assets, then rank them',12.4,'white',False,'center')
ax.plot([8.9,8.9,1.07],[1.96,.50,.50],color=teal,lw=1.7)
ax.annotate('',xy=(1.07,1.95),xytext=(1.07,.5),arrowprops=dict(arrowstyle='-|>',color=teal,lw=1.7,mutation_scale=14))
tx(4.96,.23,'Feedback becomes available at the next opportunity',12,teal,True,'center')
save(3)
start(3.87)
for title,name,offset in [('Input','03_signal',0),('Phase','05_phase',1.78),('Guidance','15_guidance',2.85)]:
 dt=pd.read_csv(out/(name+'.csv'))
 if name=='15_guidance':
  dt['Total']=dt[['Estimate','Select','Generate']].sum(axis=1)
  dt=dt[['guidance_detail','Generate','Estimate','Select','Total']].replace('Mixed or unresolved','Mixed / unclear')
 rect(0,offset,3.3,.26,navy);label(.06,offset+.13,title,8.5,'white',True)
 cols=[1.40,1.99,2.54,3.05]
 for x,h in zip(cols,['Generate','Estimate','Select','Total']):label(x,offset+.13,h,8,'white',True,'center')
 for i,row in enumerate(dt.itertuples(index=False,name=None)):
  y=offset+.26+.24*i
  rect(0,y,3.3,.23,'#F0F5F8')
  label(.06,y+.115,row[0],8.2)
  for j,(x,v) in enumerate(zip(cols,row[1:])):
   if j<3:rect(x-.225,y,.45,.23,plt.cm.BuGn(.07+.87*v/25))
   label(x,y+.115,str(v),8.5,'white' if v>=15 and j<3 else navy,j==3,'center')
save(5)
