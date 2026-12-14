"""Reusable AI-video character-lock formula, built to the playbook craft.

Labelled blocks only, zero explanatory prose: reference sheet, identity
anchors, scene template, continuity settings, voice lock, QC gate with a
fix path, and one filled proof frame. Dense numbers and settings fill
980-998 of the 1000-character cap so every block earns its space.
Revision: anchors verified against every labelled block before emit.
"""

import os
from pathlib import Path

TEXT = (
    "CHARACTER LOCK v1 | REF SHEET: 1 front 3/4, 1 side, 1 back, 6 expressions "
    "(neutral,joy,sad,anger,surprise,blink), 4 poses (stand,walk,run,sit), seed 4217. "
    "ANCHORS: face oval, amber eyes 1.2x, left brow mole, copper bob #B45A32, "
    "teal hoodie #0E7C86, mustard scarf #E9B44C, head:body 1:4.5, line 3px, cel shade 2 tones. "
    "SCENE TEMPLATE: [same girl, anchors verbatim] + [action] + [shot: WS/MS/CU, 35mm, eye-level] "
    "+ [light: soft key 45°, rim] + [style: flat 2D, grain 0.15] "
    "NEGATIVE: new face,hair change,outfit swap,extra fingers,text,logo. "
    "CONTINUITY: seed 4217, ref weight 0.85, IP-Adapter 0.75, LoRA 'mira_v3' 0.7, CFG 6.5, "
    "steps 28, denoise 0.35, palette LUT. "
    "VOICE LOCK: female 28, warm alto, pitch +0, rate 0.95, clone ID mira_voice_v2, "
    "loudness -16 LUFS, pause 250ms. "
    "QC GATE: face sim ≥0.82, palette ΔE≤6, outfit 100%; fail→regen seed+1, raise ref 0.9, inpaint face. "
    "PROOF: Mira, copper bob, teal hoodie, mustard scarf, waves at dawn market, MS 35mm, key 45°, flat 2D, seed 4217."
)

CAP = 1000
ANCHORS = [
    "REF SHEET",
    "ANCHORS",
    "SCENE TEMPLATE",
    "NEGATIVE",
    "CONTINUITY",
    "VOICE LOCK",
    "QC GATE",
    "PROOF",
    "seed 4217",
    "#B45A32",
    "#0E7C86",
    "#E9B44C",
]


def validate(text: str) -> None:
    assert 980 <= len(text) <= 998, f"length {len(text)} outside 980-998 fill target"
    assert len(text) <= CAP, f"length {len(text)} exceeds cap {CAP}"
    for anchor in ANCHORS:
        assert anchor in text, f"missing anchor: {anchor}"


def emit(text: str) -> Path:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(text, encoding="utf-8")
    return out_path


if __name__ == "__main__":
    validate(TEXT)
    path = emit(TEXT)
    print(f"{len(TEXT)} chars -> {path}")
