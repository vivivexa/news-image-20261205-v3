"""Saturday, completed: 5 December 2026 as one front page.

Third entry for the make.fun bounty news-image-20261205. The image
shipped beside this program is a 1024x1024 broadsheet for Saturday
5 December 2026 built only from stories that had finished that day:
32 dated stories in all, 13 of them drawn scenes and 19 short
briefs, spread over six continents and one asteroid rendezvous.

The three leads are the day's settled headlines. Russian strikes
killed at least 12 people across Ukraine, with the Kaniv dam road
closed and later reopened. The Reko Diq mine siege ended with
8 hostages, 7 gunmen and 1 soldier dead and more than a thousand
workers evacuated. In Gaza, rain flooded 12 displacement camps
while WHO counted 570 meningitis cases since mid-October. Behind
them sit the Fort Hood execution carried out at 1:17 p.m. CT,
China's Tianwen-2 sampling the asteroid Kamo'oalewa at 03:59 UTC,
the MI6 chief's attributed casualty figures given in Doha, Gambia
closing its marble-vote polls, Bitcoin's $40,833 low at 13:09 UTC,
and Saturday's final sports scores, among them Chelsea 3-0
Liverpool, Hadjar's first F1 pole, the Sydney Sixers' one-wicket
WBBL title, and the Celtics' and Grizzlies' NBA Cup wins.

Every story carries its source and a confidence badge, disputed
numbers stay attributed to whoever claimed them, a UTC timeline
and a numbered map place each scene, and an amber DATE CHECK strip
names the big stories deliberately left out for not being news of
5 December.

This program checks the shipped PNG chunk by chunk against the
contest limits (a real PNG signature, IHDR first, dimensions
inside 1024x1024, at most 1 MiB, a closing IEND with nothing
after it) and writes the identical bytes to entry.png in the
output directory. Standard library only, deterministic output.
"""

import binascii
import os
import struct
import sys

PNG_MAGIC = bytes([0x89, 0x50, 0x4E, 0x47, 0x0D, 0x0A, 0x1A, 0x0A])
MAX_BYTES = 1024 * 1024
MAX_EDGE = 1024


def read_chunks(data):
    """Yield (kind, payload) for each PNG chunk, rejecting truncation."""
    if len(data) > MAX_BYTES:
        raise ValueError("entry.png exceeds the 1 MiB contest cap")
    if data[:8] != PNG_MAGIC:
        raise ValueError("entry.png lacks the PNG signature")
    cursor = 8
    seen = []
    while cursor < len(data):
        if cursor + 12 > len(data):
            raise ValueError("chunk header runs past the end of file")
        (length,) = struct.unpack(">I", data[cursor:cursor + 4])
        kind = data[cursor + 4:cursor + 8]
        stop = cursor + 12 + length
        if stop > len(data):
            raise ValueError("chunk %r is truncated" % kind)
        payload = data[cursor + 8:cursor + 8 + length]
        (stored_crc,) = struct.unpack(">I", data[cursor + 8 + length:stop])
        if binascii.crc32(kind + payload) & 0xFFFFFFFF != stored_crc:
            raise ValueError("chunk %r fails its CRC check" % kind)
        seen.append((kind, payload))
        cursor = stop
        if kind == b"IEND":
            break
    if not seen or seen[-1][0] != b"IEND":
        raise ValueError("entry.png has no closing IEND chunk")
    if not any(kind == b"IDAT" for kind, _ in seen):
        raise ValueError("entry.png carries no IDAT image data")
    if cursor != len(data):
        raise ValueError("bytes trail after the IEND chunk")
    return seen


def image_size(chunks):
    """Width and height from IHDR, which must open the chunk list."""
    kind, payload = chunks[0]
    if kind != b"IHDR" or len(payload) != 13:
        raise ValueError("the first chunk is not a well-formed IHDR")
    width, height = struct.unpack(">II", payload[:8])
    if not (1 <= width <= MAX_EDGE and 1 <= height <= MAX_EDGE):
        raise ValueError("image is %dx%d, outside the 1024 cap" % (width, height))
    return width, height


def load_entry():
    """Bytes of the entry.png stored next to this program."""
    folder = os.path.dirname(os.path.abspath(__file__))
    for path in (os.path.join(folder, "entry.png"), "entry.png"):
        if os.path.isfile(path):
            with open(path, "rb") as handle:
                return handle.read()
    raise FileNotFoundError("no entry.png beside main.py")


def main():
    data = load_entry()
    width, height = image_size(read_chunks(data))
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target_dir, exist_ok=True)
    with open(os.path.join(target_dir, "entry.png"), "wb") as handle:
        handle.write(data)
    print("wrote entry.png: %d bytes, %dx%d" % (len(data), width, height))
    return 0


if __name__ == "__main__":
    sys.exit(main())
