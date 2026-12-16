"""Agrupa segmentos do Whisper em blocos temáticos por pausas e tamanho.

Uso: segment.py <transcricao.json> [--gap 4.0] [--min-block 120] [--max-block 420]
Imprime blocos com timestamps e texto Urdu para revisão editorial.
"""

from __future__ import annotations

import argparse
import json
import logging
from pathlib import Path

logger = logging.getLogger(__name__)


def fmt_ts(seconds: float) -> str:
    m, s = divmod(int(seconds), 60)
    h, m = divmod(m, 60)
    return f"{h:02d}:{m:02d}:{s:02d}"


def build_blocks(segments: list[dict], gap: float, min_block: float, max_block: float) -> list[dict]:
    blocks: list[dict] = []
    current: dict | None = None
    for seg in segments:
        start, end, text = seg["start"], seg["end"], seg["text"].strip()
        if current is None:
            current = {"start": start, "end": end, "text": text}
            continue
        pause = start - current["end"]
        duration = end - current["start"]
        if (pause >= gap and duration >= min_block) or duration >= max_block:
            blocks.append(current)
            current = {"start": start, "end": end, "text": text}
        else:
            current["end"] = end
            current["text"] += " " + text
    if current:
        blocks.append(current)
    return blocks


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    parser = argparse.ArgumentParser()
    parser.add_argument("json_path", type=Path)
    parser.add_argument("--gap", type=float, default=4.0)
    parser.add_argument("--min-block", type=float, default=120.0)
    parser.add_argument("--max-block", type=float, default=420.0)
    parser.add_argument("--out", type=Path, default=None)
    args = parser.parse_args()

    data = json.loads(args.json_path.read_text(encoding="utf-8"))
    blocks = build_blocks(data["segments"], args.gap, args.min_block, args.max_block)
    logger.info("%d blocos encontrados\n", len(blocks))

    out_lines: list[str] = []
    for i, b in enumerate(blocks, 1):
        header = f"=== BLOCO {i} | {fmt_ts(b['start'])} -> {fmt_ts(b['end'])} | {b['end']-b['start']:.0f}s ==="
        out_lines += [header, b["text"], ""]
        print(f"{header}  ({len(b['text'])} chars)")

    out = args.out or args.json_path.with_suffix(".blocks.txt")
    out.write_text("\n".join(out_lines), encoding="utf-8")
    logger.info("Blocos gravados em %s", out)


if __name__ == "__main__":
    main()
