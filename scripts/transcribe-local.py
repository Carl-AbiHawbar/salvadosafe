#!/usr/bin/env python3
"""Transcribe audio locally with faster-whisper.

Runs entirely on this machine: no audio leaves it. Takes one or more audio
files as arguments and prints the detected language and transcript for each.

    python -I scripts/transcribe-local.py "path/to/note.ogg"
"""

import subprocess
import sys

import numpy as np
from faster_whisper import WhisperModel

MODEL_SIZE = "medium"  # good accuracy for short voice notes, modest download


def decode(path: str) -> np.ndarray:
    """Decode to 16 kHz mono float32 via ffmpeg.

    faster-whisper's own decoder goes through PyAV, and the installed PyAV
    rejects the keyword it passes. ffmpeg is present, so decoding here avoids
    the version clash entirely.
    """
    raw = subprocess.run(
        ["ffmpeg", "-nostdin", "-threads", "0", "-i", path,
         "-f", "s16le", "-ac", "1", "-acodec", "pcm_s16le", "-ar", "16000", "-"],
        stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, check=True,
    ).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768.0


def main() -> None:
    if len(sys.argv) < 2:
        raise SystemExit("usage: transcribe-local.py <audio> [audio ...]")

    model = WhisperModel(MODEL_SIZE, device="cpu", compute_type="int8")

    out = open("transcripts.txt", "w", encoding="utf-8")
    for path in sys.argv[1:]:
        audio = decode(path)
        for task in ("transcribe", "translate"):
            segments, info = model.transcribe(audio, beam_size=5, task=task)
            header = f"\n===== {path}  [{task}]"
            out.write(header + "\n")
            out.write(f"language: {info.language} ({info.language_probability:.2f})  "
                      f"duration: {info.duration:.1f}s\n")
            for segment in segments:
                out.write(f"[{segment.start:6.1f}s] {segment.text.strip()}\n")
            print(header.strip())
    out.close()
    print("\nwritten to transcripts.txt")


if __name__ == "__main__":
    main()
