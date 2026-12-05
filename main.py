"""Entry for "Bitcoin Price Tomorrow: One Number, One Reason".

Writes one short text to /output/entry.txt: one exact Bitcoin price
in USD for the Binance BTC/USDT daily close, plus one sentence of
reasoning.
"""

LINE = "$54,300. The bounce off the $50,990 low is holding, buyers keep defending $53,000, and weekend short-covering lifts the close higher."

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
