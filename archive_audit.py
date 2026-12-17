"""R40: reproduce archive descriptors and citation links. No human recoding."""
import pandas as pd
from pathlib import Path
from hashlib import sha256
from collections import Counter
root=Path(__file__).resolve().parent
out=root/'results'
def read(n): return pd.read_csv(root/n,keep_default_na=False)
m=read('reference_map.csv').set_index('archive_id').citation.to_dict()
assert sorted(m)==sorted(m.values())==list(range(1,155))
d=read('results/11_decisions.csv')
q=read('results/22_evidence_by_report.csv')
cases=read('results/10_case_index.csv')
assert len(d)==64 and len(cases)==len(q)==62 and cases.reference.is_unique
assert (d.groupby('reference').year.first()>=2025).sum()==44
def linked(df,name):
 a=df.copy()
 a.insert(1,'citation',a.reference.map(m))
 assert not a.citation.isna().any()
 a.to_csv(out/name,index=False)
g=q[['reference','tested_display_evidence']].copy()
def status(row):
 if row.tested_display_evidence=='Unverified':return 'Unverified'
 if 'unresolved' in row.tested_display_evidence:return 'Unresolved by arm'
 if row.reference in (62,88,92):return 'Headset or arm'
 if row.reference==31:return 'Conventional screen'
 return 'Named device'
g['evidence_class']=g.apply(status,axis=1)
assert Counter(g.evidence_class)=={'Named device':17,'Headset or arm':3,'Conventional screen':1,'Unresolved by arm':1,'Unverified':40}
linked(g,'24_tested_displays.csv')
# The features are retrospective interpretations of the six preserved rationales.
# They are not independent human annotations. Do not infer chains from model names.
features={13:('gate','Goal inference governs whether to intervene'),52:('open','A scene interpretation conditions the instruction'),65:('open','Search context conditions the generated advice'),68:('menu','Decoded reward informs a choice'),104:('menu','Workload informs cue modality'),107:('open','Resolving the referent conditions an answer')}
a=read('results/23_chains.csv')
assert set(a.reference)==set(features) and len(a)==6
a['boundary']=a.reference.map(lambda i:features[i][0])
a['basis']=a.reference.map(lambda i:features[i][1])
a['rule']=a.boundary.map({'gate':'Estimate','menu':'Select','open':'Generate'})
a['last_operation']=a.expanded_roles.map(lambda s:s.split(' → ')[-1])
assert a.role.equals(a.rule) and a[a.role!=a.last_operation].reference.tolist()==[13]
linked(a,'25_chain_check.csv')
v=d[['reference','decision_id','expanded_roles','role','alternative']].copy()
v['last_operation']=v.expanded_roles.map(lambda s:s.split(' → ')[-1])
v['basis']=v.reference.map(lambda i:features[i][1] if i in features else 'No second retained operation')
assert (v.role!=v.last_operation).sum()==1
linked(v,'26_role_rules.csv')
cases=cases[['reference','title','doi']].copy()
cases['key']=cases.reference.map(lambda i:sha256(('Adaptive-XR-R39|audit|'+str(i)).encode()).hexdigest())
sample=cases.sort_values('key').head(10)
linked(sample,'27_unaided_audit_draw.csv')
linked(read('results/10_case_index.csv'),'28_case_crosswalk.csv')
checks={'participant_holdout':q.held_out_unit.eq('Participant'),'duration_only':q.matched_exposure.eq('Duration matched only'),'full_match':q.matched_exposure.eq('Full exposure match'),'reported_interval':q.timing.ne('Unknown')}
assert [v.sum() for v in checks.values()]==[1,1,0,4]
print('62 reports, 64 decisions. Display classes, chain alternatives, audit indicators and crosswalk verified.')
# Keep the original R39 draw seed above. Changing release numbers must not redraw the sample.
pairs=read("coding/pairs.csv")
matched=pairs[(pairs.coder1!='-') & (pairs.coder2!='-')]
chain=a[['reference','expanded_roles','role']].merge(matched,on='reference',validate='1:1')
chain['both_match_retained']=(chain.coder1==chain.role)&(chain.coder2==chain.role)
assert len(chain)==3 and chain.both_match_retained.sum()==1
assert chain.loc[chain.both_match_retained,'reference'].map(m).tolist()==[78]
assert set(chain.loc[~chain.both_match_retained,'reference'].map(m))=={54,77}
assert (chain.loc[~chain.both_match_retained,['coder1','coder2']]=='Generate').all().all()
linked(chain,'29_matched_chain_roles.csv')
r=read("appraisal/06_design_screen.csv")
e=q.merge(r[['reference','design_screen']],on='reference',validate='1:1')
e['validation_or_calibration']=~e.validation_note.isin(['No split established in extraction','No validation split coded in available record'])
e['randomized_parallel']=e.design_screen.eq('Documented')
e['timed_decisions']=e.reference.map(d.reported_interval.ne('Unknown').groupby(d.reference).sum())
u=e[e.validation_or_calibration]
v=e[e.randomized_parallel]
assert (len(u),len(v),e.timed_decisions.sum(),e.decision_count.sum())==(9,11,4,64)
assert u.loc[u.held_out_unit=='Participant','reference'].map(m).tolist()==[53]
assert v.loc[v.matched_exposure=='Duration matched only','reference'].map(m).tolist()==[63]
assert v.matched_exposure.eq('Unconfirmed').sum()==10
linked(e[['reference','validation_or_calibration','held_out_unit','randomized_parallel','matched_exposure','decision_count','timed_decisions','linked_onset_and_expiry']],'30_audit_denominators.csv')
print("Reader comparison: 1/3. Participant holdout: 1/9. Duration only: 1/11. Timing: 4/64.")
