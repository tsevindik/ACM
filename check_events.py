"""Structural and temporal checks for the five fabricated examples. No device data."""
import json
from pathlib import Path
from jsonschema import Draft202012Validator
root=Path(__file__).parent
s=json.loads((root/'event.schema.json').read_text())
Draft202012Validator.check_schema(s)
check=Draft202012Validator(s)
def classify(e):
 check.validate(e)
 assert e['capture_ms']<=e['available_ms']<=e['decision_ms']
 assert e['assigned_action'] in e['eligible_actions']
 if e['delivery']!='delivered':
  if e['delivery']=='canceled':assert e['reason']
  return e['delivery']
 assert e['decision_ms']<=e['onset_ms']
 if e['maximum_residual_ms']>e['budget_ms'] or e['expiry_ms'] is None:return 'unresolved'
 v,m,ev,em=(e[k] for k in ('onset_ms','expiry_ms','onset_error_ms','expiry_error_ms'))
 if v+ev<m-em:return 'timely'
 if v-ev>=m+em:return 'late'
 return 'indeterminate'
if __name__=='__main__':
 examples=json.loads((root/'synthetic_traces.json').read_text())
 assert all(e['origin']=='synthetic' for e in examples)
 result=[classify(e) for e in examples]
 assert result==['timely','indeterminate','late','canceled','unresolved']
 print(result)
 print('Two-step example: hint',1+2*0,'withhold',0+2*1)
