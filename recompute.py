"""Reproduce the descriptive tables and sensitivity checks. Python 3 + pandas."""
from pathlib import Path
import pandas as pd
from hashlib import sha256
root=Path(__file__).resolve().parent
f=root/'results'
f.mkdir(exist_ok=True)
def get(n):
 return pd.read_csv(next((root/'data').glob(str(n)+'_*.csv')),keep_default_na=False)
def save(df,n):
 df.to_csv(f/(n+'.csv'),index=False,encoding='utf-8-sig',float_format='%.6f')
a,b,c,d=map(get,[11,12,13,14])
a.loc[a.reference==80,"display"]="VR"
c.loc[c.reference==105,"update_evidence"]="During use, reset across users (Section 3 and note 3)"
assert a.decision_id.is_unique and len(a)==65
for df in [b,c,d]:
 assert df.reference.is_unique and len(df)==62 and set(df.reference)==set(a.reference)
for df in (b,d):
 assert len(a.merge(df,on=['group_id','reference'],validate='many_to_one'))==65
flags=['llm','rl','classifier']
assert a.groupby('reference')[flags].max().equals(c.set_index('reference')[flags].sort_index())
short=set(b.loc[b.locator.str.contains('summary',case=False),'reference'])
assert short=={98,100,101,102,103}
m=a.groupby('reference').size()
assert set(m[m>1].index)=={20,62,75}
# Keep data/ as the exact snapshot used to draw the recoding sample.
a=a[a.decision_id!='G3662-D2'].copy()
assert len(a)==64 and a.reference.nunique()==62
m=a.groupby('reference').size()
a.loc[a.reference==62,'rationale']='One mapping from head and shoulder inputs to arm motion. Positional error updates the same transformation online [62, Fig. 2b, Eq. 1].'
c.loc[c.reference==62,'update_evidence']='SMAP updates network weights online within the movement task (Fig. 2b, Eq. 1).'
a.loc[a.reference==104,'rationale']='Workload estimated from fNIRS informs the choice of cue modality and information load. No separate EEG gate.'
a['signal_note']=a.reference.map({104:'Functional near-infrared spectroscopy (fNIRS)',70:'EEG'}).fillna('')
roles=['Generate' ,'Estimate','Select']
counts=[]
for name,omit in [('All',set()),('Omit five brief source records',short),('Omit display and date cases',{31,100}),('Omit five brief records and two delivery boundaries',short|{31,85}),('Single-decision reports only',{20,75})]:
 x=a[~a.reference.isin(omit)]
 w=pd.get_dummies(x.role).groupby(x.reference).mean()
 for r in roles:
  counts.append(dict(scope=name,omitted_references=' | '.join(map(str,sorted(omit))),reports=len(w),decisions=len(x),role=r,decisions_with_role=x.role.eq(r).sum(),reports_with_role=(w[r]>0).sum(),pct_decision_weighted=100*x.role.eq(r).mean(),pct_report_weighted=100*w[r].mean()))
save(pd.DataFrame(counts),'01_sensitivity')
for i,dim in enumerate(['display','signal','action','phase','year'],2):
 t=pd.crosstab(a[dim],a.role)[roles]
 t['Total']=t.sum(axis=1)
 assert t.Total.sum()==64
 save(t.reset_index(),f'{i:02d}_{dim}')
save(pd.DataFrame([dict(family=k,reports=int(c[k].sum()),decisions=int(a[k].sum()),**a[a[k]==1].role.value_counts().reindex(roles,fill_value=0).to_dict()) for k in flags]),'07_methods')
save(pd.crosstab(a.action,a.phase).reset_index(),'08_action_phase')
save(a.groupby(['reference','role']).size().rename('decisions').reset_index().assign(weight=lambda t:t.decisions/t.reference.map(m)),'09_weights')
def clean(l):
 for old,new in [('Şekil','Fig.'),('Tablo','Table'),('görevler','tasks'),('Müdahale','Intervention'),('Yöntem','Methods'),('ve yöntem','and methods'),('Sistem doğrulaması ve eğitim','System validation and training'),('Gerçek zamanlı deney','Real-time experiment'),('Sistem','System'),(' ve ',' and '),('R11; ',''),('R21 summary; locator or abstract only unless recorded','Summary-level source record')]:l=l.replace(old,new)
 return l
def why(row):
 return ' | '.join(f'{item.role} • {item.signal} → {item.action} ({item.phase})' for item in a[a.reference==row.reference].itertuples())
