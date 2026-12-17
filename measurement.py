"""Reference calculations with synthetic fixtures. No headset, exposure or policy data."""
from math import isclose,isfinite
import csv
from pathlib import Path
def timing(v,m,ev,em):
    if v is None or m is None:return 'unresolved'
    if not all(map(isfinite,[v,m,ev,em])) or min(ev,em)<0: raise ValueError('Bad bounds')
    if v+ev<m-em:return 'timely'
    if v-ev>=m+em:return 'late'
    return 'indeterminate'
def value(action,logging,target,y,q):
    if not set(logging)==set(target)==set(q) or 'no_change' not in logging:raise ValueError('Action mismatch')
    for dist in (logging,target):
        if not isclose(sum(dist.values()),1) or min(dist.values())<0:raise ValueError('Bad distribution')
    if logging[action]<=0 or any(target[a]>0 and logging[a]==0 for a in target):raise ValueError('No support')
    w=target[action]/logging[action]
    return w,w*y,sum(target[a]*q[a] for a in target)+w*(y-q[action])
if __name__=='__main__':
    cases=[(46,50,3,2,'indeterminate'),(45,50,3,2,'indeterminate'),(44,50,3,2,'timely'),(55,50,3,2,'late'),(50,50,0,0,'late'),(None,50,0,0,'unresolved')]
    with (Path(__file__).parent/'results/synthetic_bounds.csv').open('w',newline='') as f:
        out=csv.writer(f)
        out.writerow(['visible','invalid','visible_error','invalid_error','expected','calculated'])
        for *x,expected in cases:
            result=timing(*x)
            assert result==expected
            out.writerow(x+[expected,result])
    P=lambda p:{'cue':p,'no_change':1-p}
    w,ips,dr=value('cue',P(.25),P(.5),1,P(.75))
    assert (w,ips,dr)==(2,2,1)
    assert value('no_change',P(0),P(0),1,P(.5))==(1,1,1)
    try:value('no_change',P(0),P(.5),1,P(.5))
    except ValueError:pass
    else:raise AssertionError('Missing support should stop evaluation')
    print('Six synthetic interval classifications and three policy checks passed.')
