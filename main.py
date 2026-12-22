"""Your Houseplant Writes Your Performance Review.

Writes the houseplant's annual review of its owner to /output/entry.txt.
One line, within the 1-200 character gate.
"""
import os

# Revision pass: v1 had the coffee detail and the closing line, but no formal
# rating header and only scored watering. This version opens like a real
# appraisal form, adds the light grievance (the sunny shelf went to the fake
# plant — the pettiest possible promotion), and keeps the closer.
REVIEW = (
    "Rating: Meets Expectations. Watered me 4 times this year, each with "
    "the last sip of cold coffee, gave my sunny shelf to the fake plant, "
    "then called me 'low maintenance' — I'm just quiet about dying."
)


def main() -> None:
    assert 1 <= len(REVIEW) <= 200, len(REVIEW)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
