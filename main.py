import os

# Letters become spaces, leaving the counts separated for split().
_TO_SPACE = bytes.maketrans(b"abcdefghijklmnopqrstuvwxyz", b" " * 26)
# One-byte strings for a-z, indexed by letter byte value minus 97.
_ONE = (
    b"a", b"b", b"c", b"d", b"e", b"f", b"g", b"h", b"i", b"j", b"k", b"l",
    b"m", b"n", b"o", b"p", b"q", b"r", b"s", b"t", b"u", b"v", b"w", b"x",
    b"y", b"z",
)


def _build_runs(cap=128):
    # runs[letter_byte][n] is that letter repeated n times, for n up to cap.
    # Slicing one long run per letter builds the table faster than
    # multiplying out every length. Slots below 'a' are never indexed.
    runs = [()] * 97
    for i in range(26):
        big = _ONE[i] * cap
        runs.append([big[:n] for n in range(cap + 1)])
    return runs


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    letters = data.translate(None, b"0123456789\n")
    if len(data) > 8192:
        # Looking runs up in a prebuilt table beats multiplying each run
        # out, and a small cache of count values beats parsing every count
        # with int(); both only pay off on large inputs. A cached 0 marks a
        # count over 999, parsed with int() on the spot (rare).
        runs = _build_runs()
        cache = {b"%d" % i: i for i in range(1, 1000)}
        raw = data.translate(_TO_SPACE).split()
        counts = list(map(cache.get, raw, [0] * len(raw)))
        parts = [runs[l][n] if n <= 128 and n else _ONE[l - 97] * (n or int(r))
                 for l, n, r in zip(letters, counts, raw)]
    else:
        counts = list(map(int, data.translate(_TO_SPACE).split()))
        parts = [_ONE[l - 97] * n for l, n in zip(letters, counts)]
    parts.append(b"\n")
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "wb") as f:
        f.write(b"".join(parts))


main()
