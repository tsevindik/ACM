"""Four synthetic, one-step logged decisions in Section 8.2. No headset or participant data."""
from pathlib import Path
from measurement import value
import csv,math
out=Path(__file__).resolve().parent/'results'
log={'cue':.5,'no_change':.5}
pi={'cue':.75,'no_change':.25}
q={'cue':.6,'no_change':.2}
rows=[]
for i,(act,y) in enumerate(zip(['cue']*3+['no_change'],[1,0,1,0]),1):
    w,ips,dr=value(act,log,pi,y,q)
    c=i*5000
    rows.append(dict(session='synthetic',trial=i,event_id=f'sim-{i}',context='eligible',trigger='target enters view',
      alternatives='cue | no_change',capture_ms=c,available_ms=c+10,t_ms=c+20,v_ms=c+45 if act=='cue' else '',
      m_ms=c+900,clock='single simulated clock',device='simulation',policy='equal-v1',action=act,
      p_cue=log['cue'],p_no_change=log['no_change'],p_chosen=log[act],delivered=act,veto=0,
      target_cue=pi['cue'],target_no_change=pi['no_change'],target_chosen=pi[act],q_cue=q['cue'],q_no_change=q['no_change'],
      window='[t,t+2000 ms)',success=y,weight=w,ips_contribution=ips,dr_contribution=round(dr,9)))
with (out/'synthetic_policy_events.csv').open('w',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=rows[0]);writer.writeheader();writer.writerows(rows)
mean=lambda k:sum(r[k] for r in rows)/len(rows)
W=[r['weight'] for r in rows]
ess=sum(W)**2/sum(w*w for w in W)
assert all(math.isclose(v,t) for v,t in zip((mean('ips_contribution'),mean('dr_contribution'),ess),(.75,.55,25/7)))
print(f"Synthetic example    IPS = {mean('ips_contribution'):.2f}    DR = {mean('dr_contribution'):.2f}    ESS = {sum(W)**2:g}/{sum(w*w for w in W):g} ≈ {ess:.2f}")
