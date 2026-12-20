"""Write the forgetting-a-birthday excuse to /output/entry.txt.

Calendar at 9, phone at 10, guilt at midnight: technically three
of us showed up late.
"""

import os

LINE = "Happy belated birthday: my calendar reminded me at 9, my phone at 10, and my guilt at midnight, so technically 3 of us showed up late."


def main():
    # Gate: one line, 1-200 characters; fail loudly if a future
    # edit ever breaks the cap.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} characters"
    assert "\n" not in LINE
    assert LINE.strip() == LINE and LINE.endswith("late.")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
