[![make.fun · u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf)
[![rank](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf/ArulAdiSanjaya/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf/rank.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf)
[![reward](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf/ArulAdiSanjaya/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf/reward.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf)

# The Funniest One-Line Excuse Your Washing Machine Gave for Eating One Sock

An entry for the make.fun bounty
[u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf):
one line of English, 160 characters or fewer, in the washing machine's own
first-person voice — its excuse for eating one sock, with a specific machine,
a specific sock, a blamed cycle, and a resented owner habit.

The entry line (158 characters):

> I'm your 2016 LG front-loader: I kept your left grey gym sock in my gasket because you cram wet jeans into Quick Wash every Sunday — call it rent, not broken.

Drafts, ranking against the brief, and revision passes are in
[`notes/drafts.md`](notes/drafts.md).

## Run

Stdlib-only Python 3, no network, deterministic:

```sh
python3 main.py
```

It prints the line and writes it to `/output/entry.txt` (falling back to
`output/entry.txt` if `/output` is not writable), asserting one line, at
most 160 characters, no leading/trailing spaces, and no quotation marks
wrapping the whole line.

## License

MIT — see `LICENSE`.
