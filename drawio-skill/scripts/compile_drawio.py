#!/usr/bin/env python3
"""
compile_drawio.py — Compiler & strict validator for the digital-ic-drawio skill (v2.7).

1. Expands `style="LIB:<symbol_name>"` (and optional extra style k=v pairs after `;`)
   into the exact custom IEEE/DFT SVG `shape=image;...;image=data:image/svg+xml;base64,...;`
   defined in `references/symbol_manifest.json`.
2. STRICTLY FORBIDS Draw.io built-in electrical/digital/flowchart shapes.
3. STRICTLY LOCKS every custom library symbol to its 1:1 native `w x h` dimensions
   (preventing AI from enlarging gates and making strokes thick/ugly), and adds
   `resizable=0;` unless `--allow-scale` is explicitly passed.
4. Validates XML structure, unique IDs, valid edge source/target IDs, and positive sizes.

Usage:
  python3 scripts/compile_drawio.py input.drawio output.drawio
  python3 scripts/compile_drawio.py --check diagram.drawio
  python3 scripts/compile_drawio.py --list
  python3 scripts/compile_drawio.py --style and4
"""
import argparse
import json
import os
import re
import sys
import xml.etree.ElementTree as ET

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
MANIFEST_PATH = os.path.normpath(os.path.join(SCRIPT_DIR, "..", "references", "symbol_manifest.json"))

FORBIDDEN_PATTERNS = [
    "mxgraph.electrical.",
    "mxgraph.digital.",
    "mxgraph.flowchart.",
]


