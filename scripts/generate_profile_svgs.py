"""Generates crisp, native 840px-wide (1:1 GitHub scale) profile SVGs:
  - assets/link-portfolio.svg
  - assets/link-linkedin.svg
  - assets/link-repos.svg
  - assets/masthead.svg      (840x304 — roaming 3-mood BitRobot + clean highlights)
  - assets/about.svg         (840x132 — animated 3-stage horizontal engineering flow)
  - assets/tech-stack.svg    (840x376 — high-legibility horizontal icon rows)
"""
import math
from pathlib import Path
from xml.sax.saxutils import escape

from matplotlib.font_manager import FontProperties
from matplotlib.path import Path as MplPath
from matplotlib.textpath import TextPath

OUT_DIR = Path(__file__).resolve().parent.parent / "assets"
FONT_CANDIDATES = [
    Path(r"C:\Windows\Fonts\segoeuib.ttf"),
    Path(r"C:\Windows\Fonts\arialbd.ttf"),
]

SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "SFMono-Regular, Consolas, 'Liberation Mono', Menlo, monospace"

# Matte Carbon palette
BG = "#0D1117"
SURFACE = "#11161F"
ROW_ALT = "#10151D"
CHIP = "#161D28"
CHIP_BORDER = "#2B3648"
RULE = "#21262D"
RULE_SOFT = "#1C232E"
GRID_LINE = "#18202B"
INK = "#F0F6FC"
BODY = "#D0D7DE"
MUTED = "#9198A1"

CYAN = "#67E8F9"
BLUE = "#79C0FF"
LILAC = "#CBB5E8"
EMERALD = "#4ADE80"
MINT = "#34D399"
GOLD = "#FDE68A"
AMBER = "#FCD34D"


def find_bold_font() -> Path:
    for p in FONT_CANDIDATES:
        if p.exists():
            return p
    raise FileNotFoundError("No supported Windows display TTF font found.")


def text_to_svg_path(text: str, font_path: Path, size: float, x0: float, baseline_y: float):
    fp = FontProperties(fname=str(font_path))
    tp = TextPath((0, 0), text, size=size, prop=fp)
    cmds, xs, ys = [], [], []
    for verts, code in tp.iter_segments():
        if code == MplPath.MOVETO:
            x, y = x0 + verts[0], baseline_y - verts[1]
            cmds.append(f"M{x:.2f},{y:.2f}"); xs.append(x); ys.append(y)
        elif code == MplPath.LINETO:
            x, y = x0 + verts[0], baseline_y - verts[1]
            cmds.append(f"L{x:.2f},{y:.2f}"); xs.append(x); ys.append(y)
        elif code == MplPath.CURVE3:
            x1, y1 = x0 + verts[0], baseline_y - verts[1]
            x2, y2 = x0 + verts[2], baseline_y - verts[3]
            cmds.append(f"Q{x1:.2f},{y1:.2f} {x2:.2f},{y2:.2f}")
            xs.extend([x1, x2]); ys.extend([y1, y2])
        elif code == MplPath.CURVE4:
            x1, y1 = x0 + verts[0], baseline_y - verts[1]
            x2, y2 = x0 + verts[2], baseline_y - verts[3]
            x3, y3 = x0 + verts[4], baseline_y - verts[5]
            cmds.append(f"C{x1:.2f},{y1:.2f} {x2:.2f},{y2:.2f} {x3:.2f},{y3:.2f}")
            xs.extend([x1, x2, x3]); ys.extend([y1, y2, y3])
        elif code == MplPath.CLOSEPOLY:
            cmds.append("Z")
    return " ".join(cmds), (min(xs), min(ys), max(xs), max(ys))


def star_points(cx: float, cy: float, r1: float, r2: float, pts: int = 5) -> str:
    coords = []
    for i in range(pts * 2):
        r = r1 if i % 2 == 0 else r2
        a = (i * math.pi / pts) - math.pi / 2.0
        coords.append(f"{cx + r * math.cos(a):.1f},{cy + r * math.sin(a):.1f}")
    return " ".join(coords)


# ─── Clickable Vector Icon Link Buttons ──────────────────────────────────────

def build_link_button(label: str, width: int, icon_svg: str) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="36" viewBox="0 0 {width} 36" role="img" aria-label="{escape(label)}">
  <rect x="0.5" y="0.5" width="{width - 1}" height="35" rx="6" fill="#131922" stroke="#30363D" stroke-width="1"/>
  <g transform="translate(13 10)">{icon_svg}</g>
  <text x="36" y="22.5" font-family="{SANS}" font-size="13" font-weight="600" fill="{INK}">{escape(label)}</text>
  <path d="M{width - 20} 21.5 L{width - 13} 14.5 M{width - 18.5} 14.5 L{width - 13} 14.5 L{width - 13} 20" fill="none" stroke="{MUTED}" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
