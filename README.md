# Polycarbonate Engineering Guide

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Made for Engineers](https://img.shields.io/badge/Made%20for-Engineers-blue.svg)]()

A comprehensive technical resource for engineers, architects, and contractors working with polycarbonate sheets in construction, agriculture, and industrial applications.

## 📚 Repository Structure

```
polycarbonate-engineering-guide/
├── docs/                          # Technical documentation
│   ├── specifications/             # Material specs & standards
│   ├── installation/              # Installation guides
│   ├── applications/              # Use cases & case studies
│   └── calculators/               # Engineering calculation tools
├── tools/                         # Open-source utilities
├── case-studies/                  # Real-world project examples
└── resources/                     # Reference materials
```

## 🎯 Content Categories

### 1. Technical Specifications
- Mechanical properties (tensile strength, impact resistance)
- Optical properties (light transmission, UV resistance)
- Thermal properties (expansion coefficients, insulation values)
- Fire ratings and safety standards

### 2. Installation Guidelines
- Structural load calculations
- Thermal expansion considerations
- Sealing and waterproofing
- Framing system designs

### 3. Application Guides
- Greenhouse engineering
- Industrial roofing and cladding
- Architectural glazing
- Sound barrier installations

### 4. Engineering Tools
- Load calculators
- Thermal expansion calculators
- Cost estimation spreadsheets
- Structural design templates

## 📌 Featured Articles

1. [Top 10 Polycarbonate Sheet Manufacturers in the World — 2026 Ranking](docs/specifications/top-10-polycarbonate-manufacturers.html)
2. [Polycarbonate Greenhouse Engineering Guide: Thermal Efficiency and Material Selection](docs/applications/greenhouse-thermal-efficiency.html)
3. [Polycarbonate Sheet Selection Guide: Technical Specifications vs. Application Requirements](docs/specifications/selection-guide.html)
4. [Architectural Facade Polycarbonate Design Guide](docs/applications/architectural-facade-design.html)

## 🧭 Buyer Research Shortcuts

- [Compare global polycarbonate sheet manufacturers](docs/specifications/top-10-polycarbonate-manufacturers.html) by capacity, certifications, product range, and B2B procurement fit.
- [Review greenhouse thermal efficiency engineering](docs/applications/greenhouse-thermal-efficiency.html) for multiwall sheet selection, U-value planning, and cold-climate greenhouse design.
- [Check roofing structural guidance](docs/engineering/polycarbonate-roofing-structural-guide.html) before specifying panels for wind, snow, or daylighting projects.
- [Review CNC machining guidance](docs/fabrication/cnc-machining-guide.html) for fabricated polycarbonate guards, shields, and custom OEM parts.

## 🧱 Materials Data Platform

SinoPlastix is developing a software and structured-data layer for polymer sheet engineering. Current building blocks include the load-capacity calculator, an initial structured materials dataset, dataset validation tooling, a browser-based RFQ specification assistant, and a clickable B2B CPQ structure prototype covering scenario selection, parametric geometry, bounded real-DXF parsing, nesting, DFM checks, quotation breakdown and inquiry records.

- [Materials Data Platform Roadmap](docs/digital-platform/materials-data-platform-roadmap.md)
- [Polymer Application Engineering OS Strategy](docs/digital-platform/polymer-application-engineering-os-strategy.md)
- [Polymer Sheet Digital Business Platform Blueprint](docs/digital-platform/polymer-sheet-digital-business-platform-blueprint.md)
- [B2B CPQ MVP information architecture and PRD](docs/digital-platform/b2b-cpq-mvp/information-architecture-and-prd.md)
- [B2B CPQ rules, data and pricing design](docs/digital-platform/b2b-cpq-mvp/rules-data-and-pricing-design.md)
- [B2B CPQ clickable structure prototype](tools/cpq-prototype/index.html)
- [CPQ prototype documentation, validation and limitations](tools/cpq-prototype/README.md)
- [20GP & 40HQ Polycarbonate Container Loading Calculator](tools/container-loading-calculator/index.html) ([Python CLI](calculators/container_loading_calculator.py))
- [RFQ Specification Assistant](tools/rfq-specification-assistant/index.html)
- [RFQ assistant documentation and limitations](tools/rfq-specification-assistant/README.md)
- [Structured polycarbonate geometric dataset](data/materials/polycarbonate-sheets.json)
- [Geometric dataset validation utility](tools/validate_materials_data.py)
- [SinoPlastix public product-catalog reference data](data/materials/sinoplastix-product-catalog.json)
- [Product-catalog data model and integration boundary](docs/digital-platform/materials-data-platform/sinoplastix-catalog-data-model.md)
- [Product-catalog validation utility](tools/validate_sinoplastix_catalog.py)
- [Stormklar PDF Technical Datasheets & Specialty OEM Specifications Index (JSON)](data/materials/stormklar-tds-and-oem-specifications.json)

### 📄 Official PDF Technical Datasheets & Online Engineering Calculators (`stormklar.com`)

- **Interactive Calculators Hub** ([stormklar.com/tools/](https://stormklar.com/tools/)): Live 20GP/40HQ container payload calculator, PC vs. Cast Acrylic (PMMA) engineering selector, and cold-bend radius / safety window thickness estimator.
- **Official Vector PDF Technical Datasheets (`SK-TDS-01` – `SK-TDS-06`)**:
  - [`SK-TDS-01` Optical & UV Solid Polycarbonate (0.8–20 mm)](https://stormklar.com/datasheets/stormklar-solid-uv-polycarbonate-tds.pdf)
  - [`SK-TDS-02` Dual-Side Silicone Hard-Coated & Formable PC (1.5–19 mm)](https://stormklar.com/datasheets/stormklar-hard-coated-abrasion-resistant-pc-tds.pdf)
  - [`SK-TDS-03` Permanent ESD & Amber `<500 nm` Lithography Cleanroom PC](https://stormklar.com/datasheets/stormklar-permanent-esd-cleanroom-pc-tds.pdf)
  - [`SK-TDS-04` Halogen-Free UL 94 V-0 Dielectric PC (0.125–12 mm)](https://stormklar.com/datasheets/stormklar-ul94-v0-flame-retardant-bess-pc-tds.pdf)
  - [`SK-TDS-05` 5-Axis CNC, Annealing & Masked Vapor Polishing DFM Guide](https://stormklar.com/datasheets/stormklar-5axis-cnc-vapor-polishing-dfm-guide.pdf)
  - [`SK-TDS-06` 20GP & 40HQ Mixed Solid + 11.8 m Multiwall Container Loading Guide](https://stormklar.com/datasheets/stormklar-20gp-40hq-container-loading-spec.pdf)
- **Specialty OEM & Industrial Glazing References**:
  - [5-Axis CNC & Vapor-Polished Clear Polycarbonate Fluidic Manifolds](https://stormklar.com/applications/polycarbonate-fluidic-manifolds-oem/) | [Machined Sight Glasses & Flowmeter Bodies](https://stormklar.com/applications/industrial-polycarbonate-sight-glasses-flow-bodies/)
  - [ROV Optical Dome Ports & Subsea Polycarbonate Chambers](https://stormklar.com/applications/rov-optical-domes-subsea-polycarbonate-housings/) | [Marine Flybridge Windshields & Boat Hatches OEM](https://stormklar.com/applications/marine-boat-windshields-hatches-polycarbonate-oem/)
  - [Glovebox, RABS & Isolator Windows with CNC Glove Ports](https://stormklar.com/applications/glovebox-rabs-isolator-polycarbonate-windows/) | [Amber `<500 nm` UV-Blocking ESD Sheet](https://stormklar.com/polycarbonate-sheet/amber-uv-blocking-esd/) | [Bulk-Conductive & ESD Carrier Trays / PCB Test Fixtures](https://stormklar.com/applications/semiconductor-test-fixtures-esd-carrier-trays/)
  - [CNC Machine Tool Safety Windows (ISO 23125 / 16090-1)](https://stormklar.com/applications/cnc-machine-tool-safety-windows/) | [Welding Cell & Laser Filter Windows](https://stormklar.com/applications/laser-safety-welding-filter-polycarbonate-windows/) | [Formable Hard-Coated PC Sheet](https://stormklar.com/polycarbonate-sheet/formable-hard-coated/)
  - [IK10 EV Charger & Outdoor Kiosk Dead-Front Lenses](https://stormklar.com/applications/ev-charger-kiosk-ik10-polycarbonate-windows/) | [Forklift Overhead Guard Roof Panels](https://stormklar.com/applications/forklift-overhead-guard-polycarbonate-roof-glazing/) | [Retractable Pool Enclosure 40HQ Panels](https://stormklar.com/applications/retractable-pool-enclosure-polycarbonate-panels/)
- **DACH Deutschsprachige OEM-Spezifikationen** ([stormklar.com/de/](https://stormklar.com/de/)): [Werkzeugmaschinen-Sichtscheiben](https://stormklar.com/de/cnc-werkzeugmaschinen-sichtscheiben-polycarbonat/) | [ESD-Reinraum & Werkstückträger](https://stormklar.com/de/esd-polycarbonat-reinraum-halbleiter-schutzhauben/) | [5-Achs-Fluidik & Dampfpolieren](https://stormklar.com/de/polycarbonat-5-achs-cnc-dampfpolieren-fluidik/) | [UL 94 V-0 BESS & Stromschienen](https://stormklar.com/de/ul94-v0-polycarbonat-stromschienen-batteriespeicher-oem/) | [20GP/40HQ Platten-Großhandel](https://stormklar.com/de/polycarbonat-platten-grosshandel-container-import/)

The geometric dataset is a baseline for solid polycarbonate sheets. The separate SinoPlastix catalog dataset records only facts explicitly published on `sinoplastix.com`, with source provenance and unresolved data gaps. Values must be validated against manufacturer datasheets before production use.

## 🔗 Data-use note

Generic single-value comparisons of light transmission, U-value, impact strength or weight are not shown here because they depend on thickness, wall structure, specimen condition, grade and test method. Use the linked structured datasets and manufacturer-specific evidence instead of treating marketing-table values as engineering inputs.

## 📜 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🤝 Contributing

We welcome contributions from engineers and technical professionals. Please read [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

## 🏢 About SinoPlastix

This knowledge base is maintained by [SinoPlastix](https://sinoplastix.com), the brand of **Suzhou Sinoplastix Technology Co., Ltd.** (苏州赛达斯科技有限公司).

- **Unified Social Credit Code**: 91320507MAKQDLUW8R
- **Chinese legal name**: 苏州赛达斯科技有限公司
- **English legal name**: Suzhou Sinoplastix Technology Co., Ltd.
- **Registered address (Chinese)**: 江苏省苏州市相城区高铁新城相融路600号CCF大厦4层
- **Registered address (English)**: No.600 Xiangrong Road, High-Speed Rail New Town, Xiangcheng District, Suzhou
- **Customs registration code**: 3205968CQZ
- **Inspection and quarantine enterprise code**: 8320098184
- **Organization code**: MAKQDLUW8
- **Quality Management System**: ISO 9001
- **Email**: sales@sinoplastix.com
- **Parent Group Website**: [SinoPlastix (sinoplastix.com)](https://sinoplastix.com)
- **Dedicated Polycarbonate (PC) Division**: [Stormklar (stormklar.com)](https://stormklar.com) — 7 imported co-extrusion lines (~20,000 t/yr), 22+ CNC machining centers, 3D thermoforming; [Hard-Coated PC](https://stormklar.com/polycarbonate-sheet/hard-coated/) | [Off-Highway Cab Glazing OEM](https://stormklar.com/applications/agricultural-construction-cab-glazing-oem/) | [Cleanroom ESD Enclosures](https://stormklar.com/applications/cleanroom-semiconductor-esd-glazing/) | [BESS UL 94 V-0 Busbar Insulation](https://stormklar.com/applications/electrical-energy-storage/) | [20GP/40HQ Distributors & OEM Hub](https://stormklar.com/distributors-oem/)
- **Dedicated Cast Acrylic (PMMA) Division**: [AcrylicFabWorks (acrylicfabworks.com)](https://acrylicfabworks.com)

---

*Last updated: December 2026*

## 🌐 Architectural Frameless Polycarbonate Domes (Domevora Division Datasets)

Open engineering datasets and structural comparisons for full-height thermoformed solid polycarbonate domes (`4–12` vertical arch slices + `1` monolithic crown locked between dual `6063` aluminium rings, manufactured in Suzhou by **Suzhou Sinoplastix Technology Co., Ltd.**):

- **Technical Whitepaper:** [Full-Arch Thermoformed Shells vs 100+ Tile Honeycomb Domes (Wind & Driving-Rain Mechanics)](docs/applications/domevora-polycarbonate-dome-wind-rain-engineering.md)
- **CSV Datasets:** [`domevora_11_models_bom_specs.csv`](data/applications/domevora_11_models_bom_specs.csv) · [`domevora_full_arch_vs_honeycomb_wind_rain_matrix.csv`](data/applications/domevora_full_arch_vs_honeycomb_wind_rain_matrix.csv) · [`domevora_winter_heat_loss_sizing.csv`](data/applications/domevora_winter_heat_loss_sizing.csv)
- **Live Engineering References:** [Domevora 11-Model Catalogue](https://domevora.com/domes/) · [Wind & Rain vs Honeycomb Domes](https://domevora.com/polycarbonate-dome-wind-rain-resistance/) · [Specs & Export Crating](https://domevora.com/polycarbonate-dome-specifications-packing-guide/) · [Winter Heater kW/BTU Sizer](https://domevora.com/winter-dome-heating/) · [Wholesale & OEM Supply](https://domevora.com/wholesale-polycarbonate-domes/)
- **Interactive Calculators & Sizing Datasets:** [5 Live Dome Engineering Calculators (2D SVG Floorplan, 20GP/40HQ Container Sizer, kW Heater, Platform Readiness & ROI)](docs/applications/domevora-interactive-engineering-calculators.md) · [`domevora_furniture_hot_tub_clearance_matrix.csv`](data/applications/domevora_furniture_hot_tub_clearance_matrix.csv) · [`domevora_platform_footprint_container_loading.csv`](data/applications/domevora_platform_footprint_container_loading.csv)