def load_manifest():
    with open(MANIFEST_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def cmd_list(manifest):
    print(f"Digital IC & DFT Custom Library v{manifest['version']} ({manifest['count']} symbols, pin_stub={manifest.get('pin_stub_px', 20)}px)\n")
    cur_cat = None
    for name, meta in manifest["symbols"].items():
        if meta["category"] != cur_cat:
            cur_cat = meta["category"]
            print(f"\n[{cur_cat}]")
        pins_str = ", ".join(f"{k}=({v[0]},{v[1]})" for k, v in meta["pins"].items())
        print(f"  {name:<14} {meta['w']}x{meta['h']:<4}  {meta['title']:<24}  pins: {pins_str}")


def compile_and_validate(in_path, out_path, check_only=False, allow_scale=False):
    manifest = load_manifest()
    symbols = manifest["symbols"]
    # Reverse lookup by base64 image URI for --check size validation
    uri_to_meta = {}
    for meta in symbols.values():
        m_uri = re.search(r"image=(data:image/svg\+xml,[^;]+)", meta["style"])
        if m_uri:
            uri_to_meta[m_uri.group(1)] = meta

    raw_text = open(in_path, "r", encoding="utf-8").read()
    if "<!--" in raw_text:
        raise ValueError("Forbidden XML comment (`<!-- ... -->`) found. Remove all XML comments.")

    tree = ET.parse(in_path)
    root = tree.getroot()

    seen_ids = set()
    vertex_ids = set()
    edges = []
    expanded_count = 0
    autofixed_sizes = 0

    for cell in root.iter("mxCell"):
        cid = cell.attrib.get("id")
        if cid is None:
            raise ValueError("Found <mxCell> without an `id` attribute.")
        if cid in seen_ids:
            raise ValueError(f"Duplicate mxCell id: {cid}")
        seen_ids.add(cid)

        is_v = cell.attrib.get("vertex") == "1"
        is_e = cell.attrib.get("edge") == "1"
        if is_v and is_e:
            raise ValueError(f"Cell {cid} has both vertex='1' and edge='1'.")
        if is_v:
            vertex_ids.add(cid)
        if is_e:
            edges.append(cell)

        style = cell.attrib.get("style", "")
        for pat in FORBIDDEN_PATTERNS:
            if pat in style:
                raise ValueError(
                    f"FORBIDDEN built-in Draw.io shape `{pat}` used in cell `{cid}`! "
                    f"You MUST use `LIB:<symbol_name>` from our custom library instead."
                )

        geom = cell.find("mxGeometry")
        m = re.match(r"^LIB:([a-zA-Z0-9_]+)(?:;(.*))?$", style.strip())
        if m:
            sym_name = m.group(1)
            extra = (m.group(2) or "").strip()
            if sym_name not in symbols:
                raise ValueError(
                    f"Unknown custom library symbol `LIB:{sym_name}` in cell `{cid}`. "
                    f"Run `--list` to see all {len(symbols)} valid symbols."
                )
            meta = symbols[sym_name]
            lock_attr = "" if allow_scale else "resizable=0;"
            new_style = meta["style"] + lock_attr + (extra if extra else "")
            cell.attrib["style"] = new_style
            if geom is not None:
                cur_w = float(geom.attrib["width"]) if "width" in geom.attrib else None
                cur_h = float(geom.attrib["height"]) if "height" in geom.attrib else None
                if not allow_scale and (cur_w != meta["w"] or cur_h != meta["h"]):
                    if cur_w is not None or cur_h is not None:
                        print(
                            f"[AUTO-FIX] Cell `{cid}` ({sym_name}): locked size "
                            f"{cur_w}x{cur_h} -> native 1:1 {meta['w']}x{meta['h']} (prevents thick distorted strokes)"
                        )
                        autofixed_sizes += 1
                    geom.attrib["width"] = str(meta["w"])
                    geom.attrib["height"] = str(meta["h"])
                else:
                    if "width" not in geom.attrib:
                        geom.attrib["width"] = str(meta["w"])
                    if "height" not in geom.attrib:
                        geom.attrib["height"] = str(meta["h"])
            expanded_count += 1
        elif check_only and not allow_scale and geom is not None:
            # Verify already-compiled custom library symbols are still 1:1 native size
            m_uri = re.search(r"image=(data:image/svg\+xml,[^;]+)", style)
            if m_uri and m_uri.group(1) in uri_to_meta:
                meta = uri_to_meta[m_uri.group(1)]
                cur_w = float(geom.attrib.get("width", 0))
                cur_h = float(geom.attrib.get("height", 0))
                if cur_w != meta["w"] or cur_h != meta["h"]:
                    raise ValueError(
                        f"Cell `{cid}` ({meta['name']}) was scaled to {cur_w}x{cur_h} instead of "
                        f"native 1:1 {meta['w']}x{meta['h']}! Do NOT enlarge/shrink gates (causes thick/ugly strokes)."
                    )

        if geom is not None:
            for dim in ("width", "height"):
                if dim in geom.attrib and float(geom.attrib[dim]) < 0:
                    raise ValueError(f"Cell `{cid}` has negative {dim}={geom.attrib[dim]}.")

    for e in edges:
        cid = e.attrib["id"]
        for ref_attr in ("source", "target"):
            ref = e.attrib.get(ref_attr)
            if ref and ref not in vertex_ids:
                raise ValueError(f"Edge `{cid}` references unknown {ref_attr}='{ref}'.")

    if not check_only:
        tree.write(out_path, encoding="utf-8", xml_declaration=False)
        print(
            f"OK: Compiled {in_path} -> {out_path} "
            f"({expanded_count} custom symbols embedded, {autofixed_sizes} oversized auto-locked to 1:1, 0 built-in shapes)."
        )
    else:
        print(f"OK: Validated {in_path} ({len(vertex_ids)} vertices, {len(edges)} edges, 1:1 native sizes, 0 built-in shapes).")


def main():
    ap = argparse.ArgumentParser(description="Compile & validate Draw.io diagrams using the custom IEEE/DFT SVG library.")
    ap.add_argument("input", nargs="?", help="Input .drawio file")
    ap.add_argument("output", nargs="?", help="Output .drawio file (defaults to overwriting input)")
    ap.add_argument("--list", action="store_true", help="List all 75 custom library symbols and pin coordinates")
    ap.add_argument("--style", metavar="NAME", help="Print the full Draw.io style string for a symbol")
    ap.add_argument("--check", action="store_true", help="Validate only without writing output")
    ap.add_argument("--allow-scale", action="store_true", help="Allow non-1:1 scaling of library symbols (NOT recommended)")
    args = ap.parse_args()

    manifest = load_manifest()
    if args.list:
        cmd_list(manifest)
        return
    if args.style:
        sym = manifest["symbols"].get(args.style)
        if not sym:
            sys.exit(f"Unknown symbol: {args.style}")
        print(sym["style"] + "resizable=0;")
        return
    if not args.input:
        ap.print_help()
        sys.exit(1)

    out_path = args.output or args.input
    try:
        compile_and_validate(args.input, out_path, check_only=args.check, allow_scale=args.allow_scale)
    except Exception as exc:
        sys.exit(f"ERROR: {exc}")


if __name__ == "__main__":
    main()
