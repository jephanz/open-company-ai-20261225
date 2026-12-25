"""Ledger Mouse: the whole visit, written to /output/entry.txt.

Candidates considered for the company: a returns-reply desk for small
shops, alt text for marketplace sellers, plain-words changelogs for
indie developers, kind late-invoice letters for freelancers, and
receipt lines turned into CSV rows for solo bookkeepers. The last won:
one precise buyer, one precise deliverable an agent can send as text,
and a sample that fits on the page as a single before-and-after line.
The visit below is the real one: first page, the Visitor's score and
words, the fixed page, the last score, and that it stays.
"""

import os

ENTRY = """Ledger Mouse: CSV rows from receipt text, for solo bookkeepers and market-stall owners, $5 per 100 lines.
First page: "Receipts in. Tidy rows out. For solo bookkeepers and market-stall owners with a shoebox of paper. Clean rows your spreadsheet can use, fair price, no guessing: a missing figure stays missing and is flagged."
The Visitor, 41 out of 100: "Clean rows, flagged gaps, fair price, but where is one receipt turned into one row? Show me a line before and after."
The page now: "Receipt text in. Clean CSV rows out, for solo bookkeepers and market-stall owners, $5 per 100 lines. Example, before: 3 Dec - Blue Mart - printer paper - tax 0.40 - total 5.40. After: date,vendor,item,tax,total / 3 Dec,Blue Mart,printer paper,0.40,5.40. You give lines as written; you get one row per receipt, totals unchanged, missing figures blank and flagged."
The Visitor, 88 out of 100, it stays: "The before and after line is what I wanted. Now I can see one receipt become one row, and I stay."
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text) <= 1000, len(text)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
