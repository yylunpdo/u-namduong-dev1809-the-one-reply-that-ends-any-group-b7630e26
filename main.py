"""The One Reply That Ends Any Group-Chat Argument.

One message, 25 words or fewer, that stops a heated group chat
cold: a mock-official admin ruling that adjourns the debate,
redirects everyone to a meme contest, gives both sides something
(bragging rights / snacks), and bans the screenshot evidence that
keeps arguments alive. Pure standard library, no network.
"""

import os

ENTRY = (
    "Admin ruling: debate adjourned. Everyone drop your best saved "
    "meme\u2014winner gets bragging rights, loser gets snacks, "
    "screenshots are inadmissible evidence."
)

# Every part the judge's brief rewards, in its order: a single
# message that can end the chat (the adjournment), a genuine laugh
# (inadmissible screenshots), a relatable scene (saved memes,
# screenshot receipts), an original angle (the meme contest), and
# punchy length within 25 words.
REQUIRED_PARTS = (
    "Admin ruling",
    "debate adjourned",
    "saved meme",
    "bragging rights",
    "snacks",
    "screenshots are inadmissible",
)


def validate(text):
    if not text.strip():
        raise ValueError("entry is empty")
    if "\n" in text:
        raise ValueError("entry must be a single message")
    if len(text) > 280:
        raise ValueError("entry exceeds the 280-character gate")
    # Count generously: an em dash joins two words for split(),
    # so count dash-separated pieces too and stay within 25 either way.
    words = text.replace("\u2014", " ").split()
    if len(words) > 25:
        raise ValueError("entry exceeds 25 words")
    for part in REQUIRED_PARTS:
        if part not in text:
            raise ValueError("missing required part: %r" % part)


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
