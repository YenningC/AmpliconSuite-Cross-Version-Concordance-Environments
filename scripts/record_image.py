"""Describe the new source lock while preserving the base image's dependency inventory."""
import hashlib
import json
from pathlib import Path

from source_lock import PROVENANCE, SOURCE_LOCK, commit_id, load_lock


if __name__ == '__main__':
    lock = load_lock()
    inventory = PROVENANCE / 'image.json'
    base = json.loads(inventory.read_text())
    if base['concordance_version'] != '0.4.3':
        raise ValueError('Unexpected base runtime inventory')
    (PROVENANCE / 'base-image.json').write_bytes(inventory.read_bytes())
    inventory.write_text(json.dumps({
        'concordance_version': lock['version'],
        'concordance_commit': commit_id(lock['commit']),
        'concordance_file_lock_sha256': hashlib.sha256(SOURCE_LOCK.read_bytes()).hexdigest(),
        'python': base['python'],
        'runtime_scope': 'Pinned AC classification on archived AA results; Linux amd64, CBC',
        'base_dependency_inventory': str(PROVENANCE / 'base-image.json'),
    }, indent=2) + '\n')
