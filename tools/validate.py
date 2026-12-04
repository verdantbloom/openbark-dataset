"""Validate OpenBark clip sidecars: python validate.py <dir>"""
import json, sys, pathlib
from jsonschema import Draft202012Validator

schema = json.loads((pathlib.Path(__file__).parent.parent / "schema/clip.schema.json").read_text())
v = Draft202012Validator(schema)
bad = 0
files = sorted(pathlib.Path(sys.argv[1]).glob("*.json"))
for p in files:
    errs = list(v.iter_errors(json.loads(p.read_text())))
    for e in errs:
        print(f"{p.name}: {e.message}")
    bad += bool(errs)
print(f"{len(files) - bad}/{len(files)} valid")
sys.exit(1 if bad else 0)
