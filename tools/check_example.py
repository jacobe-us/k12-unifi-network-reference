"""Check the sample pilot decision offline."""
import json
import sys
from pathlib import Path

EXPECTED = {'staff': 'allow', 'student': 'deny', 'guest': 'deny'}


def assess(data):
    rows = data.get('observed') if isinstance(data, dict) else None
    if not isinstance(rows, dict) or rows.keys() != EXPECTED.keys():
        raise ValueError('Record staff, student and guest results.')
    decision = 'proceed'
    for role, required in EXPECTED.items():
        row = rows[role]
        if not isinstance(row, dict) or set(row) != {'discovery', 'casting'}:
            raise ValueError(f'{role} needs separate discovery and casting observations.')
        for step, result in row.items():
            if result not in ('allow', 'deny', 'unknown'):
                raise ValueError(f'{role} {step} must be allow, deny or unknown.')
            if result != required:
                decision = 'stop'
    if decision != data.get('decision'):
        raise ValueError(f'The recorded decision should be {decision}.')
    return decision


if __name__ == '__main__':
    path = Path(__file__).resolve().parents[1] / 'examples' / 'display.json'
    try:
        print('Sample rollout decision:', assess(json.loads(path.read_text(encoding='utf-8'))))
    except (OSError, ValueError) as exc:
        sys.exit(f'Check display.json: {exc}')
