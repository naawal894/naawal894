<img alt="Nawal Fateh — BSCS, Air University, Islamabad" src="./assets/masthead.svg" width="100%">

<p align="left">
  <a href="https://nawalsportfolio.vercel.app/"><img src="./assets/link-portfolio.svg" alt="Portfolio" height="36"></a>&nbsp;&nbsp;<a href="https://www.linkedin.com/in/nawal-fateh-4b0a493ba/"><img src="./assets/link-linkedin.svg" alt="LinkedIn" height="36"></a>&nbsp;&nbsp;<a href="https://github.com/naawal894?tab=repositories"><img src="./assets/link-repos.svg" alt="All Repositories" height="36"></a>
</p>

### About

- **Research:** AI Research Assistant at Air University, Islamabad, working under PhD mentorship on machine learning and predictive algorithms.
- **Engineering:** Building EUMETSAT `Meteosat-9/12` and `WRF` satellite weather pipelines, full-stack platforms (`FastAPI`, `NestJS`, `React`, `PostgreSQL`), and `xv6-riscv` kernel extensions in C.
- **Campus:** Joint Secretary & Director of Student Societies at Air University.

<img alt="Three engineering layers: Low-Level and Kernel, Full-Stack Platforms, and Satellite and Vision." src="./assets/about.svg" width="100%">

### Technical Stack

<img alt="Technical stack grouped into six readable rows with icons." src="./assets/tech-stack.svg" width="100%">

### Selected Work

| No. | Repository | Stack | Implementation |
| :--- | :--- | :--- | :--- |
| `01` | **[msg-wrf-ir-forecast](https://github.com/naawal894/msg-wrf-ir-forecast)** | Python, WRF NetCDF, TypeScript | Connects Meteosat-9 IODC `IR10.8` brightness-temperature scans (`.nat`) to synthetic Kelvin forecast frames generated from `wrfout_d01` model output on a shared regional grid. |
| `02` | **[AQMS-FSWD](https://github.com/naawal894/AQMS-FSWD)** | FastAPI, React, PostgreSQL, Redis, Docker | Air quality and smog platform covering 102 Pakistani cities across a 15-table PostgreSQL schema (12 Alembic migrations), four role-scoped portals, and WAQI/Hawanama/CAMS ingestion workers. |
| `03` | **[aurora-7](https://github.com/naawal894/aurora-7)** | C, RISC-V, xv6 Kernel, QEMU | Extends MIT `xv6-riscv` with priority-aging scheduling, custom process control syscalls (`freeze`, `thaw`, `ship_snapshot`, `fb_present`), `virtio` mouse/keyboard input, and an in-kernel `ramfb` graphical process monitor. |
| `04` | **[msg-seviri-hrit-viewer](https://github.com/naawal894/msg-seviri-hrit-viewer)** / **[mtg-fci-hrfi-viewer](https://github.com/naawal894/mtg-fci-hrfi-viewer)** | Python, Satpy, Pyresample, Leaflet | Decodes 12-band Meteosat-9 Native L1.5 scans (156 products/scan) and memory-bounded `11136x11136` Meteosat-12 FCI NetCDF4 chunks (119 products/scan) into interactive regional map viewers. |
| `05` | **[nowcast_application](https://github.com/naawal894/nowcast_application)** | Next.js 14, TypeScript, React-Leaflet, Python | Agricultural weather nowcasting interface combining GFS `grib2json` tiling, HRIT cloud overlays, wind vectors, GeoJSON farm boundaries, and a time scrubber. |
| `06` | **[AirSpell](https://github.com/naawal894/AirSpell)** / **[mind-mate-ai](https://github.com/naawal894/mind-mate-ai)** | OpenCV, MediaPipe, Flutter, Dart | Real-time webcam fingertip stroke-to-text tracking in Python, paired with a cross-platform Flutter and Firebase mental health assistant. |

<sub>Additional repositories: FixFlow campus maintenance API and client in NestJS, TypeORM, and React ([`Full-Stack-Web-Dev`](https://github.com/naawal894/Full-Stack-Web-Dev)), engine-free 2D platformer physics in C++ ([`Cpp-Mario-Core`](https://github.com/naawal894/Cpp-Mario-Core)), DSA record indexing ([`police-mgmt-dsa`](https://github.com/naawal894/police-mgmt-dsa)), C#/SQL hospital management ([`hospital-management-db`](https://github.com/naawal894/hospital-management-db)), and a multi-city OSPF/VLAN Packet Tracer network ([`InterCityTechOrganizationalNetwork`](https://github.com/naawal894/InterCityTechOrganizationalNetwork)).</sub>

### Contributions & Telemetry

<img alt="GitHub contribution activity, weekly commit trend, and top languages for naawal894." src="./assets/contributions.svg" width="100%">

<sub>Generated from GitHub's GraphQL API via [`scripts/generate_stats.py`](./scripts/generate_stats.py) and refreshed every six hours by GitHub Actions.</sub>
