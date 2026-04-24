# Orienteering XML → JSON Converter

This tool converts orienteering course files exported from OOMAP XML format into JSON format compatible with Orienteer.

## Workflow

### 1. Create your course

Go to:

https://oomap.dna-software.co.uk/

Then:

1. Select your map.
2. Add your orienteering points: Start, Controls, Finish.
3. Export / download the course as an XML file.

Example output file:

```text
oom_new.xml
```

---

### 2. Convert XML to JSON

Run the converter script from the terminal:

```bash
python xml_to_json.py input.xml output.json
```

Example:

```bash
python xml_to_json.py oom_new.xml course.json
```

This reads:

```text
oom_new.xml
```

and creates:

```text
course.json
```

---

### 3. Load the JSON into Orienteer

Go to:

https://orienteer.co/

Then upload the generated JSON file in section Checkpoints. You can access this section after you selected a new course or edit existing one.

You can then use the mobile application to navigate to the generated points.

---

## Optional: skip START and FINISH

By default, the script includes:

- START
- all control points
- FINISH

If you want to export only control points, run:

```bash
python xml_to_json.py oom_new.xml course.json --skip-start-finish
```

---

## Files

- `xml_to_json.py` — converter script

---

## Example

Create xml at https://oomap.dna-software.co.uk/

Next convert by
```bash
python xml_to_json.py my_course.xml my_course.json
```

Then upload:
```text
my_course.json
```
to: https://orienteer.co/

---

## Notes

- XML is treated as the source of truth.
- Coordinates are copied from XML into JSON.
- Output uses a GeoJSON-like structure expected by Orienteer.
- Coordinates are written as `[longitude, latitude, 0, 0]`.
- Control points are named automatically as `CP01`, `CP02`, `CP03`, etc.

---

## Suggested `.gitignore`

It is usually better not to commit generated or personal course files:

```gitignore
*.xml
*.json
__pycache__/
```

Keep the converter script and README in GitHub, but generate course JSON files locally when needed.

## Author 

Mostly ChatGPT, just an idea from Lucjan Janowski.