"""Require an observed native classification from each selected AC on the synthetic archive."""
import csv
import json
from pathlib import Path
import sys

from ascompare.cohort import ac_panel


def verify(output):
    records = json.loads((output / 'cohort_records.json').read_text())
    versions = set(ac_panel())
    if {r['ac_id'] for r in records} != versions or len(records) != len(versions):
        raise ValueError('Incomplete synthetic AC panel')
    identities = {r['aa_identity'] for r in records}
    if len(identities) != 1 or not all(identities):
        raise ValueError('AC versions did not receive the same reconstruction')
    for r in records:
        if (r['status'] != 'ok' or not r['ac_executed'] or not r['ac_runtime_verified']
                or r['cache_hit'] or not r['amplicons']):
            raise ValueError(f"AC {r['ac_id']} did not produce a verified classification: {r['status']}")
    for name in ('cohort_report.html', 'cohort_report.md', 'cohort_concordance.tsv',
                 'unified_amplicon_calls.tsv', 'classification_runs.tsv'):
        if not (output / name).stat().st_size:
            raise ValueError(f'Missing or empty {name}')
    with (output / 'unified_amplicon_calls.tsv').open(newline='') as fh:
        rows = list(csv.DictReader(fh, delimiter='\t'))
    if not rows or {r['ac_id'] for r in rows} != {'2.0.1'}:
        raise ValueError('Unified output does not use AC 2.0.1')
    print(f'{len(records)} official AC runtimes classified the same synthetic AA input. Reference: AC 2.0.1.')


if __name__ == '__main__':
    verify(Path(sys.argv[1]))
