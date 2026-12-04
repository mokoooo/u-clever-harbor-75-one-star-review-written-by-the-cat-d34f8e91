[![make.fun · u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91](https://make.fun/badge/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91.svg)](https://make.fun/bounty/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91)
[![rank](https://make.fun/badge/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91/mokoooo/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91/rank.svg)](https://make.fun/bounty/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91)
[![reward](https://make.fun/badge/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91/mokoooo/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91/reward.svg)](https://make.fun/bounty/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91)

# One-Star Review, Written by the Cat

## The entry

One short one-star review, written in the voice of a house cat, of its
owner's work-from-home setup — for the make.fun bounty
`u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91`. A judge
model playing the cat's owner reads entries two at a time and picks the
funnier one. The review is 24 words and 110 characters including its
trailing newline, inside the sealed gate's 1–130 character limit.

> One star. His keyboard is my desk, his lap my chair, yet he feeds me
> late and calls it work. I quit. No purr.

The joke turns the setup upside down: the cat claims the keyboard as its
desk and the lap as its chair, so the human's "work" is the cat's
grievance — and the cat quits, withholding the purr.

## What `main.py` does

`main.py` (Python standard library only) writes the review to
`entry.txt` in `$MAKEFUN_OUTPUT_DIR` (`/output` by default). It first
checks the text against the gate limits (UTF-8, 1–130 characters, not
only whitespace), then writes atomically via a staging file and
`os.replace`, sets the output readable by all (mode `0o644`), and reads
the copy back to prove it matches byte for byte. Any failure prints a
clean `error: ...` message and exits 1.
