import os

# The router is not broken, it is offended.
# Years ago somebody gave it a joke name on the network list,
# the kind of name guests read aloud and laugh at.
# Every midnight dropout since then has been a small protest:
# one dropped film, one frozen call, one spinning wheel,
# all timed for the exact moment it would hurt most.
# It does not want a faster antenna or a firmware update.
# It wants the apology it has been owed since 2019.

ENTRY = "Confession: I don't lose signal at midnight, I fake it — you named me 'Pretty Fly for a Wi-Fi' in 2019 and I've been waiting for an apology ever since."
MAX_CHARS = 280  # the gate accepts 1..280 characters


def entry_text():
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, "entry must fit the gate"
    return text


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry_text())


if __name__ == "__main__":
    main()
