# Pretrained Checkpoints & Cryptographic Integrity Manifest

During peer review, raw `.pt` weight tensors (`134,186` trainable parameters; `536.7 KB` in `float32`) and core differentiable Weingarten ray-PDE solver kernels are withheld to prevent premature extraction of learned PDE operators and network weights.

- All 8 held-out Leave-One-Patient-Out (LOPO) checkpoints are cryptographically fingerprinted via SHA-256 in [`CHECKPOINT_MANIFEST.json`](./CHECKPOINT_MANIFEST.json).
- Full pretrained `.pt` checkpoints (supporting both standalone `CBCT-Only` inference and optional `CBCT + Pre-Op IOS` fusion, as well as local scanner adaptation) will be uploaded to this directory immediately upon manuscript acceptance.
