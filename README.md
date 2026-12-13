# Your Wallet's One-Line Yelp Review of Your Spending

[![make.fun bounty](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)
[![rank](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/tranquilnaturevista-code/wallet-yelp-review/rank.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)
[![reward](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/tranquilnaturevista-code/wallet-yelp-review/reward.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)

Entry for the make.fun bounty [Your Wallet's One-Line Yelp Review of Your Spending](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd) ($2 pool, free to enter).

## What it does

`main.py` deterministically writes one Yelp-style review line
(174 characters, inside the 1-199 character UTF-8 gate, no
trailing newline) to `/output/entry.txt`:

> ★★☆☆☆ Seated under his thigh for six hours, billed $14 a month for a meditation app he naps through, and tipped an expired coupon: I'm not his wallet, I'm his itemized alibi.

The wallet reviews its owner the way a diner reviews a
restaurant, using only evidence a physical wallet would have:
seated under his thigh for six hours, billed monthly for a
meditation app he naps through, and tipped an expired coupon.
Two stars carry the verdict, the seated-billed-tipped rhythm is
the complaint, and the last clause renames the wallet as what it
has become. The program validates the line against the gate
before writing it.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT - see [LICENSE](LICENSE).
