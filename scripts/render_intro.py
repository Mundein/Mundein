#!/usr/bin/env python3
"""Render assets/intro.svg for the profile README with the given DeskHub version.

The intro block is an SVG so its styling survives GitHub's README
sanitizer. The DeskHub version line inside it is filled in from the
latest release tag by the update-deskhub-version workflow.
"""
import pathlib
import sys

TEMPLATE = r"""<svg xmlns="http://www.w3.org/2000/svg" width="860" height="282" viewBox="0 0 860 282"><text x="0" y="30" font-family="-apple-system, 'Segoe UI', Helvetica, Arial, sans-serif" font-size="25" fill="#ffffff" font-weight="700">Michael Whisenand</text><text x="0" y="56" font-family="-apple-system, 'Segoe UI', Helvetica, Arial, sans-serif" font-size="15.5" fill="#8ab4f8" font-weight="400">Business Program Manager · Fleet Operations · Site Readiness</text><text x="0" y="96" font-family="-apple-system, 'Segoe UI', Helvetica, Arial, sans-serif" font-size="17.5" fill="#ffffff" font-weight="700">About me</text><circle cx="5" cy="118" r="2.4" fill="#c9d1d9"/><text x="18" y="122" font-family="-apple-system, 'Segoe UI', Helvetica, Arial, sans-serif" font-size="14.5" fill="#c9d1d9"><tspan font-weight="400" fill="#c9d1d9">Business Program Manager at </tspan><tspan font-weight="700" fill="#ffffff">Magnit</tspan><tspan font-weight="400" fill="#c9d1d9">, supporting </tspan><tspan font-weight="700" fill="#ffffff">Waymo</tspan><tspan font-weight="400" fill="#c9d1d9">. Depot network readiness and the automated gate</tspan></text><text x="18" y="143" font-family="-apple-system, 'Segoe UI', Helvetica, Arial, sans-serif" font-size="14.5" fill="#c9d1d9"><tspan font-weight="400" fill="#c9d1d9">access rollout.</tspan></text><circle cx="5" cy="164" r="2.4" fill="#c9d1d9"/><text x="18" y="168" font-family="-apple-system, 'Segoe UI', Helvetica, Arial, sans-serif" font-size="14.5" fill="#c9d1d9"><tspan font-weight="400" fill="#c9d1d9">After hours: </tspan><tspan font-weight="700" fill="#e08a3c">DeskHub Companion</tspan><tspan font-weight="400" fill="#c9d1d9"> (currently {version}) and </tspan><tspan font-weight="700" fill="#e08a3c">Sorrel</tspan><tspan font-weight="400" fill="#c9d1d9">.</tspan></text><circle cx="5" cy="192" r="2.4" fill="#c9d1d9"/><text x="18" y="196" font-family="-apple-system, 'Segoe UI', Helvetica, Arial, sans-serif" font-size="14.5" fill="#c9d1d9"><tspan font-weight="400" fill="#c9d1d9">Los Angeles. Open to relocation.</tspan></text><text x="0" y="240" font-family="-apple-system, 'Segoe UI', Helvetica, Arial, sans-serif" font-size="17.5" fill="#ffffff" font-weight="700">Tools</text><text x="0" y="266" font-family="-apple-system, 'Segoe UI', Helvetica, Arial, sans-serif" font-size="14.5" fill="#c9d1d9" font-weight="400">Python · SQL · JavaScript · HTML/CSS · Google Sheets · Jira · Git</text></svg>"""

def main() -> None:
    version = sys.argv[1] if len(sys.argv) > 1 else "v1.7.3"
    out = pathlib.Path(__file__).resolve().parent.parent / "assets" / "intro.svg"
    out.write_text(TEMPLATE.replace("{version}", version))
    print(f"Wrote {out} at {version}")

if __name__ == "__main__":
    main()
