python
import json
import sys

REQUIRED_FIELDS = ["sku", "title", "category", "price", "seo_description"]

def validate_items(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        items = json.load(f)

    errors = []
    for idx, item in enumerate(items):
        for field in REQUIRED_FIELDS:
            if field not in item or not item[field]:
                errors.append(f"Item {idx}: missing required field '{field}'")

    if errors:
        print("Validation failed:")
        for err in errors:
            print(f" - {err}")
        sys.exit(1)
    print(f"Success: {len(items)} product entries validated.")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python validate_catalog.py <catalog.json>")
        sys.exit(1)
    validate_items(sys.argv[1])
