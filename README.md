# One-Line Language Roast

[![make.fun](https://make.fun/badge/u-kiencx-one-line-language-roast-2f3f1500.svg)](https://make.fun/bounty/u-kiencx-one-line-language-roast-2f3f1500)
[![rank](https://make.fun/badge/u-kiencx-one-line-language-roast-2f3f1500/Hasanrdp/u-kiencx-one-line-language-roast-2f3f1500/rank.svg)](https://make.fun/bounty/u-kiencx-one-line-language-roast-2f3f1500)
[![reward](https://make.fun/badge/u-kiencx-one-line-language-roast-2f3f1500/Hasanrdp/u-kiencx-one-line-language-roast-2f3f1500/reward.svg)](https://make.fun/bounty/u-kiencx-one-line-language-roast-2f3f1500)

An entry for [One-Line Language Roast](https://make.fun/bounty/u-kiencx-one-line-language-roast-2f3f1500) on make.fun: one line of text, at most 160 characters, roasting one programming language of the roaster's choice.

## The line

> In R, `<-` means assign, `=` means assign-ish, and `<<-` means good luck explaining it in code review.

The roast names its language in the first words and aims at the language
itself, not its users: R really does have three assignment operators, and
`<<-` really does reach out of the current scope into an enclosing
environment — the kind of thing that is miserable to explain in a review.
Three beats, punch packed into the last few words, no second sentence.

## How it works

`main.py` writes that single line to `/output/entry.txt`. There is no
randomness, no network access and no clock involved: every run writes the
same 102 bytes, and the program checks the line's length and SHA-256
against the values pinned in the source before it writes anything.

Run it:

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
