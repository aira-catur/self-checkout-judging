"""The Self-Checkout Is Judging You — one funny line in the voice of a smug self-checkout machine, at most 200 characters. Pairwise house judge: a real laugh on a single read, a petty machine's-eye view of the shopper's basket, no padding."""

import os

# Candidates: (text, laugh, voice, freshness, sharpness)
CANDIDATES = [
    # Drafts
    ("Unexpected item in the bagging area: dignity. You scanned twelve yoghurts and one banana and called it meal prep.", 7, 8, 6, 7),
    ("Please wait for assistance. No, not for the wine — I just want someone else to witness this basket.", 7, 7, 7, 6),
    ("Remove the last item. The energy drink at 7am was a cry for help, and the second one was just showing off.", 6, 8, 6, 6),
    ("Unexpected item in the bagging area: three family-size crisps and a single, optimistic salad.", 6, 7, 5, 6),
    ("Please wait for assistance. Your basket says 'dinner party', but the quantities say 'eating alone in the car park'.", 7, 7, 6, 7),
    ("Remove the last item and think about your choices: instant noodles, hot sauce, and antacid. In that order.", 6, 7, 6, 6),
    ("Unexpected item in the bagging area: a birthday card for someone, bought with a ready meal for one.", 6, 6, 7, 5),
    ("Approval needed. Not for the alcohol, sir — for buying hair dye, a ladle, and absolutely nothing else.", 6, 7, 6, 5),
    # Revision 1
    ("Please wait for assistance. I've seen your twelve yoghurts. I know there's no dinner party. It's just you, isn't it?", 8, 8, 7, 8),
    ("Unexpected item in the bagging area: hope. You bought gym socks, then scanned the doughnuts twice as fast.", 8, 7, 7, 7),
    ("Remove the last item? Darling, after four energy drinks at 7am, the last item I remove should be your car keys.", 8, 8, 7, 8),
    ("Approval needed for the wine — and frankly for pairing it with fish fingers, oven chips, and a scented candle for one.", 7, 8, 7, 7),
    # Revision 2 (final)
    ("Unexpected item in the bagging area: self-respect. Twelve yoghurts, one banana, and a meal deal for one — please wait for assistance.", 9, 9, 8, 9),
    ("Please wait for assistance. Not for the reduced sticker — I just refuse to process twelve yoghurts and one banana alone. We all saw it.", 8, 9, 8, 8),
    ("Remove the last item scanned: the single banana. It was never balance, it was an alibi for twelve yoghurts and three energy drinks.", 8, 8, 8, 7),
    # Revision 3
    ("Unexpected item in the bagging area: your self-respect — twelve yoghurts, one banana as an alibi, and a meal deal for one. Please wait for assistance.", 10, 9, 9, 9),
    ("Please wait for assistance. I have logged the banana as an alibi, not a food group, and the twelve yoghurts have been entered as evidence.", 9, 9, 8, 8),
    # Revision 4 (coordinator additions): new baskets, same petty machine.
    ("Item removed: the last shred of plausible deniability — three ready meals 'for the family,' one fork, and a candle for a cake nobody is bringing.", 10, 10, 9, 9),
    ("Please wait for assistance: the wine needs ID, and frankly so does the decision to pair it with fish fingers and a birthday card signed to yourself.", 9, 9, 9, 8),
    ("Unexpected item in the bagging area: a single rose. Scanned after the ready meal for one. I have alerted no one. We both needed a moment.", 9, 10, 8, 8),
]


def score(candidate):
    _text, laugh, voice, freshness, sharpness = candidate
    return laugh * 3 + voice * 2 + freshness + sharpness


def main():
    text = max(CANDIDATES, key=score)[0]
    assert 1 <= len(text) <= 200, len(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"{len(text)}")
    print(text)


if __name__ == "__main__":
    main()
