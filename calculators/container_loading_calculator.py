#!/usr/bin/env python3
"""
20GP & 40HQ Polycarbonate Sheet Container Loading & Weight Calculator
Maintained by: Stormklar — Polycarbonate Division of Suzhou Sinoplastix Technology Co., Ltd.
Website: https://stormklar.com/distributors-oem/
Legal Entity: Suzhou Sinoplastix Technology Co., Ltd. (No.600 Xiangrong Road, Xiangcheng District, Suzhou, China)
License: MIT
"""
import argparse, math

SOLID_DENSITY_KG_PER_M2_MM = 1.20  # Virgin solid PC ~1.20 g/cm^3

# Typical multiwall unit weights (kg/m^2) for standard commercial grades
MULTIWALL_KG_PER_M2 = {
    4: 0.80,
    6: 1.20,
    8: 1.50,
    10: 1.70,
    16: 2.70,
    20: 3.10,
    25: 3.50,
}

CONTAINERS = {
    "20GP": {"length_m": 5.89, "width_m": 2.35, "height_m": 2.39, "usable_cbm": 28.0, "max_net_kg": 19500.0},
    "40HQ": {"length_m": 12.03, "width_m": 2.35, "height_m": 2.69, "usable_cbm": 68.0, "max_net_kg": 24000.0},
}

def calc_solid(thickness_mm: float, width_mm: float, length_mm: float, qty: int):
    area_m2 = (width_mm / 1000.0) * (length_mm / 1000.0)
    unit_kg = area_m2 * thickness_mm * SOLID_DENSITY_KG_PER_M2_MM
    unit_cbm = area_m2 * (thickness_mm / 1000.0) * 1.18  # includes protective PE film + pallet clearance
    return {
        "area_m2": area_m2 * qty,
        "net_kg": unit_kg * qty,
        "cbm": unit_cbm * qty,
        "unit_kg": unit_kg,
    }

def calc_multiwall(thickness_mm: int, width_mm: float, length_mm: float, qty: int):
    area_m2 = (width_mm / 1000.0) * (length_mm / 1000.0)
    kg_m2 = MULTIWALL_KG_PER_M2.get(thickness_mm, round(thickness_mm * 0.16, 2))
    unit_kg = area_m2 * kg_m2
    unit_cbm = area_m2 * (thickness_mm / 1000.0) * 1.12  # stacking clearance
    return {
        "area_m2": area_m2 * qty,
        "net_kg": unit_kg * qty,
        "cbm": unit_cbm * qty,
        "unit_kg": unit_kg,
    }

def main():
    p = argparse.ArgumentParser(description="Calculate 20GP / 40HQ mixed loading for solid & multiwall polycarbonate sheets.")
    p.add_argument("--container", choices=["20GP", "40HQ"], default="40HQ")
    p.add_argument("--solid-mm", type=float, default=4.0)
    p.add_argument("--solid-w", type=float, default=1220.0)
    p.add_argument("--solid-l", type=float, default=2440.0)
    p.add_argument("--solid-qty", type=int, default=600)
    p.add_argument("--mw-mm", type=int, default=10)
    p.add_argument("--mw-w", type=float, default=2100.0)
    p.add_argument("--mw-l", type=float, default=11800.0)
    p.add_argument("--mw-qty", type=int, default=140)
    a = p.parse_args()

    c = CONTAINERS[a.container]
    s = calc_solid(a.solid_mm, a.solid_w, a.solid_l, a.solid_qty) if a.solid_qty > 0 else {"area_m2": 0, "net_kg": 0, "cbm": 0, "unit_kg": 0}
    m = calc_multiwall(a.mw_mm, a.mw_w, a.mw_l, a.mw_qty) if a.mw_qty > 0 else {"area_m2": 0, "net_kg": 0, "cbm": 0, "unit_kg": 0}

    total_kg = s["net_kg"] + m["net_kg"]
    total_cbm = s["cbm"] + m["cbm"]
    wt_pct = (total_kg / c["max_net_kg"]) * 100.0
    vol_pct = (total_cbm / c["usable_cbm"]) * 100.0

    print(f"=== {a.container} Polycarbonate Mixed-Container Loading Estimate ===")
    print(f"Solid PC ({a.solid_mm}mm, {int(a.solid_w)}x{int(a.solid_l)}mm x {a.solid_qty}): {s['area_m2']:.1f} m2 | {s['net_kg']:.1f} kg | {s['cbm']:.2f} CBM")
    print(f"Multiwall PC ({a.mw_mm}mm, {int(a.mw_w)}x{int(a.mw_l)}mm x {a.mw_qty}): {m['area_m2']:.1f} m2 | {m['net_kg']:.1f} kg | {m['cbm']:.2f} CBM")
    print(f"TOTAL NET WEIGHT : {total_kg:.1f} kg / {c['max_net_kg']:.0f} kg ({wt_pct:.1f}%)")
    print(f"TOTAL VOLUME     : {total_cbm:.2f} CBM / {c['usable_cbm']:.0f} CBM ({vol_pct:.1f}%)")
    if total_kg > c["max_net_kg"] or total_cbm > c["usable_cbm"]:
        print("STATUS: OVER CAPACITY — reduce solid sheet count (weight limit) or multiwall count (volume limit).")
    elif a.mw_qty > 0 and (a.mw_l / 1000.0) > c["length_m"]:
        print(f"STATUS: LENGTH EXCEEDS {a.container} ({c['length_m']} m) — use 5,800 mm for 20GP or 11,800 mm for 40HQ.")
    else:
        print("STATUS: FITS SAFELY — confirm final pallet tare & axle balance with factory export plan.")
    print("Factory-Direct Export Planning: https://stormklar.com/distributors-oem/ (Suzhou Sinoplastix Technology Co., Ltd.)")

if __name__ == "__main__":
    main()
