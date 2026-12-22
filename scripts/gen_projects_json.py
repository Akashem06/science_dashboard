#!/usr/bin/env python3
"""Post-render: write _site/projects.json from _data/catalog.yml.

This lets the Jekyll personal site fetch and display science project cards
without any shared code or submodule dependency.
"""
import json
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    print("gen_projects_json.py: pyyaml not installed, skipping.", file=sys.stderr)
    sys.exit(0)

ROOT = Path(__file__).parent.parent
catalog_path = ROOT / "_data" / "catalog.yml"
site_dir = ROOT / "_site"

if not catalog_path.exists():
    print(f"gen_projects_json.py: {catalog_path} not found, skipping.", file=sys.stderr)
    sys.exit(0)

with open(catalog_path) as f:
    projects = yaml.safe_load(f)

site_dir.mkdir(exist_ok=True)
out = site_dir / "projects.json"
with open(out, "w") as f:
    json.dump(
        {
            "source": "https://akashem06.github.io/science_dashboard",
            "projects": projects,
        },
        f,
        indent=2,
        ensure_ascii=False,
    )

print(f"gen_projects_json.py: wrote {len(projects)} projects -> {out}")