"""


def build_link_buttons() -> dict[str, str]:
    globe = (
        f'<circle cx="8" cy="8" r="6.8" fill="none" stroke="{CYAN}" stroke-width="1.4"/>'
        f'<ellipse cx="8" cy="8" rx="3.1" ry="6.8" fill="none" stroke="{CYAN}" stroke-width="1.2"/>'
        f'<line x1="1.6" y1="8" x2="14.4" y2="8" stroke="{CYAN}" stroke-width="1.2"/>'
    )
    linkedin = (
        f'<rect x="1" y="1" width="14" height="14" rx="2.5" fill="none" stroke="{BLUE}" stroke-width="1.4"/>'
        f'<circle cx="4.8" cy="5.0" r="1.05" fill="{BLUE}"/>'
        f'<line x1="4.8" y1="7.2" x2="4.8" y2="11.6" stroke="{BLUE}" stroke-width="1.5" stroke-linecap="round"/>'
        f'<path d="M8.0 11.6 V7.3 M8.0 8.8 C8.4 7.3 11.2 7.1 11.2 9.1 V11.6" fill="none" stroke="{BLUE}" stroke-width="1.5" stroke-linecap="round"/>'
    )
    repos = (
        f'<path d="M3 2.5 H12.5 V13.5 H4.2 A1.7 1.7 0 0 1 2.5 11.8 V3.8 A1.3 1.3 0 0 1 3.8 2.5 Z" fill="none" stroke="{LILAC}" stroke-width="1.4"/>'
        f'<line x1="2.5" y1="10.8" x2="12.5" y2="10.8" stroke="{LILAC}" stroke-width="1.2"/>'
        f'<line x1="6" y1="5.8" x2="10" y2="5.8" stroke="{LILAC}" stroke-width="1.2" stroke-linecap="round"/>'
    )
    return {
        "link-portfolio.svg": build_link_button("Portfolio", 128, globe),
        "link-linkedin.svg": build_link_button("LinkedIn", 126, linkedin),
        "link-repos.svg": build_link_button("All Repositories", 168, repos),
    }


# ─── Masthead with Roaming Multi-Mood BitRobot ───────────────────────────────

def build_roaming_bit() -> str:
    speaker_dots = "".join(
        f'<circle cx="{col * 7}" cy="{52 + row * 7}" r="2" fill="#1a0a3a" fill-opacity="0.22"/>'
        for row in (-1, 0, 1)
        for col in (-2, -1, 0, 1, 2)
        if abs(row * 2) + abs(col) <= 3
    )

    happy_eyes = "".join(
        f'<ellipse cx="{ex}" cy="0" rx="9" ry="11" fill="{CYAN}">'
        f'<animate attributeName="ry" values="11;11;0.9;11;11" keyTimes="0;0.45;0.48;0.51;1" dur="3.8s" repeatCount="indefinite"/>'
        f'</ellipse>'
        f'<circle cx="{ex - 3}" cy="-4" r="3" fill="#ffffff"/>'
        f'<circle cx="{ex + 4}" cy="2" r="1.5" fill="#ffffff"/>'
        for ex in (-18, 18)
    )

    curious_eyes = "".join(
        f'<ellipse cx="{ex}" cy="0" rx="8.5" ry="10.5" fill="{MINT}"/>'
        f'<circle cx="{ex - 2.5}" cy="-3.5" r="2.8" fill="#ffffff"/>'
        for ex in (-18, 18)
    )

    excited_eyes = "".join(
        f'<polygon points="{star_points(ex, 0, 10.5, 4.8, 5)}" fill="{GOLD}"/>'
        for ex in (-18, 18)
    )

    # 18s roam waypoints freely across open right hero canvas (x=556..692, y=132..184)
    # Shadow follows X exactly along floor y=266
    roam_vals = "638 164; 556 132; 692 142; 676 184; 578 176; 638 164"
    shadow_vals = "638 266; 556 266; 692 266; 676 266; 578 266; 638 266"
    kt_roam = "0; 0.22; 0.44; 0.68; 0.86; 1"
    splines_roam = "0.45 0 0.55 1; 0.45 0 0.55 1; 0.45 0 0.55 1; 0.45 0 0.55 1; 0.45 0 0.55 1"

    return f"""
  <!-- Shadow tracking Bit horizontally on the open hero floor -->
  <g transform="translate(638 266)">
    <animateTransform attributeName="transform" type="translate"
      values="{shadow_vals}" keyTimes="{kt_roam}" calcMode="spline" keySplines="{splines_roam}"
      dur="18s" repeatCount="indefinite"/>
    <ellipse cx="0" cy="0" rx="32" ry="7" fill="{CYAN}" fill-opacity="0.14">
      <animate attributeName="rx" values="30;22;24;35;33;30" keyTimes="{kt_roam}" dur="18s" repeatCount="indefinite"/>
      <animate attributeName="fill" values="{CYAN};{CYAN};{MINT};{GOLD};{GOLD};{CYAN}" keyTimes="0;0.32;0.35;0.66;0.96;1" dur="18s" repeatCount="indefinite"/>
    </ellipse>
    <ellipse cx="0" cy="0" rx="16" ry="3.5" fill="{CYAN}" fill-opacity="0.22">
      <animate attributeName="fill" values="{CYAN};{CYAN};{MINT};{GOLD};{GOLD};{CYAN}" keyTimes="0;0.32;0.35;0.66;0.96;1" dur="18s" repeatCount="indefinite"/>
    </ellipse>
  </g>

  <!-- Roaming BitRobot -->
  <g transform="translate(638 164)">
    <animateTransform attributeName="transform" type="translate"
      values="{roam_vals}" keyTimes="{kt_roam}" calcMode="spline" keySplines="{splines_roam}"
      dur="18s" repeatCount="indefinite"/>
    <g transform="scale(0.60)">
      <!-- Subtle banking/hover tilt -->
      <g>
        <animateTransform attributeName="transform" type="rotate"
          values="0; 4.5; -2; -5; 2.5; 0" keyTimes="{kt_roam}" calcMode="spline" keySplines="{splines_roam}"
          dur="18s" repeatCount="indefinite"/>

        <!-- Left arm -->
        <g transform="translate(-75 30)">
          <animateTransform attributeName="transform" type="translate" values="-75 27; -75 33; -75 27" dur="2.8s" repeatCount="indefinite"/>
          <g transform="rotate(-17)">
            <ellipse cx="0" cy="0" rx="11" ry="16" fill="#f0ede4" stroke="#d4cfc2" stroke-width="1.5"/>
          </g>
        </g>

        <!-- Right arm (waves periodically) -->
        <g transform="translate(74 -14)">
          <g>
            <ellipse cx="0" cy="0" rx="11" ry="16" fill="#f0ede4" stroke="#d4cfc2" stroke-width="1.5"/>
            <animateTransform attributeName="transform" type="rotate"
              values="-42; -78; -36; -78; -42; -42"
              keyTimes="0; 0.08; 0.16; 0.24; 0.32; 1"
              dur="4.8s" repeatCount="indefinite"/>
          </g>
        </g>

        <!-- Feet -->
        <g transform="translate(-28 82)">
          <ellipse cx="0" cy="0" rx="13" ry="9" fill="#f0ede4" stroke="#d4cfc2" stroke-width="1.5"/>
          <ellipse cx="0" cy="5" rx="10" ry="4" fill="none" stroke="{CYAN}" stroke-opacity="0.85" stroke-width="2">
            <animate attributeName="stroke" values="{CYAN};{CYAN};{MINT};{GOLD};{GOLD};{CYAN}" keyTimes="0;0.32;0.35;0.66;0.96;1" dur="18s" repeatCount="indefinite"/>
          </ellipse>
        </g>
        <g transform="translate(28 82)">
          <ellipse cx="0" cy="0" rx="13" ry="9" fill="#f0ede4" stroke="#d4cfc2" stroke-width="1.5"/>
          <ellipse cx="0" cy="5" rx="10" ry="4" fill="none" stroke="{CYAN}" stroke-opacity="0.85" stroke-width="2">
            <animate attributeName="stroke" values="{CYAN};{CYAN};{MINT};{GOLD};{GOLD};{CYAN}" keyTimes="0;0.32;0.35;0.66;0.96;1" dur="18s" repeatCount="indefinite"/>
          </ellipse>
        </g>

        <!-- Body -->
        <ellipse cx="0" cy="42" rx="62" ry="52" fill="#f5f2ea" stroke="#dfd9cc" stroke-width="1.5"/>
        <circle cx="0" cy="52" r="18" fill="{LILAC}"/>
        {speaker_dots}

        <!-- Neck -->
        <ellipse cx="0" cy="-4" rx="18" ry="10" fill="#ebe7de" stroke="#d4cfc2" stroke-width="1"/>
        <ellipse cx="0" cy="-4" rx="21" ry="12" fill="none" stroke="{CYAN}" stroke-width="2.5">
          <animate attributeName="stroke" values="{CYAN};{CYAN};{MINT};{GOLD};{GOLD};{CYAN}" keyTimes="0;0.32;0.35;0.66;0.96;1" dur="18s" repeatCount="indefinite"/>
        </ellipse>

        <!-- Head -->
        <ellipse cx="0" cy="-62" rx="72" ry="62" fill="#f5f2ea" stroke="#dfd9cc" stroke-width="1.5"/>

        <!-- Ears -->
        <g transform="translate(-68 -58) rotate(-11.5)">
          <ellipse cx="0" cy="0" rx="11" ry="15" fill="{LILAC}" stroke="#b09ad4" stroke-width="1.5"/>
          <ellipse cx="0" cy="0" rx="14" ry="18" fill="none" stroke="{CYAN}" stroke-width="2">
            <animate attributeName="stroke" values="{CYAN};{CYAN};{MINT};{GOLD};{GOLD};{CYAN}" keyTimes="0;0.32;0.35;0.66;0.96;1" dur="18s" repeatCount="indefinite"/>
          </ellipse>
        </g>
        <g transform="translate(68 -58) rotate(11.5)">
          <ellipse cx="0" cy="0" rx="11" ry="15" fill="{LILAC}" stroke="#b09ad4" stroke-width="1.5"/>
          <ellipse cx="0" cy="0" rx="14" ry="18" fill="none" stroke="{CYAN}" stroke-width="2">
            <animate attributeName="stroke" values="{CYAN};{CYAN};{MINT};{GOLD};{GOLD};{CYAN}" keyTimes="0;0.32;0.35;0.66;0.96;1" dur="18s" repeatCount="indefinite"/>
          </ellipse>
        </g>

        <!-- Visor -->
        <rect x="-47" y="-103" width="94" height="60" rx="15" fill="none" stroke="{CYAN}" stroke-opacity="0.6" stroke-width="2.6">
          <animate attributeName="stroke" values="{CYAN};{CYAN};{MINT};{GOLD};{GOLD};{CYAN}" keyTimes="0;0.32;0.35;0.66;0.96;1" dur="18s" repeatCount="indefinite"/>
        </rect>
        <rect x="-46" y="-102" width="92" height="58" rx="14" fill="#111118" stroke="#2d333b" stroke-width="2"/>

        <!-- 3 Synchronized Moods from BitRobot.jsx -->
        <g transform="translate(0 -73)">
          <!-- Happy (visible at t=0) -->
          <g opacity="1">
            <animate attributeName="opacity" values="1;1;0;0;0;1" keyTimes="0;0.32;0.34;0.96;0.98;1" dur="18s" repeatCount="indefinite"/>
            {happy_eyes}
            <path d="M -13.7 12.8 A 14 14 0 0 0 13.7 12.8" fill="none" stroke="{CYAN}" stroke-width="3" stroke-linecap="round"/>
          </g>
          <!-- Curious -->
          <g opacity="0">
            <animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="0;0.32;0.34;0.64;0.66;1" dur="18s" repeatCount="indefinite"/>
            <g>
              <animateTransform attributeName="transform" type="translate" values="-3 0; 4 -1; -2 0" dur="3.5s" repeatCount="indefinite"/>
              {curious_eyes}
            </g>
            <path d="M -9 13 A 10 10 0 0 0 9 13" fill="none" stroke="{MINT}" stroke-width="3" stroke-linecap="round"/>
          </g>
          <!-- Excited (star eyes) -->
          <g opacity="0">
            <animate attributeName="opacity" values="0;0;1;1;0" keyTimes="0;0.64;0.66;0.96;0.98" dur="18s" repeatCount="indefinite"/>
            {excited_eyes}
            <path d="M -14 12.5 A 14 14 0 0 0 14 12.5" fill="none" stroke="{AMBER}" stroke-width="3.2" stroke-linecap="round"/>
          </g>
        </g>

        <!-- Antenna -->
        <g>
          <animateTransform attributeName="transform" type="rotate" values="-5 0 -122; 6 0 -122; -5 0 -122" dur="2.1s" repeatCount="indefinite"/>
          <line x1="0" y1="-122" x2="8" y2="-152" stroke="{LILAC}" stroke-width="3" stroke-linecap="round"/>
          <circle cx="9" cy="-157" r="11" fill="{EMERALD}" fill-opacity="0.32">
            <animate attributeName="r" values="9;13;9" dur="2.1s" repeatCount="indefinite"/>
            <animate attributeName="fill" values="{EMERALD};{EMERALD};{MINT};{GOLD};{GOLD};{EMERALD}" keyTimes="0;0.32;0.35;0.66;0.96;1" dur="18s" repeatCount="indefinite"/>
          </circle>
          <circle cx="9" cy="-157" r="7.5" fill="{EMERALD}">
            <animate attributeName="fill" values="{EMERALD};{EMERALD};{MINT};{GOLD};{GOLD};{EMERALD}" keyTimes="0;0.32;0.35;0.66;0.96;1" dur="18s" repeatCount="indefinite"/>
          </circle>
          <circle cx="7" cy="-159.5" r="2.5" fill="#ffffff"/>
        </g>

        <!-- Readable cycling speech bubble -->
        <g>
          <rect x="48" y="-128" width="128" height="36" rx="8" fill="{CHIP}" stroke="{LILAC}" stroke-width="2"/>
          <polygon points="56,-92 42,-78 72,-92" fill="{CHIP}"/>
          <polyline points="56,-92 42,-78 72,-92" fill="none" stroke="{LILAC}" stroke-width="1.8" stroke-linejoin="round"/>
          <text x="112" y="-105" text-anchor="middle" font-family="{SANS}" font-size="14.5" font-weight="700" fill="{INK}" opacity="1">hi! i&apos;m bit
            <animate attributeName="opacity" values="1;1;0;0;0;1" keyTimes="0;0.32;0.34;0.96;0.98;1" dur="18s" repeatCount="indefinite"/>
          </text>
          <text x="112" y="-105" text-anchor="middle" font-family="{SANS}" font-size="14" font-weight="700" fill="{MINT}" opacity="0">oh? nice code
            <animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="0;0.32;0.34;0.64;0.66;1" dur="18s" repeatCount="indefinite"/>
          </text>
          <text x="112" y="-105" text-anchor="middle" font-family="{SANS}" font-size="14.5" font-weight="700" fill="{GOLD}" opacity="0">bing! *
            <animate attributeName="opacity" values="0;0;1;1;0" keyTimes="0;0.64;0.66;0.96;0.98" dur="18s" repeatCount="indefinite"/>
          </text>
        </g>
      </g>
    </g>
  </g>
