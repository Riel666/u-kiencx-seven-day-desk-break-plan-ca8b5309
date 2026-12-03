#!/usr/bin/env python3
"""Seven-Day Desk-Break Plan: written to /output/entry.txt.
Standard library only, no network, deterministic: the same bytes are
written on every run.
"""

import os

LINE = "Seven-Day Desk-Break Plan — 5 minutes a day, no equipment. Do each routine once, mid-morning or mid-afternoon.\nMon — Neck & shoulders: slow neck rolls, 5 each way; shoulder rolls, 10 back; chin tucks, hold 5 sec ×5.\nTue — Eyes: look 20 ft away 20 sec, blink slowly ×10, then palm eyes 30 sec; repeat twice.\nWed — Spine: seated twist, hold 20 sec each side; stand, hands on hips, gentle back bend ×5.\nThu — Wrists & hands: prayer stretch 15 sec, wrist circles 10 each way, fist-open ×10.\nFri — Posture: sit tall, squeeze shoulder blades 5 sec ×10; stand, wall angels ×8.\nSat — Legs: stand, calf raises ×15, slow sit-to-stand ×10, ankle circles 10 each way.\nSun — Breathing reset: inhale 4 sec, hold 4, exhale 6, ×6 rounds; finish with a slow full-body stretch, 30 sec.\nEvery move gentle, never forced — stop if anything hurts."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
