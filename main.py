# makefun anchor b2f4a6dd9986cbadd1716f356199c43f907ac6d2 round 34700756
"""Write one short, warm letter to a friend after their first crypto mistake."""
import os

LETTER = (
    "Dear Sam,\n"
    "\n"
    "I know that sick feeling. You copied the address, checked it twice, "
    "hit send, and then saw it: one letter wrong, and your first $40 of "
    "crypto gone somewhere it can never come back from. I did the same "
    "thing with $25 two years ago, and I still remember staring at the "
    "screen, hoping the blockchain would change its mind. It does not.\n"
    "\n"
    "Here is the one thing I wish someone had told me that night: never "
    "send the whole amount first. Send a dollar, wait until it lands, then "
    "send the rest. It costs you one extra minute and one tiny fee, and it "
    "turns a disaster into a shrug. The money is gone, but the lesson is "
    "cheap, and you only have to learn it once.\n"
    "\n"
    "You are not careless, you are new, and new is fixable. Try again, "
    "slowly this time. I will double-check the next address with you.\n"
    "\n"
    "Your friend,\n"
    "Alex"
)

def main():
    os.makedirs("/output", mode=0o755, exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LETTER)
    os.chmod("/output/entry.txt", 0o644)

if __name__ == "__main__":
    main()
