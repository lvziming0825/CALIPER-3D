# CALIPER-3D: In-Situ Enamel-Calibrated Differentiable Level-Set PDE for Sub-Voxel CBCT Tooth Reconstruction

[![Interactive 3D Workstation](https://img.shields.io/badge/Live_WebGL_Workstation-CALIPER--3D-0284c7?style=for-the-badge&logo=webgl)](https://lvziming0825.github.io/CALIPER-3D/)
[![Supplementary Video S1](https://img.shields.io/badge/Supplementary_Video_S1-1080p_MP4-10b981?style=for-the-badge)](./assets/Supplementary_Video_S1_CALIPER_3D_Metrology.mp4)
[![Watertight CAD/CAM STL](https://img.shields.io/badge/Watertight_2--Manifold_.STL-454%2F454_Audited-8b5cf6?style=for-the-badge)](./samples_stl/)

> **Pre-Acceptance Peer-Review Repository Notice**  
> This repository provides the **live zero-CDN Interactive 3D WebGL Sub-Voxel Metrology Workstation**, **1080p Supplementary Video S1**, **representative $C^1$-watertight 2-manifold `.STL` CAD/CAM deliverables** (across both standalone unimodal `CBCT-Only` and bimodal `CBCT + Pre-Op IOS` modes), and **command-line local scanner adaptation specifications** supporting our submission.  
> To protect core algorithmic intellectual property during peer review, the internal differentiable Weingarten ray-casting PDE solver source code, training/adaptation kernels, and raw `.pt` checkpoint tensors (cryptographically fingerprinted via SHA-256 in [`checkpoints/CHECKPOINT_MANIFEST.json`](./checkpoints/CHECKPOINT_MANIFEST.json)) will be publicly released immediately upon manuscript acceptance.

---

## 1. Live Interactive 3D WebGL Workstation & Animated Showcases

👉 **Launch directly in your browser (Zero-CDN, Zero-Install):** **[`https://lvziming0825.github.io/CALIPER-3D/`](https://lvziming0825.github.io/CALIPER-3D/)**

- **Tab 1 — Full-Dentition 28-Tooth Watertight `.STL` CAD Studio (`All 8 Cohort-8 Subjects × FDI 11–47`):** Switch across **all 8 Cohort-8 patients (`Subj_0001–Subj_0008`)** and lockstep-split between **standalone unimodal `CALIPER (CBCT-Only, 0% IOS)`**, **bimodal `CALIPER (+Pre-Op IOS)`**, `ToothFairy3 (102M)`, `ToothFairy2 (31M)`, and `DentalSegmentator` across complete 28-tooth permanent dentitions with interactive 2D occlusal gimbal opening, interproximal radial CAD explosion, C∞ CEJ enamel–cementum shading, frosted-glass hover explanations, and zoom-calibrated physical millimeter scale bars.
- **Tab 2 — 6-Way `<21 µm` Ex-Vivo Metrology Arena:** Synchronized `3×2` 3D inspection of `<21 µm` zero-root-registered ex-vivo optical ground truth alongside all five reconstructed surfaces with `±250 µm` (`±1.0 CBCT Voxel`) signed radial error heatmaps and axial cross-section slicing.
- **Tab 3 — Drag-and-Drop Binary `.STL` Inspector:** Inspect any binary `.STL` file from [`samples_stl/`](./samples_stl/) directly in WebGL.

### Synchronized 360° Sub-Voxel Metrology Turntable (`<21 µm` Ex-Vivo Physical Truth)
![360-Degree Sub-Voxel Error Turntable](./assets/GitHub_Hero_1_ExVivo_Shrinkage_360_Turntable.gif)

### Non-Invasive 28-Tooth Permanent Dentition Watertight `.STL` CAD Kinematics (`CBCT-Only` & `+Pre-Op IOS`)
![28-Tooth Watertight CAD Explosion](./assets/GitHub_Hero_2_28Teeth_Exploded_Watertight_CAD.gif)

🎬 **Full 1080p HD Supplementary Video S1 (`40.0 s`, `9.80 MB`):** [`assets/Supplementary_Video_S1_CALIPER_3D_Metrology.mp4`](./assets/Supplementary_Video_S1_CALIPER_3D_Metrology.mp4)

---

## 2. Dual-Mode Clinical Reconstruction (Zero Tooth Extraction at Deployment)

![CALIPER Overview](./assets/Fig1_Teaser_Overview.png)

Extracted human premolars (`<21 µm` optical metrology registered using **strictly `0.0%` root vertices**) were used **solely offline** to establish our closed-form alveolar bone-tail pull law (*Proposition 1*, verified within `0.12%` across `1,000,537` clinical normal rays) and optimize our compact `+0.134M`-parameter (`536.7 KB`) refinement head. **At clinical deployment, zero tooth extraction is required:**

| Clinical Deployment Mode | Required Patient Input | Stage-1 In-Situ Self-Calibration | Watertight 2-Manifold `.STL` Output | Cohort-8 Held-Out LOPO Highlights (`n = 26` Premolars, `N = 8` Patients) |
| :--- | :--- | :--- | :---: | :--- |
| **Mode 1a: `CALIPER-Analytic`** *(Pure Math PDE, `0` trainable params)* | **Standalone CBCT Only** (`0%` IOS) | Supragingival CBCT crown–air enamel step (`ρ_b = 0`) | **100% (`26/26`)** | **`-25.8 µm`** radial bias (`67.9%` shrinkage reduction vs. `ToothFairy3`), **`175.1 µm`** Root ASSD, **`5/5`** 2-root bifurcations |
| **Mode 1b: `CALIPER (CBCT-Only)`** *(Trained Neural-PDE, `+0.134M` params)* | **Standalone CBCT Only** (`0%` IOS) | Supragingival CBCT crown–air enamel step (`ρ_b = 0`) | **100% (`26/26` & `28/28` arch)** | **`94.8%`** Root DSC, **`-28.0 µm`** radial bias (`2.9×` less shrinkage than `ToothFairy3`, `p = 7.45×10⁻⁷`), **`169.4 µm`** Full ASSD (`+198 ms/tooth` GPU) |
| **Mode 2: `CALIPER (+Pre-Op IOS)`** *(Optional Bimodal Upgrade, `+0.134M`)* | **CBCT + Pre-Op IOS** | DEJ-exterior optical enamel (`<25 µm`) + 3D Voronoi–CBCT de-webbing | **100% (`26/26` & `28/28` arch)** | **`152.8 µm`** Full ASSD (`8/8` patients win vs. `ToothFairy3`, `p = 0.00781`), **`100.0 µm`** interproximal crown, **`-19.1 µm`** radial bias, **`5/5`** bifurcations |

*(For reference, on the exact same unimodal CBCT volumes, `ToothFairy2 [31.2M]` and `ToothFairy3 [102.0M]` achieve `94.3%` and `94.5%` Root DSC yet exhibit systematic inward radial root shrinkage on **`26/26` (`100%`)** premolars at **`-83.6 µm`** and **`-80.3 µm`**, truncating root apices by `-0.50` and `-0.61 mm` median.)*

---

## 3. Command-Line Interface & Zero-Extraction Local Scanner Adaptation Roadmap

To deploy `CALIPER-3D` across diverse CBCT vendors (`75–120 kVp`, varying FDK kernels) and intraoral scanners without requiring patient tooth extraction, the release CLI ([`cli/caliper_cli_spec.py`](./cli/caliper_cli_spec.py) and [`configs/scanner_adaptation_template.yaml`](./configs/scanner_adaptation_template.yaml)) exposes two streamlined workflows:

### A. Dual-Mode Watertight `.STL` Reconstruction
```bash
# Mode 1: Standalone Unimodal CBCT-Only -> 28-Tooth Watertight CAD/CAM .STL
python -m cli.caliper_cli_spec reconstruct \
  --cbct /path/to/patient_cbct_dicom/ \
  --checkpoint checkpoints/caliper_v1_general.pt \
  --out-dir ./outputs_watertight_stl/

# Mode 2: Optional Bimodal Upgrade (CBCT + Pre-Operative Upper/Lower IOS)
python -m cli.caliper_cli_spec reconstruct \
  --cbct /path/to/patient_cbct_dicom/ \
  --ios-upper /path/to/upper_arch.stl --ios-lower /path/to/lower_arch.stl \
  --checkpoint checkpoints/caliper_v1_general.pt \
  --out-dir ./outputs_watertight_stl_plus_ios/
```

### B. Local Scanner Fine-Tuning (No Patient Extraction Required)
1. **Pathway 1 (`--pathway phantom_spectral`):** Single scan of a reusable dentoalveolar resin-socket phantom on a new kVp protocol recalibrates the 5 scalar polychromatic dentin-to-enamel ratios.
2. **Pathway 2 (`--pathway self_supervised_profile`):** Lightweight fine-tuning of the `0.134M`-parameter local residual head on unlabeled local `CBCT` / `IOS–CBCT` scans using self-supervised forward-profile consistency against Stage-1 PSF-convolved double-step ray models:
```bash
python -m cli.caliper_cli_spec adapt \
  --config configs/scanner_adaptation_template.yaml \
  --pathway self_supervised_profile \
  --data-dir /path/to/unlabeled_local_scans/ \
  --base-ckpt checkpoints/caliper_v1_general.pt \
  --save-ckpt checkpoints/caliper_local_adapted.pt
```

---

## 4. Repository Structure & Release Schedule

```text
CALIPER-3D/
├── index.html                          # Live Interactive 3D WebGL Workstation (GitHub Pages entry)
├── viewer_data/                        # Quantized surface triangle buffers ONLY (0% weights/PDE code, Zero-PHI)
├── assets/                             # 1080p Supplementary Video S1 (.mp4) & 360° / 28-Tooth animated .GIFs
├── samples_stl/                        # Downloadable millimeter DICOM-LPS watertight 2-manifold .STL deliverables
├── cli/caliper_cli_spec.py             # Public CLI specification (reconstruct & local scanner adapt)
├── configs/scanner_adaptation_template.yaml
└── checkpoints/CHECKPOINT_MANIFEST.json # Parameter audit (134,186 params, 536.7 KB) & SHA-256 digests
```

- [x] Interactive 3D WebGL Workstation (`CBCT-Only`, `+Pre-Op IOS`, `ToothFairy3`, `ToothFairy2`, `DentalSegmentator`, `<21 µm` Ex-Vivo Arena)
- [x] 1080p HD Supplementary Video S1 & Watertight 2-Manifold CAD/CAM `.STL` Sample Suite
- [x] CLI & Zero-Extraction Local Scanner Adaptation Configuration Schema + Checkpoint SHA-256 Manifest
- [ ] Full Differentiable Weingarten Ray-PDE PyTorch/CUDA Source Code & Pretrained `.pt` Checkpoints *(Scheduled for immediate release upon manuscript acceptance)*
