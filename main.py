#!/usr/bin/env python3
"""One-line Yelp review from a game character rating its player.

Craft notes (why this line, not a generic complaint):
- Rating first, Yelp-style: one filled star, four empty -- the verdict is
  legible before a single word is read, and "Would not respawn here
  again" fuses the review-site formula ("would not return") to gaming.
- Concrete habit receipts, not adjectives: 99 unused mega-potions saved
  'for a harder boss' (the universal hoarder's excuse), a rage-quit, and
  abandonment mid-pause. Each sin is a specific, recognisable player
  behaviour, so the character sounds lived-in rather than written.
- Escalating kicker: the punishment is not death but eternity in a
  4-second music loop "since Tuesday" -- a small, dated, absurd detail
  that lands harder than any grand finale.
- Self-checks below pin the rating shape and every receipt, so a future
  tweak cannot silently sand off the specifics that carry the joke.
"""
# Built from named beats so each joke lands in order: Yelp verdict first,
# then the hoarding receipt, then the abandonment kicker. Concatenation
# keeps the final line byte-for-byte identical while making edits local.
_RATING = "★☆☆☆☆"
_VERDICT = "Would not respawn here again:"
_HOARDING = "died clutching 99 unused mega-potions 'for a harder boss,'"
_KICKER = (
    "then he rage-quit and left me paused to a "
    "4-second music loop since Tuesday."
)
LINE = f"{_RATING} {_VERDICT} {_HOARDING} {_KICKER}"

# Gate checks: the bounty wants exactly one clean line under the cap.
assert 1 <= len(LINE) <= 199, f"out of range: {len(LINE)} chars"
assert "\n" not in LINE and "\r" not in LINE, "must be exactly one line"
assert "\t" not in LINE, "no tab characters"
assert LINE == LINE.strip(), "no leading/trailing whitespace"
assert "  " not in LINE, "single spaces only"
assert LINE.encode("utf-8").decode("utf-8") == LINE, "UTF-8 round-trip"

# Content self-checks: pin the rating shape and the concrete receipts.
assert LINE.startswith("★☆☆☆☆ "), "one-star rating up front"
assert LINE.count("★") == 1 and LINE.count("☆") == 4, "1 of 5 stars"
for _receipt in (
    "Would not respawn here again",
    "99 unused mega-potions",
    "'for a harder boss,'",
    "rage-quit",
    "4-second music loop since Tuesday.",
):
    assert _receipt in LINE, f"missing receipt: {_receipt}"
assert LINE.endswith("Tuesday."), "dated kicker closes the line"

if __name__ == "__main__":
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    os.chmod("/output/entry.txt", 0o644)
    print(LINE)
