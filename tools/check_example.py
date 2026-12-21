"""Validate the fictional example offline."""
import json
from pathlib import Path

data = json.loads((Path(__file__).resolve().parents[1] / 'examples' / 'display.json').read_text())
expected = {'staff': 'allow', 'student': 'deny', 'guest': 'deny'}
observed = data['observed']
if observed.keys() != expected.keys() or set(observed.values()) - {'allow', 'deny', 'unknown'}:
    raise SystemExit('Check the roles and allowed result values.')
decision = 'proceed' if observed == expected else 'stop'
if decision != data['decision']:
    raise SystemExit('The recorded decision does not match the observations.')
print('Sample rollout decision:', decision)
