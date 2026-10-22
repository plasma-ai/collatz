"""Render only the source sections permitted for the L824 examination.

Usage: python -I -S -B source_crops.py JOURNAL_PDF OUTPUT_DIRECTORY
Requires installed pdftotext and pdftoppm. No repository imports or network.
The PDF is the 22-page journal edition, printed pages 319--340.
Text outside permitted regions is used only as layout data to locate the
stated boundary; it is never printed or rendered into the output images.
"""

from pathlib import Path
import json
import math
import subprocess
import sys
import xml.etree.ElementTree as ET


def page_layout(pdf: Path, page_number: int):
    data = subprocess.check_output(
        ["pdftotext", "-f", str(page_number), "-l", str(page_number),
         "-bbox-layout", str(pdf), "-"]
    )
    # This edition's text encoding includes XML-illegal control glyphs.
    # Remove only those controls for layout parsing, never alter the PDF.
    data = bytes(b for b in data if b >= 32 or b in (9, 10, 13))
    root = ET.fromstring(data)
    page = next(x for x in root.iter() if x.tag.rsplit("}", 1)[-1] == "page")
    lines = []
    for node in page.iter():
        if node.tag.rsplit("}", 1)[-1] != "line":
            continue
        words = [x.text or "" for x in node.iter()
                 if x.tag.rsplit("}", 1)[-1] == "word"]
        lines.append((" ".join(words), float(node.attrib["yMin"]),
                      float(node.attrib["yMax"])))
    lines.sort(key=lambda row: row[1])
    return float(page.attrib["width"]), float(page.attrib["height"]), lines


def unique_line(lines, phrase):
    found = [i for i, row in enumerate(lines) if phrase in row[0]]
    if len(found) != 1:
        raise RuntimeError("Source section boundary is absent or ambiguous")
    return found[0]


def main() -> int:
    if len(sys.argv) != 3:
        raise SystemExit("Expected JOURNAL_PDF OUTPUT_DIRECTORY")
    pdf = Path(sys.argv[1]).resolve()
    out = Path(sys.argv[2]).resolve()
    out.mkdir(parents=True, exist_ok=True)
    records = []
    for printed in (320, 324, 325, 326, 327, 328, 329, 330, 340):
        page_number = printed - 318
        width, height, lines = page_layout(pdf, page_number)
        top, bottom = 0.0, height
        if printed == 320:
            begin = unique_line(lines, "NOTATION AND STATEMENTS")
            end = unique_line(lines, "By Laurent series")
            top = lines[begin][1] - 2
            bottom = lines[end][1] - 2
        elif printed == 324:
            begin = unique_line(lines, "An Auxiliary Result")
            top = lines[begin][1] - 2
        elif printed == 330:
            end = unique_line(lines, "trary to our assumptions")
            bottom = lines[end][2] + 2
        elif printed == 340:
            begin = unique_line(lines, "Schmidt,")
            end = unique_line(lines, "1467")
            top = lines[begin][1] - 2
            if not 0 <= lines[end][1] - lines[begin][1] < 35:
                raise RuntimeError("Unexpected Schmidt entry layout")
            bottom = max(lines[begin][2], lines[end][2]) + 2
        scale = 300 / 72
        y = max(0, math.floor(top * scale))
        h = math.ceil(bottom * scale) - y
        stem = out / f"printed_{printed}"
        subprocess.run(
            ["pdftoppm", "-f", str(page_number), "-l", str(page_number),
             "-r", "300", "-x", "0", "-y", str(y),
             "-W", str(math.ceil(width * scale)), "-H", str(h),
             "-singlefile", "-png", str(pdf), str(stem)],
            check=True,
        )
        records.append({"printed_page": printed, "pdf_page": page_number,
                        "y_start": y, "height": h,
                        "image": stem.name + ".png"})
    print(json.dumps(records, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
