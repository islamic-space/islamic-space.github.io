"""Transcreve o áudio do debate Fihi-Ma-Fihi (Urdu) com faster-whisper.

Gera JSON (segmentos com timestamps), SRT, VTT e TXT no diretório de saída.
"""

from __future__ import annotations

import argparse
import json
import logging
from pathlib import Path

from faster_whisper import WhisperModel

logger = logging.getLogger(__name__)


def fmt_ts(seconds: float, sep: str = ",") -> str:
    ms = int(round(seconds * 1000))
    h, rem = divmod(ms, 3_600_000)
    m, rem = divmod(rem, 60_000)
    s, ms = divmod(rem, 1000)
    return f"{h:02d}:{m:02d}:{s:02d}{sep}{ms:03d}"


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s")
    parser = argparse.ArgumentParser()
    parser.add_argument("audio", type=Path)
    parser.add_argument("--model", default="medium")
    parser.add_argument("--language", default="ur")
    parser.add_argument("--out-dir", type=Path, default=Path("."))
    parser.add_argument("--device", default="cuda")
    args = parser.parse_args()

    logger.info("Carregando modelo %s (%s)", args.model, args.device)
    model = WhisperModel(args.model, device=args.device, compute_type="float16")

    logger.info("Transcrevendo %s", args.audio)
    segments_iter, info = model.transcribe(
        str(args.audio), language=args.language, vad_filter=True, beam_size=5
    )
    logger.info("Idioma detectado: %s (p=%.2f)", info.language, info.language_probability)

    segments = []
    for seg in segments_iter:
        segments.append({"id": seg.id, "start": seg.start, "end": seg.end, "text": seg.text})
        logger.info("[%s -> %s] %s", fmt_ts(seg.start), fmt_ts(seg.end), seg.text.strip())

    stem = args.audio.stem
    args.out_dir.mkdir(parents=True, exist_ok=True)

    (args.out_dir / f"{stem}.json").write_text(
        json.dumps({"language": info.language, "segments": segments}, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    (args.out_dir / f"{stem}.txt").write_text(
        "\n".join(s["text"].strip() for s in segments), encoding="utf-8"
    )
    (args.out_dir / f"{stem}.srt").write_text(
        "\n".join(
            f"{i+1}\n{fmt_ts(s['start'])} --> {fmt_ts(s['end'])}\n{s['text'].strip()}\n"
            for i, s in enumerate(segments)
        ),
        encoding="utf-8",
    )
    logger.info("Concluído: %d segmentos", len(segments))


if __name__ == "__main__":
    main()