"""


def build_masthead(font_path: Path) -> str:
    title_path, bbox = text_to_svg_path("Nawal Fateh", font_path, size=54.0, x0=26.0, baseline_y=98.0)
    cursor_x = round(bbox[2] + 9.0, 1)
    print(f"Masthead title bbox={tuple(round(v, 1) for v in bbox)} | cursor_x={cursor_x}")

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 304" width="840" height="304" role="img" aria-label="Nawal Fateh — BSCS, Air University, Islamabad">
  <rect x="0.5" y="0.5" width="839" height="303" rx="6" fill="{BG}" stroke="{RULE}" stroke-width="1"/>

  <!-- Left editorial column (native 1:1 readable scale) -->
  <text x="28" y="42" font-family="{SANS}" font-size="12.5" font-weight="600" fill="{BLUE}">BSCS  ·  Air University, Islamabad</text>

  <path d="{title_path}" fill="{INK}"/>
  <rect x="{cursor_x}" y="92" width="12" height="4.5" fill="{CYAN}">
    <animate attributeName="opacity" values="1;1;0;0" keyTimes="0;0.49;0.5;1" dur="1.2s" repeatCount="indefinite"/>
  </rect>

  <text x="28" y="130" font-family="{SANS}" font-size="15" fill="{BODY}">Building meteorological satellite pipelines, full-stack</text>
  <text x="28" y="152" font-family="{SANS}" font-size="15" fill="{BODY}">web platforms, and low-level C / RISC-V systems.</text>

  <line x1="28" y1="176" x2="470" y2="176" stroke="{RULE}" stroke-width="1"/>

  <!-- Clean scannable vertical highlights -->
  <rect x="28" y="198" width="7" height="7" rx="1.5" fill="{CYAN}"/>
  <text x="44" y="206" font-family="{SANS}" font-size="13" font-weight="600" fill="{INK}">AI Research Assistant</text>
  <text x="184" y="206" font-family="{SANS}" font-size="12.5" fill="{MUTED}">·  ML &amp; predictive models (PhD mentorship)</text>

  <rect x="28" y="229" width="7" height="7" rx="1.5" fill="{LILAC}"/>
  <text x="44" y="237" font-family="{SANS}" font-size="13" font-weight="600" fill="{INK}">Joint Secretary &amp; Director</text>
  <text x="210" y="237" font-family="{SANS}" font-size="12.5" fill="{MUTED}">·  Student Societies, Air University</text>

  <rect x="28" y="260" width="7" height="7" rx="1.5" fill="{EMERALD}"/>
  <text x="44" y="268" font-family="{SANS}" font-size="13" font-weight="600" fill="{INK}">Certifications</text>
  <text x="135" y="268" font-family="{SANS}" font-size="12.5" fill="{MUTED}">·  NVIDIA GenAI · DeepLearning.AI · Security</text>

  <!-- Uncaged roaming BitRobot floating freely in open hero whitespace -->
  {build_roaming_bit()}
</svg>
"""


