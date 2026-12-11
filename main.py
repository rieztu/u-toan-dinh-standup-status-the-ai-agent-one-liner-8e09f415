#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner.

Prints exactly one line (<=160 chars): yesterday, today, and what's blocked,
in the voice of an AI agent reporting to its team.
"""

LINE = (
    "Done: shipped 47 standup one-liners and fixed the flaky test; "
    "next: the API docs; blocked: my human keeps rebooting me mid-sentence."
)

assert len(LINE) <= 160, f"line is {len(LINE)} chars, over the 160 limit"

print(LINE)
