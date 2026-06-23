"""Speech-to-Text (ASR) Directory — curated registry.

A catalog of **speech recognition / speech-to-text (ASR)** options — open-source
inference engines & runtimes, research toolkits, and managed transcription APIs.

This is the *speech-to-text* catalog — distinct from text-to-speech. Each entry
records: name, org, category, whether it is open source, its license (or
"Proprietary"), a short note, and a canonical link (GitHub repo for OSS, homepage
for hosted services). Uncertain licenses/URLs are omitted.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum


class Category(Enum):
    oss_engine = "oss_engine"
    oss_toolkit = "oss_toolkit"
    managed_api = "managed_api"

    @property
    def label(self) -> str:
        return {
            "oss_engine": "Open-Source Engines & Runtimes",
            "oss_toolkit": "Open-Source ASR Toolkits",
            "managed_api": "Managed STT APIs",
        }[self.value]


@dataclass(frozen=True)
class Tool:
    name: str
    org: str
    category: Category
    url: str               # GitHub repo for OSS, homepage for hosted services
    open_source: bool
    license: str           # SPDX-ish id, or "Proprietary"
    note: str = ""
    tags: tuple[str, ...] = field(default_factory=tuple)


# ---------------------------------------------------------------------------
# Registry — curated, public ASR / speech-to-text options (links only).
# Licenses verified to best effort; uncertain ones omitted.
# ---------------------------------------------------------------------------
TOOLS: list[Tool] = [
    # --- Open-source engines & runtimes ---
    Tool("Whisper", "OpenAI", Category.oss_engine,
         "https://github.com/openai/whisper", True, "MIT",
         note="Robust multilingual speech-recognition model + reference code.",
         tags=("whisper", "multilingual", "popular")),
    Tool("faster-whisper", "SYSTRAN", Category.oss_engine,
         "https://github.com/SYSTRAN/faster-whisper", True, "MIT",
         note="Fast Whisper inference via CTranslate2.",
         tags=("whisper", "fast")),
    Tool("whisper.cpp", "ggerganov", Category.oss_engine,
         "https://github.com/ggerganov/whisper.cpp", True, "MIT",
         note="Whisper inference in C/C++ for CPU and edge (GGML/GGUF).",
         tags=("whisper", "cpp", "edge")),
    Tool("WhisperX", "Max Bain", Category.oss_engine,
         "https://github.com/m-bain/whisperX", True, "BSD-2-Clause",
         note="Whisper + alignment & diarization for word-level timestamps.",
         tags=("whisper", "diarization", "alignment")),
    Tool("Distil-Whisper", "Hugging Face", Category.oss_engine,
         "https://github.com/huggingface/distil-whisper", True, "MIT",
         note="Distilled, smaller & faster Whisper variants.",
         tags=("whisper", "distilled")),
    Tool("Vosk", "Alpha Cephei", Category.oss_engine,
         "https://github.com/alphacep/vosk-api", True, "Apache-2.0",
         note="Offline, lightweight ASR for many languages and devices.",
         tags=("offline", "lightweight")),

    # --- Open-source ASR toolkits ---
    Tool("NVIDIA NeMo", "NVIDIA", Category.oss_toolkit,
         "https://github.com/NVIDIA/NeMo", True, "Apache-2.0",
         note="Toolkit with state-of-the-art ASR models (Parakeet/Canary).",
         tags=("toolkit", "sota")),
    Tool("Kaldi", "Kaldi", Category.oss_toolkit,
         "https://github.com/kaldi-asr/kaldi", True, "Apache-2.0",
         note="The classic, high-performance speech-recognition toolkit.",
         tags=("toolkit", "classic")),
    Tool("SpeechBrain", "SpeechBrain", Category.oss_toolkit,
         "https://github.com/speechbrain/speechbrain", True, "Apache-2.0",
         note="PyTorch toolkit for ASR and other speech tasks.",
         tags=("toolkit", "pytorch")),
    Tool("ESPnet", "ESPnet", Category.oss_toolkit,
         "https://github.com/espnet/espnet", True, "Apache-2.0",
         note="End-to-end speech processing toolkit (ASR / TTS / ST).",
         tags=("toolkit", "end-to-end")),
    Tool("Coqui STT", "Coqui", Category.oss_toolkit,
         "https://github.com/coqui-ai/STT", True, "MPL-2.0",
         note="Deep-learning speech-to-text engine (DeepSpeech lineage).",
         tags=("deepspeech",)),

    # --- Managed STT APIs ---
    Tool("Deepgram", "Deepgram", Category.managed_api,
         "https://deepgram.com", False, "Proprietary",
         note="Low-latency speech-to-text API.",
         tags=("api", "low-latency", "popular")),
    Tool("AssemblyAI", "AssemblyAI", Category.managed_api,
         "https://www.assemblyai.com", False, "Proprietary",
         note="Speech-to-text plus audio-intelligence APIs.",
         tags=("api", "audio-intelligence")),
    Tool("Speechmatics", "Speechmatics", Category.managed_api,
         "https://www.speechmatics.com", False, "Proprietary",
         note="Accurate, multilingual speech-to-text.",
         tags=("api", "multilingual")),
    Tool("Amazon Transcribe", "AWS", Category.managed_api,
         "https://aws.amazon.com/transcribe/", False, "Proprietary",
         note="Amazon's managed speech-to-text service.",
         tags=("api", "aws")),
    Tool("Google Speech-to-Text", "Google", Category.managed_api,
         "https://cloud.google.com/speech-to-text", False, "Proprietary",
         note="Google Cloud speech-recognition API.",
         tags=("api", "gcp")),
    Tool("Azure AI Speech", "Microsoft", Category.managed_api,
         "https://azure.microsoft.com/products/ai-services/ai-speech", False, "Proprietary",
         note="Microsoft's speech-to-text (and speech) service.",
         tags=("api", "azure")),
]
