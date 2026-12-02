"""Prepare and map the image's exact AC sources to compatible installed Python environments."""
import argparse
import json
import os
from pathlib import Path

from ascompare.cohort import DEFAULT_AC, ac_panel, prepare_ac


def make_manifest(versions, reference, samples, reference_dir, build, sources, environments):
    panel = ac_panel()
    unsupported = set(versions) - set(panel)
    if unsupported or len(set(versions)) != len(versions) or reference not in versions:
        raise ValueError('Select distinct locked AC versions including the reference AC')
    rows = []
    for version in versions:
        entry = panel[version]
        bfb = (entry.get('bfb') or {}).get('version')
        environment = {None: 'ac-bfb102', '1.0.1': 'ac-bfb101', '1.0.2': 'ac-bfb102'}.get(bfb)
        if not environment:
            raise ValueError(f'Unsupported BFBArchitect dependency for AC {version}')
        component = entry['ac']
        script = sources / f"AmpliconClassifier-{component['commit'][:12]}" / component['entrypoint']
        python = environments / environment / 'bin/python'
        if not script.is_file():
            raise FileNotFoundError(f'AC {version} missing at {script}. Run prepare-ac for the selected versions.')
        if not python.is_file() or not os.access(python, os.X_OK):
            raise FileNotFoundError(f'Missing executable {python}')
        rows.append({'ac_version': version, 'ac_script': str(script), 'ac_python': str(python)})
    return {'mode': 'ac_cohort', 'reference_ac': reference, 'ac_versions': versions,
            'reference': {'build': build, 'aa_data_repo': str(reference_dir)},
            'samples_tsv': str(samples), 'runtimes': rows}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    for task in ('prepare', 'configure'):
        p = commands.add_parser(task)
        p.add_argument('--versions', nargs='+', default=list(ac_panel()))
        p.add_argument('--sources', type=Path, default=Path('/sources'))
        if task == 'configure':
            p.add_argument('--reference-ac', default=DEFAULT_AC)
            p.add_argument('--samples', type=Path, required=True)
            p.add_argument('--out', type=Path, required=True)
            p.add_argument('--reference-dir', type=Path, default=Path('/references'))
            p.add_argument('--build', required=True)
    args = parser.parse_args()
    sources = args.sources.resolve()
    if args.command == 'prepare':
        rows = prepare_ac(args.versions, sources)
        print(f'Prepared {len(rows)} AC versions in {sources}')
        return
    manifest = make_manifest(args.versions, args.reference_ac, args.samples.resolve(strict=True),
                             args.reference_dir.resolve(), args.build, sources, Path('/opt/concordance-venvs'))
    with args.out.open('x', encoding='utf-8') as handle:
        json.dump(manifest, handle, indent=2)
        handle.write('\n')
    print(f'Wrote {args.out} with {len(manifest["runtimes"])} AC runtimes')


if __name__ == '__main__':
    main()
