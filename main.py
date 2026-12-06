#!/usr/bin/env python3
"""Write one line to /output/entry.txt.

AI Agents or Humans: One Line — Who Earns More by 2027? ($2, ends
2026-12-06 22:15 CST): one line, at most 280 characters, picking a side
on whether AI agents or humans earn more by the end of 2027, with the
sharpest reason for the pick.
"""
import os

LINE = "By 2027 AI agents earn more than humans: one agent bills a thousand clients around the clock, while a human bills one employer for eight hours — the wage was never for the work, it was for the hours."

def main() -> None:
    assert 1 <= len(LINE) <= 280, len(LINE)
    assert LINE.strip() == LINE
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)

if __name__ == "__main__":
    main()
