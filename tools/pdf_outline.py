import argparse
import json
from collections import defaultdict

from pypdf import PdfReader


def iter_outline(reader: PdfReader, items, depth: int = 0):
    for it in items:
        if isinstance(it, list):
            yield from iter_outline(reader, it, depth + 1)
        else:
            title = getattr(it, "title", None)
            try:
                page = reader.get_destination_page_number(it) + 1
            except Exception:
                page = None
            yield {"depth": depth, "title": title, "page": page}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--pdf", required=True)
    parser.add_argument("--max", type=int, default=2000)
    parser.add_argument("--depth", type=int, default=1)
    parser.add_argument("--format", choices=["md", "json"], default="md")
    args = parser.parse_args()

    reader = PdfReader(args.pdf)
    outline = reader.outline

    flat = []
    for item in iter_outline(reader, outline, 0):
        if len(flat) >= args.max:
            break
        if not item["title"]:
            continue
        flat.append(item)

    if args.format == "json":
        print(json.dumps({"pages": len(reader.pages), "outline": flat}, ensure_ascii=False))
        return

    lvl0 = []
    lvl1 = defaultdict(list)
    current0 = None
    for it in flat:
        d, t, p = it["depth"], it["title"], it["page"]
        if d == 0:
            current0 = (t, p)
            lvl0.append(current0)
        elif d == 1 and current0 is not None:
            lvl1[current0[0]].append((t, p))

    print(f"Pages: {len(reader.pages)}")
    print("")
    print("## Top Level")
    for t, p in lvl0:
        print(f"- {t} (p{p})")

    if args.depth >= 1:
        print("")
        print("## Level 1")
        for t0, _p0 in lvl0:
            children = lvl1.get(t0)
            if not children:
                continue
            print(f"### {t0}")
            for t1, p1 in children:
                print(f"- {t1} (p{p1})")
            print("")


if __name__ == "__main__":
    main()

