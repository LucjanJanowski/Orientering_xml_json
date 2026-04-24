#!/usr/bin/env python3
"""
Convert OOMAP / IOF XML control points into JSON / GeoJSON-like format
compatible with orienteer.co.

Usage:
    python xml_to_json.py input.xml output.json

Example:
    python xml_to_json.py oom_new.xml course.json
"""

import argparse
import json
import uuid
import xml.etree.ElementTree as ET


def detect_namespace(root):
    """Return XML namespace if present, otherwise empty string."""
    if root.tag.startswith("{"):
        return root.tag.split("}")[0][1:]
    return ""


def qname(namespace, tag):
    """Build namespaced XML tag name."""
    return f"{{{namespace}}}{tag}" if namespace else tag


def extract_controls(xml_path, include_start_finish=True):
    """Extract controls from XML file."""
    tree = ET.parse(xml_path)
    root = tree.getroot()
    namespace = detect_namespace(root)

    controls = []
    cp_counter = 1

    for control in root.findall(f".//{qname(namespace, 'Control')}"):
        control_type = control.attrib.get("type", "Control").lower()

        id_el = control.find(qname(namespace, "Id"))
        pos_el = control.find(qname(namespace, "Position"))

        if id_el is None or pos_el is None:
            continue

        lat = pos_el.attrib.get("lat")
        lon = pos_el.attrib.get("lng")

        if not lat or not lon:
            continue

        if control_type == "control":
            title = f"CP{cp_counter:02d}"
            cp_counter += 1
        elif control_type == "start" and include_start_finish:
            title = "START"
        elif control_type == "finish" and include_start_finish:
            title = "FINISH"
        else:
            continue

        controls.append({
            "title": title,
            "xml_id": (id_el.text or "").strip(),
            "type": control_type,
            "lat": float(lat),
            "lon": float(lon),
        })

    return controls


def make_feature(control):
    """Create one JSON feature from one XML control."""
    return {
        "type": "Feature",
        "id": str(uuid.uuid4()),
        "properties": {
            "marker-symbol": "c:ring",
            "marker-color": "FF0000",
            "description": None,
            "title": control["title"],
            "class": "Marker",
            "folderId": None,
            "marker-rotation": None,
        },
        "geometry": {
            "type": "Point",
            "coordinates": [
                f"{control['lon']:.8f}",
                f"{control['lat']:.8f}",
                0,
                0,
            ],
        },
    }


def convert_xml_to_json(xml_path, json_path, include_start_finish=True):
    controls = extract_controls(xml_path, include_start_finish=include_start_finish)

    output = {
        "type": "FeatureCollection",
        "properties": {
            "id": str(uuid.uuid4())
        },
        "features": [make_feature(control) for control in controls],
    }

    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(output, f, indent=2, ensure_ascii=False)

    return len(controls)


def main():
    parser = argparse.ArgumentParser(
        description="Convert OOMAP / IOF XML control points to Orienteer-compatible JSON."
    )

    parser.add_argument(
        "input_xml",
        help="Input XML file exported from https://oomap.dna-software.co.uk/",
    )

    parser.add_argument(
        "output_json",
        help="Output JSON file to load at https://orienteer.co/",
    )

    parser.add_argument(
        "--skip-start-finish",
        action="store_true",
        help="Do not include START and FINISH points in the output JSON.",
    )

    args = parser.parse_args()

    count = convert_xml_to_json(
        xml_path=args.input_xml,
        json_path=args.output_json,
        include_start_finish=not args.skip_start_finish,
    )

    print(f"Saved {count} points to {args.output_json}")


if __name__ == "__main__":
    main()
