"""Secondary comparisons on the frozen records. Run after the coding scripts."""
from pathlib import Path
import pandas as pd
from collections import Counter
p=Path(__file__).resolve().parent
r=p/'results'
read=lambda x:pd.read_csv(p/x,keep_default_na=False)
a=read('data/11_decisions.csv')
d=read('results/11_decisions.csv')
t=read('coding/pairs.csv')
h=read('coding/archive_profiles.csv')
# Require a unique common entry, preserving the joint absence as an actual return.
m=t[(t.coder1!='-')&(t.coder2!='-')]
one=a[~a.reference.duplicated(keep=False)][['reference','role']]
u=one.merge(m,on='reference',validate='1:1')
assert len(u)==17 and len(u[u.coder1=='None'])==1
u.sort_values('unit').to_csv(r/'19_single_pairs.csv',index=False)
stats=[]
for c in ('coder1','coder2'):
 yes=u.role==u[c]
 f=Counter(u.role);g=Counter(u[c]);n=len(u)
 pe=sum(f[l]*g[l] for l in f)/n**2
 stats.append(dict(reader=c,n=n,matches=int(yes.sum()),chance=pe,kappa=(yes.mean()-pe)/(1-pe),**{l:int(yes[u.role==l].sum()) for l in f}))
assert [s['matches'] for s in stats]==[9,10]
pd.DataFrame(stats).to_csv(r/'20_register_agreement.csv',index=False)
same=h[(h.coder1==h.coder2)&(h.coder1!=h.archive)]
z=same.merge(read('coding/resolutions.csv')[['reference','revision']],on='reference')
assert len(z)==8 and (z.archive==z.revision).sum()==7
z.to_csv(r/'21_shared_disagreements.csv',index=False)
# Positive evidence in extraction only. Neither silence nor a target label establishes exposure.
idx=read('results/10_case_index.csv')
rows=[]
devices=read('data/device_checks.csv').set_index('reference').device.to_dict()
for ref,b in d.groupby('reference'):
 j=idx[idx.reference==ref].iloc[0]
 ar=a[a.reference==ref]
 device={20:'VR and slide arms',40:'VR and physical arms',62:'Headset',31:'Conventional screen',80:'VR / Quest 3',81:'VR / Quest 2 or 3',84:'AR / HoloLens 2',85:'Exposure by arm unresolved',92:'VR and desktop arms',88:'Headset and online groups'}.get(ref,'Unverified')
 device=devices.get(ref,device)
 rows.append(dict(reference=ref,tested_display_evidence=device,target_display=b.display.iloc[0],
   decision_count=len(b),input_and_phase=' | '.join(b.signal+' / '+b.phase),trigger_rule='Not systematically extracted',
   initiation_note=' | '.join(ar.loc[ar['Başlatan']!='','Başlatan'].unique()) if any(ar['Başlatan']) else '',
   action_set_including_no_change='Not systematically extracted',
   operations=' | '.join(b.expanded_roles),held_out_unit={41:'Participant',68:'Within participant, split unit unresolved'}.get(ref,'Unconfirmed'),
   validation_note=j.validation_extraction,matched_exposure={50:'Duration matched only'}.get(ref,'Unconfirmed'),
   timing=' | '.join(b.reported_interval.unique()),first_output={84:'Motion-to-photon reported, event linkage unresolved',72:'Audio response, onset definition unresolved'}.get(ref,'Unconfirmed'),
   linked_onset_and_expiry='Unconfirmed'))
q=pd.DataFrame(rows)
assert len(q)==62 and q.decision_count.sum()==64 and (q.timing!='Unknown').sum()==4
q.to_csv(r/'22_evidence_by_report.csv',index=False)
d.loc[d.additional_role,['reference','decision_id','role','expanded_roles','secondary_basis']].to_csv(r/'23_chains.csv',index=False)
print(pd.DataFrame(stats).round(4).to_string(index=False))
print(q.tested_display_evidence.value_counts().to_string())