# ─── About: Clean 3-Stage Animated Systems Diagram ────────────────────────────

def build_about() -> str:
    # Three spacious horizontal cards: x=20, 298, 576 (width=244, height=92)
    cpu_icon = (
        f'<rect x="5" y="5" width="12" height="12" rx="1.5" fill="none" stroke="{EMERALD}" stroke-width="1.5"/>'
        f'<rect x="8.5" y="8.5" width="5" height="5" fill="{EMERALD}" fill-opacity="0.35"/>'
        f'<path d="M8 2 V5 M14 2 V5 M8 17 V20 M14 17 V20 M2 8 H5 M2 14 H5 M17 8 H20 M17 14 H20" stroke="{EMERALD}" stroke-width="1.3" stroke-linecap="round"/>'
    )
    layers_icon = (
        f'<polygon points="11,3 20,7.5 11,12 2,7.5" fill="none" stroke="{LILAC}" stroke-width="1.4" stroke-linejoin="round"/>'
        f'<polyline points="2,11.5 11,16 20,11.5" fill="none" stroke="{LILAC}" stroke-width="1.4" stroke-linejoin="round"/>'
        f'<polyline points="2,15.5 11,20 20,15.5" fill="none" stroke="{LILAC}" stroke-width="1.4" stroke-linejoin="round"/>'
    )
    orbit_icon = (
        f'<circle cx="11" cy="11" r="3.2" fill="{CYAN}" fill-opacity="0.35" stroke="{CYAN}" stroke-width="1.4"/>'
        f'<ellipse cx="11" cy="11" rx="9" ry="4" transform="rotate(-28 11 11)" fill="none" stroke="{CYAN}" stroke-width="1.3"/>'
        f'<circle cx="18.2" cy="7.2" r="1.6" fill="{CYAN}"/>'
    )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 132" width="840" height="132" role="img" aria-label="Three engineering layers: Low-Level and Kernel, Full-Stack Platforms, and Satellite and Vision.">
  <rect x="0.5" y="0.5" width="839" height="131" rx="6" fill="{BG}" stroke="{RULE}" stroke-width="1"/>

  <!-- Connectors between cards -->
  <line x1="264" y1="66" x2="298" y2="66" stroke="#30363D" stroke-width="1.5"/>
  <line x1="264" y1="66" x2="298" y2="66" stroke="{EMERALD}" stroke-width="1.5" stroke-dasharray="4 6">
    <animate attributeName="stroke-dashoffset" from="20" to="0" dur="1.1s" repeatCount="indefinite"/>
  </line>
  <line x1="542" y1="66" x2="576" y2="66" stroke="#30363D" stroke-width="1.5"/>
  <line x1="542" y1="66" x2="576" y2="66" stroke="{CYAN}" stroke-width="1.5" stroke-dasharray="4 6">
    <animate attributeName="stroke-dashoffset" from="20" to="0" dur="1.1s" repeatCount="indefinite"/>
  </line>

  <!-- Card 1: Low-Level & Kernel -->
  <rect x="20" y="20" width="244" height="92" rx="6" fill="{SURFACE}" stroke="#263040" stroke-width="1"/>
  <rect x="20" y="20" width="244" height="3" rx="1.5" fill="{EMERALD}"/>
  <g transform="translate(36 37)">{cpu_icon}</g>
  <text x="66" y="53" font-family="{SANS}" font-size="14" font-weight="700" fill="{INK}">Low-Level &amp; Kernel</text>
  <circle cx="246" cy="48" r="3.2" fill="{EMERALD}">
    <animate attributeName="opacity" values="1;0.35;0.35;1" keyTimes="0;0.33;0.85;1" dur="3.6s" repeatCount="indefinite"/>
  </circle>
  <text x="36" y="79" font-family="{SANS}" font-size="12.5" fill="{BODY}">C / C++  ·  xv6-riscv</text>
  <text x="36" y="98" font-family="{SANS}" font-size="12" fill="{MUTED}">Syscalls, scheduling, QEMU</text>

  <!-- Card 2: Full-Stack Platforms -->
  <rect x="298" y="20" width="244" height="92" rx="6" fill="{SURFACE}" stroke="#263040" stroke-width="1"/>
  <rect x="298" y="20" width="244" height="3" rx="1.5" fill="{LILAC}"/>
  <g transform="translate(314 37)">{layers_icon}</g>
  <text x="344" y="53" font-family="{SANS}" font-size="14" font-weight="700" fill="{INK}">Full-Stack Platforms</text>
  <circle cx="524" cy="48" r="3.2" fill="{LILAC}">
    <animate attributeName="opacity" values="0.35;1;0.35;0.35" keyTimes="0;0.33;0.66;1" dur="3.6s" repeatCount="indefinite"/>
  </circle>
  <text x="314" y="79" font-family="{SANS}" font-size="12.5" fill="{BODY}">FastAPI · NestJS · React</text>
  <text x="314" y="98" font-family="{SANS}" font-size="12" fill="{MUTED}">PostgreSQL, Redis, Docker</text>

  <!-- Card 3: Satellite & Vision -->
  <rect x="576" y="20" width="244" height="92" rx="6" fill="{SURFACE}" stroke="#263040" stroke-width="1"/>
  <rect x="576" y="20" width="244" height="3" rx="1.5" fill="{CYAN}"/>
  <g transform="translate(592 37)">{orbit_icon}</g>
  <text x="622" y="53" font-family="{SANS}" font-size="14" font-weight="700" fill="{INK}">Satellite &amp; Vision</text>
  <circle cx="802" cy="48" r="3.2" fill="{CYAN}">
    <animate attributeName="opacity" values="0.35;0.35;1;0.35" keyTimes="0;0.55;0.78;1" dur="3.6s" repeatCount="indefinite"/>
  </circle>
  <text x="592" y="79" font-family="{SANS}" font-size="12.5" fill="{BODY}">Meteosat HRIT/FCI · WRF</text>
  <text x="592" y="98" font-family="{SANS}" font-size="12" fill="{MUTED}">Satpy, OpenCV, MediaPipe</text>

  <!-- Small animated packets traveling across gaps -->
  <circle cy="66" r="3" fill="{EMERALD}">
    <animate attributeName="cx" values="264;298" dur="1.8s" repeatCount="indefinite"/>
    <animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.15;0.85;1" dur="1.8s" repeatCount="indefinite"/>
  </circle>
  <circle cy="66" r="3" fill="{CYAN}">
    <animate attributeName="cx" values="542;576" begin="0.9s" dur="1.8s" repeatCount="indefinite"/>
    <animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.15;0.85;1" begin="0.9s" dur="1.8s" repeatCount="indefinite"/>
  </circle>
