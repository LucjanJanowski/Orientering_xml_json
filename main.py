import json
import uuid
import xml.etree.ElementTree as ET

INPUT_XML = "testing.xml"
OUTPUT_JSON = "test.json"

INCLUDE_START_FINISH = True


def detect_namespace(root):
    if root.tag.startswith("{"):
        return root.tag.split("}")[0][1:]
    return ""


def q(ns, tag):
    return f"{{{ns}}}{tag}" if ns else tag


def main():
    tree = ET.parse(INPUT_XML)
    root = tree.getroot()
    ns = detect_namespace(root)

    features = []
    cp_counter = 1

    for control in root.findall(f".//{q(ns, 'Control')}"):
        control_type = control.attrib.get("type", "Control").lower()

        id_el = control.find(q(ns, "Id"))
        pos_el = control.find(q(ns, "Position"))

        if id_el is None or pos_el is None:
            continue

        lat = pos_el.attrib.get("lat")
        lon = pos_el.attrib.get("lng")

        if not lat or not lon:
            continue

        # naming
        if control_type == "control":
            title = f"CP{cp_counter:02d}"
            cp_counter += 1
        elif control_type == "start" and INCLUDE_START_FINISH:
            title = "START"
        elif control_type == "finish" and INCLUDE_START_FINISH:
            title = "FINISH"
        else:
            continue

        feature = {
            "type": "Feature",
            "id": str(uuid.uuid4()),
            "properties": {
                "marker-symbol": "c:ring",
                "marker-color": "FF0000",
                "description": None,
                "title": title,
                "class": "Marker",
                "folderId": None,
                "marker-rotation": None
            },
            "geometry": {
                "type": "Point",
                "coordinates": [
                    f"{float(lon):.8f}",
                    f"{float(lat):.8f}",
                    0,
                    0
                ]
            }
        }

        features.append(feature)

    output = {
        "type": "FeatureCollection",
        "properties": {
            "id": str(uuid.uuid4())
        },
        "features": features
    }

    with open(OUTPUT_JSON, "w") as f:
        json.dump(output, f, indent=2)

    print(f"Saved {len(features)} points to {OUTPUT_JSON}")


if __name__ == "__main__":
    main()