r=b[['reference','title','doi','source','locator','source_url']].copy()
r.loc[r.reference==99,'source_url']='https://ceur-ws.org/Vol-4266/paper29.pdf'
r['locator']=r.locator.map(clean)
r['documentation']=r.reference.map(lambda x:'Summary-level' if x in short else 'Specific locator recorded')
r['analytical_use']=r.apply(why,axis=1)
r['boundary']=r.reference.map({31:'Non-headset delivery',85:'Delivery by arm unclear',100:'Date and version unresolved',99:'Check CEUR and preprint equivalence',77:'Shorter report [17] not counted again'}).fillna('')
r=r.merge(c[['reference','llm','rl','classifier','validation_extraction','update_evidence']],on='reference').merge(d[['reference','principal_concern']],on='reference')
save(r,'10_case_index')
save(a[['reference','decision_id','year','display','signal','role','action','phase',*flags,'rationale']].sort_values(['reference','decision_id']),'11_decisions')
save(b.groupby('source').size().reset_index(name='reports'),'12_provenance')
print('Pass: all sources aligned.',len(r),'reports.',len(a),'decisions.',len(short),'brief records.')
frame=(root/'history/IEEE_frame_ids.txt').read_text().splitlines()
assert len(frame)==len(set(frame))==2003
rank=lambda k:sha256(('AdaptiveXR-R29|'+k).encode()).hexdigest()
sample=get(15)
assert sorted(frame,key=rank)[:50]==sample.group_id.tolist()
assert sample.key.tolist()==[rank(k) for k in sample.group_id]
save(sample.groupby('candidate_role').size().rename('records').reset_index(),'13_IEEE_candidates')
a['round']=a.reference.map(b.set_index('reference').source).str[:3]
save(pd.crosstab(a['round'],a.role).reset_index(),'14_rounds')
a['guidance_detail']=a.apply(lambda row:'' if row.action!='Guidance' else 'Spatial' if row.reference in {12,52,58,61,69,84,88,105,108} else 'Mixed or unresolved' if row.reference in {13,40,42,64,65,85,89,91,96,98,102,104} else 'Verbal',axis=1)
aux={13:('Estimate → Generate','Goal inference conditions a proactive instruction'),52:('Estimate → Generate','Interpret scene context and construct an instruction'),65:('Estimate → Generate','Infer shopping context and generate guidance'),68:('Estimate → Select','Decode a neural reward for policy choice in the decoded condition'),104:('Estimate → Select','Classify workload and adjust cues'),107:('Estimate → Generate','Resolve a referent before answering')}
a['expanded_roles']=a.apply(lambda row:aux.get(row.reference,(row.role,''))[0],axis=1)
a['secondary_basis']=a.reference.map({k:v[1] for k,v in aux.items()}).fillna('')
a['additional_role']=a.expanded_roles.str.contains('→')
a['alternative']=a.reference.map({98:'Select → Generate if recall and response are one action',106:'Estimate → Generate if error detection is a distinct functional stage'}).fillna('')
place={41:('Cloud','AI assessment engine and return of control command','Median 38 ms, IQR 33–42 ms, end-to-end through command return'),13:('Distributed servers','HoloLens 2 and remote services, appendix A',''),51:('Private server','Speech, dialogue and synthesis, §3.3.5',''),72:('Cloud','Convai speech pipeline','Audio response means, simple 1.42 s and complex 2.90 s'),80:('GPU server','Asset creation with Quest 3 client','Approximately 2 minutes for asset production'),84:('Unknown','Timing evaluation','23.4 ms processing alone, reported motion-to-photon 56.7 ms single and 64.2 ms multi'),96:('Cloud','Cloud language assistant, discussion','')}
for i,key in enumerate(['compute_evidence','stage','reported_interval']):a[key]=a.reference.map({k:v[i] for k,v in place.items()}).replace('',pd.NA).fillna('Unknown')
a['in_use_training_confirmed']=a.reference.isin([62,68,105,109]).map({True:'Documented',False:'Unconfirmed'})
new=['signal_note','reference','decision_id','year','display','signal','role','action','phase',*flags,'rationale','round','guidance_detail','expanded_roles','secondary_basis','additional_role','alternative','compute_evidence','stage','reported_interval','in_use_training_confirmed']
save(a[new].sort_values(['reference','decision_id']),'11_decisions')
save(pd.crosstab(a.loc[a.action=='Guidance','guidance_detail'],a.role).reset_index(),'15_guidance')
save(a.assign(component=a.expanded_roles.str.split(' → ')).explode('component').groupby('component').agg(decisions=('decision_id','size'),llm=('llm','sum')).reset_index(),'16_overlapping')
assert len(a[a.additional_role])==6 and a.loc[a.additional_role,'llm'].sum()==5
assert a.year.ge(2024).sum()==58
print(a.groupby('reference').year.max().ge(2025).sum())
print(a.groupby('display').reference.nunique())
design=pd.read_csv(root/'appraisal'/'06_design_screen.csv')
assert set(design.reference)==set(a.reference) and len(design)==62
assert design.design_screen.value_counts().to_dict()=={'Other design in register':36,'Unresolved':15,'Documented':11}
ratings=pd.read_csv(root/'appraisal'/'07_current_outcomes.csv')
assert set(design[design.design_screen=='Documented'].reference)==set(ratings.ref)|{92,105}
assert ratings.overall.value_counts().to_dict()=={'Some concerns':6,'High':2,'Held':1}
assert ratings.loc[ratings.overall=='Held','ref'].tolist()==[86]
assert a.compute_evidence.ne('Unknown').sum()==6 and a.reported_interval.ne('Unknown').sum()==4
assert a.guidance_detail.value_counts().to_dict()=={'':25,'Verbal':18,'Spatial':9,'Mixed or unresolved':12}
assert sample.candidate_role.value_counts().to_dict()=={'Unassigned':40,'Estimate':5,'Select':4,'Generate':1}
assert a.groupby('reference').year.max().ge(2025).sum()==44
key=pd.read_csv(root/'coding'/'coordinator_key.csv')
assert len(key)==key.reference.nunique()==20
assert set(key.loc[key.stratum=='Multiple','reference'])=={20,62,75}
assert all(key['hash']==key.reference.map(lambda v:rank('recode|'+str(v))))
print('R29 design, appraisal, IEEE audit, coding key and timing counts passed.')
