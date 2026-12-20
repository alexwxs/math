"""Build Year 12 pages from structured chapter content."""

from __future__ import annotations

import runpy
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "public" / "year12"
MEDIA_OUT = OUT_DIR / "media"
CONTENT = ROOT / "content" / "year12"
SCRIPTS = Path(__file__).resolve().parent

sys.path.insert(0, str(SCRIPTS))
from site_common import enhance_blocks, page  # noqa: E402
from integral_calculus_1_content import integral_calculus_1_blocks  # noqa: E402
from integral_calculus_2_content import integral_calculus_2_blocks  # noqa: E402
from integral_calculus_3_content import integral_calculus_3_blocks  # noqa: E402
from integral_calculus_4_content import integral_calculus_4_blocks  # noqa: E402
from geom_apps_integration_1_content import geom_apps_integration_1_blocks  # noqa: E402
from geom_apps_integration_2_content import geom_apps_integration_2_blocks  # noqa: E402
from geom_apps_integration_3_content import geom_apps_integration_3_blocks  # noqa: E402
from vector_geometry_1_content import vector_geometry_1_blocks  # noqa: E402
from vector_geometry_2_content import vector_geometry_2_blocks  # noqa: E402
from vector_geometry_3_content import vector_geometry_3_blocks  # noqa: E402
from log_calculus_1_content import log_calculus_1_blocks  # noqa: E402
from log_calculus_2_content import log_calculus_2_blocks  # noqa: E402
from exp_calculus_1_content import exp_calculus_1_blocks  # noqa: E402
from exp_calculus_2_content import exp_calculus_2_blocks  # noqa: E402
from trig_calculus_1_content import trig_calculus_1_blocks  # noqa: E402
from trig_calculus_2_content import trig_calculus_2_blocks  # noqa: E402
from trig_calculus_3_content import trig_calculus_3_blocks  # noqa: E402
from trig_calculus_4_content import trig_calculus_4_blocks  # noqa: E402
from trig_calculus_5_content import trig_calculus_5_blocks  # noqa: E402
from inv_trig_calculus_1_content import inv_trig_calculus_1_blocks  # noqa: E402

MATH_SCRIPT = """
  <script>
    window.MathJax = {
      tex: { inlineMath: [['$', '$'], ['\\\\(', '\\\\)']], displayMath: [['$$', '$$'], ['\\\\[', '\\\\]']] },
      options: { renderActions: { addMenu: [] } }
    };
  </script>
  <script defer src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-chtml.js"></script>
"""


def term_heading(title: str) -> str:
    return f'<h1 class="term">{title}</h1>'


def term_placeholder(note: str = "Content coming soon.") -> list[str]:
    return [f'<p class="term-placeholder">{note}</p>']


def main() -> None:
    for script in (
        "render_vg1_q1.py",
        "render_vg1_q2.py",
        "render_vg1_q2_level3.py",
        "render_integral_calculus_diagrams.py",
        "render_ic34_diagrams.py",
        "render_geom_apps_diagrams.py",
        "render_log1_ex3_q2.py",
        "render_log1_ex3_q1c.py",
    ):
        path = SCRIPTS / script
        if path.exists():
            runpy.run_path(str(path))

    if OUT_DIR.exists():
        shutil.rmtree(OUT_DIR)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    MEDIA_OUT.mkdir(parents=True, exist_ok=True)

    src_media = CONTENT / "media"
    if src_media.exists():
        for f in src_media.glob("*"):
            if f.is_file():
                shutil.copy2(f, MEDIA_OUT / f.name)

    # Term 3 (10): Integral Calculus I–IV, Geom. Apps of Integration I–III, Vector Geometry I–III.
    term3_lessons = (
        integral_calculus_1_blocks()
        + integral_calculus_2_blocks()
        + integral_calculus_3_blocks()
        + integral_calculus_4_blocks()
        + geom_apps_integration_1_blocks()
        + geom_apps_integration_2_blocks()
        + geom_apps_integration_3_blocks()
        + vector_geometry_1_blocks()
        + vector_geometry_2_blocks()
        + vector_geometry_3_blocks()
    )
    # Term 4 (10): Log I–II, Exp I–II, Trig I–V, Inv Trig I.
    term4_lessons = (
        log_calculus_1_blocks()
        + log_calculus_2_blocks()
        + exp_calculus_1_blocks()
        + exp_calculus_2_blocks()
        + trig_calculus_1_blocks()
        + trig_calculus_2_blocks()
        + trig_calculus_3_blocks()
        + trig_calculus_4_blocks()
        + trig_calculus_5_blocks()
        + inv_trig_calculus_1_blocks()
    )
    blocks = (
        ['<h1 class="doc-title">Year 12 — Questions and Solutions</h1>']
        + [term_heading("2026 Term 3")]
        + term3_lessons
        + [term_heading("2026 Term 4")]
        + term4_lessons
        + [term_heading("2027 Term 1")]
        + term_placeholder()
        + [term_heading("2027 Term 2")]
        + term_placeholder()
    )
    enhanced, toc = enhance_blocks(blocks)
    html = page(
        title="Year 12 — Questions and Solutions",
        active_year=12,
        toc=toc,
        body="\n".join(enhanced),
        math_script=MATH_SCRIPT,
    )
    (OUT_DIR / "index.html").write_text(html, encoding="utf-8")
    print(f"Built {OUT_DIR / 'index.html'} ({len(enhanced)} blocks)")


if __name__ == "__main__":
    main()
