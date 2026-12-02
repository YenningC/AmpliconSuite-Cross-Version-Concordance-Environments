"""Create a tiny, artificial linear AA archive and matching reference for offline CI."""
import argparse
from pathlib import Path


def make_archive(destination):
    root = Path(destination)
    root.mkdir(parents=True, exist_ok=False)
    aa = root / "aa"
    aa.mkdir()
    (aa / "SYNTHETIC_summary.txt").write_text("#Amplicons = 1\n")
    prefix = aa / "SYNTHETIC_amplicon1"
    prefix.with_name(prefix.name + "_graph.txt").write_text(
        "sequence\tchr1:100001-\tchr1:300000+\t12\t40\t200000\t40000\n"
    )
    prefix.with_name(prefix.name + "_cycles.txt").write_text(
        "Segment\t1\tchr1\t100001\t300000\n"
        "Cycle=1;Copy_count=12;Segments=0+,1+,0-\n"
    )
    # hg19 is an AC reference option. All coordinates and resources here are invented.
    ref = root / "AA_DATA_REPO" / "hg19"
    ref.mkdir(parents=True)
    (ref / "file_list.txt").write_text(
        "chrLen_file synthetic.sizes\n"
        "mapability_exclude_filename synthetic-exclude.bed\n"
        "conserved_regions_filename synthetic-conserved.bed\n"
        "gene_filename synthetic-genes.gff\n"
    )
    (ref / "synthetic.sizes").write_text("chr1\t1000000\n")
    (ref / "synthetic-exclude.bed").write_text("")
    (ref / "synthetic-conserved.bed").write_text("")
    (ref / "synthetic-genes.gff").write_text("")
    (ref / "hg19_centromere.bed").write_text("chr1\t800000\t805000\n")
    return root


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", help="New directory for the artificial fixture")
    make_archive(parser.parse_args().destination)
