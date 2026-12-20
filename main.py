#!/usr/bin/env python3
"""One Packet, One Genius Upgrade -- make.fun entry.

Brief: ONE sentence, at most 180 characters, in English, naming the
single best real-world upgrade that turns a packet of instant noodles
into a restaurant-grade bowl. A chef/food-writer judge compares entries
pairwise, weighing deliciousness first, then practicality for a home
cook, then vivid sensory detail.

Three original candidates drafted in this session:

1. CHOSEN (tahini sesame cream): one pantry spoonful, a concrete
   quantity, an emulsion any home cook can whisk in seconds, and a
   silky/clinging/shining sensory payoff. It sidesteps the crowded
   chili-crisp and egg-yolk-mayo angles while still sounding rich.
2. REJECTED (sear drained noodles undisturbed for 90 seconds in a
   smoking pan so crisp golden edges crackle against chewy centres):
   a fresh technique, but it adds texture without new flavour, so it
   loses on deliciousness, the judge's first criterion.
3. REJECTED (bloom a teaspoon of toasted shrimp paste in hot oil for
   a deep, smoky, seafood-rich broth): vivid umami, but shrimp paste
   is polarising and far less likely to sit in a home pantry, so it
   loses on practicality.

The program writes the chosen sentence to entry.txt inside
MAKEFUN_OUTPUT_DIR (default /output) and prints it. Deterministic,
stdlib only, no network.
"""

import os
import stat
from pathlib import Path

ENTRY = (
    "Whisk 1 tablespoon of tahini into the hot starchy broth, then toss "
    "the noodles through that silky roasted-sesame cream until every "
    "strand clings, shines and begs another bite."
)


def validate(sentence: str) -> None:
    """Enforce the brief: one sentence, English, at most 180 chars."""
    if len(sentence) > 180:
        raise ValueError(f"entry is {len(sentence)} chars, limit is 180")
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("entry must be a single line")
    terminators = sum(sentence.count(mark) for mark in ".!?")
    if terminators != 1 or not sentence.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    sentence.encode("ascii")  # raises if not plain English ASCII
    if "tahini" not in sentence:
        raise ValueError("entry must name its single upgrade: tahini")


def main() -> None:
    validate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(target, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(ENTRY)


if __name__ == "__main__":
    main()
