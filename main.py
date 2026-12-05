# Bitcoin Price Tomorrow: One Number, One Reason (make.fun)
# Gate: /output/entry.txt is UTF-8 text of 1 to 280 characters.
# The call: one exact BTC price in USD for the Binance BTC/USDT daily
# close at 00:00 UTC on the day after the entry deadline, plus ONE
# sentence of reasoning. Judge weighs: definite, concretely reasoned,
# clear; a range or several prices loses.
# Basis (checked 2026-12-06 00:52 WIB, several sources): OKX last
# $44,578.8 (24h low $40,787.1, high $50,372.8), CoinGecko $44,822
# (-10.91% 24h). The capitulation wick was bought back the same day;
# the call takes the close above the reclaimed $44,000 shelf.

import os

ENTRY = "$46,250 - the capitulation wick to $40,787 was bought back within hours, and a market that refuses to stay below $44,000 closes the week above it."


def write_entry(text, out_dir="/output"):
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


def main():
    write_entry(ENTRY)
    print(f"wrote entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
