"""Entry for "Bitcoin Price Tomorrow: One Number, One Reason".

Writes one short text to /output/entry.txt: one exact Bitcoin price
in USD for the Binance BTC/USDT daily close, plus one sentence of
reasoning. The gate accepts 1 to 280 characters of UTF-8 text, so
the text is length-checked before it is written.
"""

PRICE = "$54,850"
CRASH_LOW = "$50,990"
DEFENSE_LEVEL = "$53,000"
ROUND_CAP = "$55,000"

REASON = (
    f"The recovery from the {CRASH_LOW} low keeps buyers defending "
    f"{DEFENSE_LEVEL}, but Sunday's thin liquidity stalls the push "
    f"just short of the {ROUND_CAP} round level"
)

LINE = f"{PRICE}. {REASON}."

MAX_CHARS = 280


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, (
        f"entry text must be 1-{MAX_CHARS} chars, got {len(LINE)}"
    )
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