</svg>
"""


# ─── High-Legibility Horizontal Icon Tech Stack (840x376) ────────────────────

def skill_icon(kind: str, accent: str) -> str:
    """Crisp 16x16 inline vector emblems for each technology/category."""
    icons = {
        "py": '<path d="M8 1.5C5.2 1.5 5 2.7 5 3.8V5.5H8.5V6.2H3.8C2.4 6.2 1.5 7.2 1.5 9.1C1.5 11 2.3 12 3.7 12H4.8V10.3C4.8 8.9 5.8 7.9 7.3 7.9H10.5C11.7 7.9 12.5 7 12.5 5.9V3.8C12.5 2.6 11.4 1.5 8 1.5Z" fill="#3776AB"/><circle cx="6.5" cy="3.5" r="0.8" fill="#ffffff"/><path d="M8 14.5C10.8 14.5 11 13.3 11 12.2V10.5H7.5V9.8H12.2C13.6 9.8 14.5 8.8 14.5 6.9C14.5 5 13.7 4 12.3 4H11.2V5.7C11.2 7.1 10.2 8.1 8.7 8.1H5.5C4.3 8.1 3.5 9 3.5 10.1V12.2C3.5 13.4 4.6 14.5 8 14.5Z" fill="#FFD43B"/><circle cx="9.5" cy="12.5" r="0.8" fill="#1a1a1a"/>',
        "ts": '<rect x="1.5" y="1.5" width="13" height="13" rx="2" fill="#3178C6"/><text x="8" y="11.8" text-anchor="middle" font-family="Arial,sans-serif" font-size="7.8" font-weight="700" fill="#ffffff">TS</text>',
        "js": '<rect x="1.5" y="1.5" width="13" height="13" rx="2" fill="#F7DF1E"/><text x="8.3" y="11.8" text-anchor="middle" font-family="Arial,sans-serif" font-size="7.8" font-weight="700" fill="#111111">JS</text>',
        "c": '<circle cx="8" cy="8" r="6.5" fill="#5C8DBC"/><text x="8" y="11.1" text-anchor="middle" font-family="Arial,sans-serif" font-size="8.6" font-weight="700" fill="#ffffff">C</text>',
        "cpp": '<polygon points="8,1.2 14,4.6 14,11.4 8,14.8 2,11.4 2,4.6" fill="#00599C"/><text x="8" y="10.7" text-anchor="middle" font-family="Arial,sans-serif" font-size="6.4" font-weight="700" fill="#ffffff">C+</text>',
        "dart": '<polygon points="3,5 9,2 14,7 11,14 5,12" fill="#0175C2"/><polygon points="3,5 9,2 11,8 5,12" fill="#29B6F6"/>',
        "sql": '<ellipse cx="8" cy="4" rx="5.5" ry="2.2" fill="none" stroke="#67E8F9" stroke-width="1.4"/><path d="M2.5 4 V12 C2.5 13.2 5 14.2 8 14.2 C11 14.2 13.5 13.2 13.5 12 V4 M2.5 8 C2.5 9.2 5 10.2 8 10.2 C11 10.2 13.5 9.2 13.5 8" fill="none" stroke="#67E8F9" stroke-width="1.3"/>',
        "sat": '<circle cx="8" cy="8" r="2.3" fill="#67E8F9"/><ellipse cx="8" cy="8" rx="6.8" ry="2.8" transform="rotate(-30 8 8)" fill="none" stroke="#67E8F9" stroke-width="1.3"/><circle cx="13.5" cy="5" r="1.2" fill="#ffffff"/>',
        "grid": '<rect x="2" y="2" width="12" height="12" rx="1.5" fill="none" stroke="#67E8F9" stroke-width="1.3"/><path d="M2 6 H14 M2 10 H14 M6 2 V14 M10 2 V14" stroke="#67E8F9" stroke-width="1" stroke-opacity="0.75"/>',
        "wave": '<path d="M1.5 10.5 Q4.5 3.5 8 8 T14.5 5.5" fill="none" stroke="#79C0FF" stroke-width="1.7" stroke-linecap="round"/><circle cx="8" cy="8" r="1.4" fill="#67E8F9"/>',
        "cv": '<circle cx="8" cy="5" r="2.6" fill="none" stroke="#FF5E5B" stroke-width="1.5"/><circle cx="4.8" cy="10.8" r="2.6" fill="none" stroke="#4ADE80" stroke-width="1.5"/><circle cx="11.2" cy="10.8" r="2.6" fill="none" stroke="#60A5FA" stroke-width="1.5"/>',
        "hand": '<path d="M3 10.5 C5 6 7 12 9 7 S12.5 5 13.5 8.5" fill="none" stroke="#00B4D8" stroke-width="1.7" stroke-linecap="round"/><circle cx="3" cy="10.5" r="1.2" fill="#67E8F9"/><circle cx="13.5" cy="8.5" r="1.2" fill="#67E8F9"/>',
        "bolt": '<polygon points="9.5,1.5 3,9 7.5,9 6.5,14.5 13,7 8.5,7" fill="#009688"/>',
        "nest": '<path d="M8 1.8 L13.5 4.2 V8.6 C13.5 11.4 11 13.6 8 14.5 C5 13.6 2.5 11.4 2.5 8.6 V4.2 Z" fill="none" stroke="#E0234E" stroke-width="1.5"/><circle cx="8" cy="8" r="2" fill="#E0234E"/>',
        "node": '<polygon points="8,1.5 13.8,4.8 13.8,11.2 8,14.5 2.2,11.2 2.2,4.8" fill="none" stroke="#68A063" stroke-width="1.5"/><circle cx="8" cy="8" r="2" fill="#68A063"/>',
        "lock": '<rect x="3.2" y="7" width="9.6" height="6.8" rx="1.4" fill="none" stroke="#CBB5E8" stroke-width="1.4"/><path d="M5.2 7 V5 A2.8 2.8 0 0 1 10.8 5 V7" fill="none" stroke="#CBB5E8" stroke-width="1.4"/>',
        "db": '<rect x="2.5" y="2.5" width="11" height="11" rx="2" fill="none" stroke="#CBB5E8" stroke-width="1.4"/><line x1="2.5" y1="6.5" x2="13.5" y2="6.5" stroke="#CBB5E8" stroke-width="1.2"/><line x1="2.5" y1="10" x2="13.5" y2="10" stroke="#CBB5E8" stroke-width="1.2"/>',
        "dot": '<rect x="1.5" y="1.5" width="13" height="13" rx="2" fill="#512BD4"/><text x="8" y="10.7" text-anchor="middle" font-family="Arial,sans-serif" font-size="6.1" font-weight="700" fill="#ffffff">.NET</text>',
        "react": '<circle cx="8" cy="8" r="1.6" fill="#61DAFB"/><ellipse cx="8" cy="8" rx="6.8" ry="2.6" fill="none" stroke="#61DAFB" stroke-width="1.15"/><ellipse cx="8" cy="8" rx="6.8" ry="2.6" transform="rotate(60 8 8)" fill="none" stroke="#61DAFB" stroke-width="1.15"/><ellipse cx="8" cy="8" rx="6.8" ry="2.6" transform="rotate(120 8 8)" fill="none" stroke="#61DAFB" stroke-width="1.15"/>',
        "next": '<circle cx="8" cy="8" r="6.5" fill="#111111" stroke="#F0F6FC" stroke-width="1.2"/><path d="M5.5 11.2 V4.8 L11.5 12" fill="none" stroke="#F0F6FC" stroke-width="1.4" stroke-linecap="round"/><line x1="10.5" y1="4.8" x2="10.5" y2="9" stroke="#F0F6FC" stroke-width="1.4" stroke-linecap="round"/>',
        "pin": '<path d="M8 14.5 C8 14.5 13 9.7 13 6.2 A5 5 0 1 0 3 6.2 C3 9.7 8 14.5 8 14.5 Z" fill="none" stroke="#4ADE80" stroke-width="1.4"/><circle cx="8" cy="6.2" r="1.8" fill="#4ADE80"/>',
        "map": '<polygon points="2,3.5 6,2 10,3.5 14,2 14,12.5 10,14 6,12.5 2,14" fill="none" stroke="#79C0FF" stroke-width="1.3" stroke-linejoin="round"/><line x1="6" y1="2" x2="6" y2="12.5" stroke="#79C0FF" stroke-width="1.1"/><line x1="10" y1="3.5" x2="10" y2="14" stroke="#79C0FF" stroke-width="1.1"/>',
        "wind": '<path d="M2 6.5 C4 3.5 7 3.5 8 6.5 C9 9.5 12 9.5 14 6.5" fill="none" stroke="#38BDF8" stroke-width="1.6" stroke-linecap="round"/><path d="M2 10.5 C4 7.5 7 7.5 8 10.5 C9 13.5 12 13.5 14 10.5" fill="none" stroke="#38BDF8" stroke-width="1.6" stroke-linecap="round"/>',
        "flutter": '<polygon points="9,1.5 13,1.5 5.5,9 3.5,7" fill="#54C5F8"/><polygon points="9.2,7.2 13,7.2 8.5,11.7 13,14.5 9,14.5 5.5,11" fill="#01579B"/>',
        "pg": '<ellipse cx="8" cy="4.2" rx="5" ry="2.2" fill="#4169E1" fill-opacity="0.35" stroke="#60A5FA" stroke-width="1.3"/><path d="M3 4.2 V11.5 C3 12.8 5.2 13.8 8 13.8 C10.8 13.8 13 12.8 13 11.5 V4.2" fill="none" stroke="#60A5FA" stroke-width="1.3"/>',
        "redis": '<polygon points="8,2.5 14,5.5 8,8.5 2,5.5" fill="#DC382D"/><polyline points="2,8.5 8,11.5 14,8.5" fill="none" stroke="#FF6B6B" stroke-width="1.4" stroke-linejoin="round"/><polyline points="2,11 8,14 14,11" fill="none" stroke="#DC382D" stroke-width="1.4" stroke-linejoin="round"/>',
        "fire": '<path d="M8.5 1.8 C9 4.5 12 6.2 12 9.5 A4 4 0 1 1 4 9.5 C4 7.2 5.4 5.5 6.8 4.4 C6.8 6 7.8 6.4 8.5 1.8 Z" fill="#FFCA28" stroke="#FFA000" stroke-width="0.9"/>',
        "docker": '<rect x="3" y="6" width="2.4" height="2.2" fill="#2496ED"/><rect x="6" y="6" width="2.4" height="2.2" fill="#2496ED"/><rect x="9" y="6" width="2.4" height="2.2" fill="#2496ED"/><rect x="6" y="3.3" width="2.4" height="2.2" fill="#2496ED"/><path d="M1.8 9 H13.5 C13.2 12 10.8 13.5 7.5 13.5 C4.2 13.5 2 11.8 1.8 9 Z" fill="#2496ED"/>',
        "gha": '<circle cx="8" cy="8" r="6" fill="none" stroke="#4ADE80" stroke-width="1.4"/><polygon points="6.8,5.3 11.2,8 6.8,10.7" fill="#4ADE80"/>',
        "term": '<rect x="1.5" y="2.5" width="13" height="11" rx="1.8" fill="none" stroke="#9198A1" stroke-width="1.4"/><polyline points="4.2,6.2 6.8,8.2 4.2,10.2" fill="none" stroke="#4ADE80" stroke-width="1.4" stroke-linecap="round"/><line x1="8" y1="10.2" x2="11.5" y2="10.2" stroke="#4ADE80" stroke-width="1.4" stroke-linecap="round"/>',
        "cpu": '<rect x="4" y="4" width="8" height="8" rx="1" fill="none" stroke="#CBB5E8" stroke-width="1.4"/><path d="M6.2 1.8 V4 M9.8 1.8 V4 M6.2 12 V14.2 M9.8 12 V14.2 M1.8 6.2 H4 M1.8 9.8 H4 M12 6.2 H14.2 M12 9.8 H14.2" stroke="#CBB5E8" stroke-width="1.2" stroke-linecap="round"/>',
        "net": '<circle cx="8" cy="3.2" r="1.8" fill="none" stroke="#CBB5E8" stroke-width="1.3"/><circle cx="3.2" cy="12.5" r="1.8" fill="none" stroke="#CBB5E8" stroke-width="1.3"/><circle cx="12.8" cy="12.5" r="1.8" fill="none" stroke="#CBB5E8" stroke-width="1.3"/><line x1="7.2" y1="4.8" x2="4" y2="10.8" stroke="#CBB5E8" stroke-width="1.2"/><line x1="8.8" y1="4.8" x2="12" y2="10.8" stroke="#CBB5E8" stroke-width="1.2"/><line x1="5" y1="12.5" x2="11" y2="12.5" stroke="#CBB5E8" stroke-width="1.2"/>',
    }
    return icons.get(kind, f'<circle cx="8" cy="8" r="4" fill="{accent}"/>')


def build_tech_stack() -> str:
    rows = [
        ("Languages", BLUE, [("py", "Python"), ("ts", "TypeScript"), ("js", "JavaScript"), ("c", "C"), ("cpp", "C++"), ("dart", "Dart"), ("sql", "SQL")]),
        ("Satellite & AI", CYAN, [("sat", "Satpy"), ("grid", "WRF NetCDF"), ("wave", "Pyresample"), ("grid", "NumPy"), ("cv", "OpenCV"), ("hand", "MediaPipe")]),
        ("Backend", LILAC, [("bolt", "FastAPI"), ("nest", "NestJS"), ("node", "Node.js"), ("lock", "JWT / RBAC"), ("db", "TypeORM"), ("dot", ".NET")]),
        ("Frontend & Maps", BLUE, [("react", "React"), ("next", "Next.js"), ("pin", "Leaflet"), ("map", "GeoJSON"), ("wind", "Tailwind"), ("flutter", "Flutter")]),
        ("Data & DevOps", EMERALD, [("pg", "PostgreSQL"), ("redis", "Redis"), ("fire", "Firebase"), ("docker", "Docker"), ("gha", "GitHub Actions"), ("term", "Linux")]),
        ("Systems & Net", LILAC, [("cpu", "xv6-riscv"), ("term", "QEMU"), ("cpu", "VirtIO"), ("term", "POSIX"), ("cpu", "x86 ASM"), ("net", "OSPF / VLAN")]),
    ]

    row_h = 58
    y_start = 14
    badge_h = 34
    badge_gap = 8
    max_right = 820

    parts = []
    for idx, (cat, accent, items) in enumerate(rows):
        ry = y_start + idx * row_h
        if idx % 2 == 1:
            parts.append(f'<rect x="1" y="{ry}" width="838" height="{row_h}" fill="{ROW_ALT}"/>')
        if idx > 0:
            parts.append(f'<line x1="18" y1="{ry}" x2="822" y2="{ry}" stroke="{RULE_SOFT}" stroke-width="1"/>')

        # Left category label with crisp accent bar
        parts.append(
            f'<rect x="20" y="{ry + 19}" width="3.5" height="20" rx="1.5" fill="{accent}"/>'
            f'<text x="33" y="{ry + 33.5}" font-family="{SANS}" font-size="13.5" font-weight="700" fill="{INK}">{escape(cat)}</text>'
        )

        # Horizontal unwrapped icon badges
        bx = 186.0
        by = ry + (row_h - badge_h) / 2.0
        for kind, label in items:
            bw = round(36.0 + len(label) * 7.2, 1)
            parts.append(
                f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bw:.1f}" height="{badge_h}" rx="5" '
                f'fill="{CHIP}" stroke="{CHIP_BORDER}" stroke-width="1"/>'
                f'<g transform="translate({bx + 9:.1f} {by + 9:.1f})">{skill_icon(kind, accent)}</g>'
                f'<text x="{bx + 31:.1f}" y="{by + 21.5:.1f}" font-family="{SANS}" font-size="12.5" font-weight="600" fill="{INK}">{escape(label)}</text>'
            )
            bx += bw + badge_gap

        end_x = bx - badge_gap
        print(f"Stack row '{cat}': end_x={end_x:.1f} (limit {max_right})")
        if end_x > max_right:
            raise ValueError(f"Row '{cat}' overflows right edge: {end_x:.1f} > {max_right}")

    total_h = y_start * 2 + len(rows) * row_h
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 {total_h}" width="840" height="{total_h}" role="img" aria-label="Technical stack grouped into six readable rows with icons.">
  <rect x="0.5" y="0.5" width="839" height="{total_h - 1}" rx="6" fill="{BG}" stroke="{RULE}" stroke-width="1"/>
  {''.join(parts)}
</svg>
"""


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    font_path = find_bold_font()
    print(f"Display font: {font_path.name}")

    outputs = {}
    outputs.update(build_link_buttons())
    outputs["masthead.svg"] = build_masthead(font_path)
    outputs["about.svg"] = build_about()
    outputs["tech-stack.svg"] = build_tech_stack()

    for name, content in outputs.items():
        path = OUT_DIR / name
        path.write_text(content, encoding="utf-8")
        print(f"Wrote {name} ({len(content)} bytes)")


if __name__ == "__main__":
    main()
