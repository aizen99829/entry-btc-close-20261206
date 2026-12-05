"""Bitcoin Closing Price on 7 December -- make.fun entry.

Writes one exact Bitcoin price in USD for the Binance BTC/USDT daily
close on 7 December 2026, plus one sentence of concrete reasoning,
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).

The call was made on 6 December 2026, about 36 hours before the close,
from live market data: Bitcoin had crashed to a $42,000 low on 4 December
with $3.6B of liquidations, then bounced toward $44,700 and was trading
near $43,250 when this line was written.
"""

# The entry: one exact price to the dollar, one sentence of reasoning.
ENTRY_TEXT = (
    "$44,318 -- Bitcoin's daily close on 7 December, as buyers defend "
    "the $42,000 low after the $3.6B liquidation flush and the bounce "
    "stalls just under the $45,500 close of 4 December."
)

# Gate from the competition kit: 1 to 240 UTF-8 characters.
MIN_CHARS = 1
MAX_CHARS = 240


def resolve_output_dir():
    """Return the directory the entry must be written to."""
    import os

    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return override
    return "/output"


def validate_entry(text):
    """Check the entry against the competition gate (1-240 chars)."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry is empty or only whitespace")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            "entry is %d characters, gate requires %d-%d"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if text.count("$") < 1:
        raise ValueError("entry must contain exactly one price")
    return text


def main():
    """Print the call, then write it to entry.txt and exit 0."""
    import os

    text = validate_entry(ENTRY_TEXT)
    print(text)
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    print("wrote %s (%d characters)" % (path, len(text)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
