#!/usr/bin/env python3
"""Generate the browser-safe CPQ catalog-evidence module from the sourced catalog."""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "data" / "materials" / "sinoplastix-product-catalog.json"
OUTPUT = ROOT / "tools" / "cpq-prototype" / "cpq_catalog_evidence.js"


def source_url(entry, key=None):
    key = key or entry.get("default_source_key")
    return entry.get("sources", {}).get(key)


def mm_range(value):
    if not value:
        return None
    return {"minMm": value.get("min"), "maxMm": value.get("max"), "qualifier": value.get("qualifier")}


def build_evidence(catalog):
    entries = {entry["id"]: entry for entry in catalog["entries"]}
    pc_solid = entries["pc-solid"]
    pc_multiwall = entries["pc-multiwall"]
    pmma = entries["pmma-sheet"]
    petg = entries["petg-sheet"]

    materials = {
        "pc-solid": {
            "catalogEntryId": "pc-solid",
            "evidenceLevel": pc_solid["evidence_level"],
            "verificationStatus": catalog["verification_status"],
            "sourceUrl": source_url(pc_solid),
            "thicknessRange": mm_range(pc_solid["dimensions"]["thickness_mm"]),
            "summary": "Public solid-PC catalog evidence: typical 0.8–20 mm quote range; representative properties only, not grade-specific production approval.",
            "missingEvidence": ["grade-specific datasheet", "stock confirmation", "commercial price", "project compliance evidence"],
        },
        "pc-multiwall": {
            "catalogEntryId": "pc-multiwall",
            "evidenceLevel": pc_multiwall["evidence_level"],
            "verificationStatus": catalog["verification_status"],
            "sourceUrl": source_url(pc_multiwall),
            "summary": "Public multiwall PC evidence covers wall-structure starting ranges only; section geometry, weight, U-value and load tables remain manufacturer-specific.",
            "structureRanges": [
                {
                    "id": structure["id"],
                    "wallStructure": structure["wall_structure"],
                    "thicknessRange": mm_range(structure["thickness_mm"]),
                }
                for structure in pc_multiwall["structures"]
            ],
            "missingEvidence": ["section geometry", "weight", "U-value", "load table", "stock confirmation", "commercial price"],
        },
        "pmma-cast": {
            "catalogEntryId": "pmma-sheet",
            "evidenceLevel": pmma["evidence_level"],
            "verificationStatus": catalog["verification_status"],
            "sourceUrl": source_url(pmma),
            "summary": "Public acrylic evidence distinguishes cast and extruded routes; exact dimensions depend on the selected variant and offered grade.",
            "missingEvidence": ["grade-specific datasheet", "variant confirmation", "stock confirmation", "commercial price"],
        },
        "pmma-extruded": {
            "catalogEntryId": "pmma-sheet",
            "evidenceLevel": pmma["evidence_level"],
            "verificationStatus": catalog["verification_status"],
            "sourceUrl": source_url(pmma),
            "summary": "Public acrylic evidence distinguishes cast and extruded routes; exact dimensions depend on the selected variant and offered grade.",
            "missingEvidence": ["grade-specific datasheet", "variant confirmation", "stock confirmation", "commercial price"],
        },
        "petg": {
            "catalogEntryId": "petg-sheet",
            "evidenceLevel": petg["evidence_level"],
            "verificationStatus": "pending-internal-datasheet",
            "sourceUrl": None,
            "requiresManualReview": True,
            "summary": "PETG is in the Phase 1 scope but has no public Sinoplastix specification; no numeric properties are asserted.",
            "missingEvidence": petg["required_internal_evidence"],
        },
    }

    pmma_routes = {}
    for route in pmma["routes"]:
        material_id = route["cpq_material_id"]
        pmma_routes[material_id] = {
            "routeId": route["id"],
            "sourceUrl": source_url(pmma, route.get("source_key")),
            "machining": route["machining"],
            "laserCuttingEdge": route["laser_cutting_edge"],
            "thermoforming": route["thermoforming"],
            "thicknessTolerance": {
                "value": route["thickness_tolerance"]["value"],
                "unit": route["thickness_tolerance"]["unit"],
                "qualifier": route["thickness_tolerance"]["qualifier"],
            },
            "preferredWhen": route["preferred_when"],
        }

    return {
        "generatedFrom": "data/materials/sinoplastix-product-catalog.json",
        "catalogAccessedAt": catalog["accessed_at"],
        "verificationStatus": catalog["verification_status"],
        "materials": materials,
        "pmmaRoutes": pmma_routes,
    }


def main():
    catalog = json.loads(INPUT.read_text())
    evidence = build_evidence(catalog)
    payload = json.dumps(evidence, ensure_ascii=False, indent=2)
    OUTPUT.write_text(
        "// Generated by tools/generate_cpq_catalog_evidence.py; do not edit manually.\n"
        "(function (root) {\n"
        f"  const evidence = {payload};\n"
        "  if (typeof module !== \"undefined\" && module.exports) module.exports = evidence;\n"
        "  root.CpqCatalogEvidence = evidence;\n"
        "})(typeof self !== \"undefined\" ? self : globalThis);\n"
    )
    print(f"Generated {OUTPUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
