#!/bin/sh
# Use a generated, artificial reconstruction and reference in an offline container.
set -eu
root=$(mktemp -d /tmp/concordance-ac-smoke.XXXXXX)
python=/opt/concordance-venvs/concordance/bin/python
scripts=/opt/environment-scripts
"$python" "$scripts/synthetic_archive.py" "$root/fixture"
printf 'sample_id\tpatient_id\tcancer_type\taa_dir\treconstruction_scope\nSYNTHETIC\tSYNTHETIC\texample\t%s\twhole_sample\n' "$root/fixture/aa" > "$root/samples.tsv"
"$python" "$scripts/cohort_runtime.py" configure --samples "$root/samples.tsv" \
  --reference-dir "$root/fixture/AA_DATA_REPO" --build hg19 --out "$root/manifest.json"
"$python" -m ascompare.concordance check --manifest "$root/manifest.json" --out "$root/result"
"$python" -m ascompare.concordance run --manifest "$root/manifest.json" --out "$root/result"
"$python" "$scripts/smoke_components.py" "$root/result"
"$python" -m ascompare.concordance report --from-run "$root/result" --out "$root/redrawn"
cmp "$root/result/amplicon_changes.tsv" "$root/redrawn/amplicon_changes.tsv"
cmp "$root/result/cohort_concordance.tsv" "$root/redrawn/cohort_concordance.tsv"
