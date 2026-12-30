"""CALIPER-3D Public Command-Line Interface Specification (Pre-Acceptance Interface Stub).

Documents the clinical dual-mode reconstruction (`caliper reconstruct`) and zero-extraction local scanner
adaptation (`caliper adapt`) command-line interface referenced in the manuscript.
Core differentiable Weingarten level-set PDE solver and training/adaptation kernels are scheduled for
public release upon manuscript acceptance.
"""

from __future__ import annotations
import argparse

RELEASE_NOTICE = (
    "[CALIPER-3D Pre-Acceptance Notice] This repository currently hosts the live interactive 3D WebGL "
    "metrology workstation, Supplementary Video S1, audited watertight .STL deliverables, and CLI/config "
    "specifications for peer review. Core PDE solver kernels, local adaptation engine, and .pt checkpoints "
    "will be released immediately upon manuscript acceptance."
)

def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="caliper", description="CALIPER-3D Sub-Voxel CBCT Tooth Reconstruction & Local Scanner Adaptation CLI")
    sub = p.add_subparsers(dest="command", required=True)

    rec = sub.add_parser("reconstruct", help="Export watertight 28-tooth .STL models from standalone CBCT or CBCT + Pre-Op IOS")
    rec.add_argument("--cbct", required=True, help="Path to input CBCT DICOM directory or NIfTI volume")
    rec.add_argument("--ios-upper", default=None, help="Optional pre-operative upper IOS mesh (.stl/.ply)")
    rec.add_argument("--ios-lower", default=None, help="Optional pre-operative lower IOS mesh (.stl/.ply)")
    rec.add_argument("--checkpoint", default="checkpoints/caliper_v1_general.pt", help="Pretrained or locally adapted CALIPER checkpoint")
    rec.add_argument("--out-dir", required=True, help="Output directory for watertight 2-manifold binary .STL meshes")
    rec.add_argument("--device", default="cuda:0", choices=["cuda:0", "cpu"], help="Execution device (+198 ms/tooth GPU, +2.97 s/tooth CPU)")

    adp = sub.add_parser("adapt", help="Zero-extraction local scanner domain adaptation (phantom spectral tuning or self-supervised profile consistency)")
    adp.add_argument("--config", default="configs/scanner_adaptation_template.yaml", help="Path to scanner adaptation YAML configuration")
    adp.add_argument("--pathway", choices=["phantom_spectral", "self_supervised_profile"], default="self_supervised_profile")
    adp.add_argument("--data-dir", required=True, help="Directory of phantom scan or unlabeled target-center CBCT/IOS pairs")
    adp.add_argument("--base-ckpt", default="checkpoints/caliper_v1_general.pt", help="Base pretrained checkpoint to fine-tune")
    adp.add_argument("--save-ckpt", required=True, help="Output path for locally adapted checkpoint")
    return p

if __name__ == '__main__':
    parser = build_parser()
    parser.parse_args()
    print(RELEASE_NOTICE)
