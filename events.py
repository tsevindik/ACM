"""Illustrative test fixtures for section 5.4. No human observations."""
from pathlib import Path
import csv
def check(c, available, decision, first_frame, target_end, canceled):
    if not c <= available <= decision:
        return 'invalid_input_time'
    if canceled:
        return 'canceled' if first_frame is None else 'conflicting_record'
    if first_frame is None:
        return 'unresolved'
    if first_frame < decision:
        return 'invalid_output_time'
    if target_end is None:
        return 'target_validity_unknown'
    return 'timely' if first_frame < target_end else 'late'
cases=[
 (0,20,35,44,60,False,'timely'),
 (0,20,35,63,60,False,'late'),
 (0,20,35,60,60,False,'late'),
 (0,20,35,None,60,True,'canceled'),
 (0,20,35,None,60,False,'unresolved'),
 (0,40,35,48,60,False,'invalid_input_time'),
 (0,20,35,32,60,False,'invalid_output_time'),
 (0,20,35,39,60,True,'conflicting_record'),
 (0,20,35,39,None,False,'target_validity_unknown')]
with (Path(__file__).parent/'results'/'synthetic_event_tests.csv').open('w',newline='') as f:
    w=csv.writer(f)
    w.writerow(['fixture','capture_ms','available_ms','decision_ms','first_visible_ms','target_end_ms','cancel_flag','expected','actual','latency_ms'])
    for i,(*xs,expected) in enumerate(cases,1):
        actual=check(*xs)
        assert actual==expected
        w.writerow([f'SYNTHETIC-{i:02}',*xs,expected,actual,xs[3]-xs[0] if actual in ('timely','late') else ''])
print('All nine synthetic timing checks passed.')
