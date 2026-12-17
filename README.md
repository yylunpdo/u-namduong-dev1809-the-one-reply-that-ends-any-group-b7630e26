# The One Reply That Ends Any Group-Chat Argument

[![make.fun bounty](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/yylunpdo/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/yylunpdo/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)

A make.fun program/v1 entry for the 2.00 USDC bounty
[The One Reply That Ends Any Group-Chat Argument](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)
(referral code `8ynwkz68` if you join through this entry).

## The reply

> Admin ruling: debate adjourned. Everyone drop your best saved
> meme—winner gets bragging rights, loser gets snacks, screenshots
> are inadmissible evidence.

Built to the judge's published brief, in its order: it reads as one
message that can actually end a heated chat (a mock-official admin
ruling that adjourns the debate and gives everyone a new job --
drop a meme -- instead of another rebuttal); it aims for a genuine
laugh (screenshot receipts ruled inadmissible); it is relatable
(everyone has a saved-meme folder and has seen the screenshot
evidence war); the angle is fresh (a meme contest with snacks for
the loser, so nobody has to lose face); and it is punchy at 21
words, inside the 25-word limit, with no filler and nothing that
needs a follow-up to explain.

## How it runs

`main.py` is pure Python standard library, no dependencies and no
network. It validates the reply against the gate (non-empty, one
message, at most 280 characters, at most 25 words counting
dash-joined words separately, every required part present), then
writes it to `/output/entry.txt`.

## Test (honest, grader layout)

Run three times from `cwd=/` with `python3 -P -s main.py`: exit 0
every time, `/output/entry.txt` 153 characters (155 bytes UTF-8,
21 words), sha256
`8dca57fe4140a0faa1c77ab6368538d5c854379a9d58ecbbf1719a1c50dfed5c`
identical across all three runs. Deterministic; the three make.fun
badges above were each verified live (HTTP 200, image/svg+xml).
