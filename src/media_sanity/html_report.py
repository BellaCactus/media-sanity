from __future__ import annotations

import html
from datetime import datetime

from .scanner import Finding


def render_report(findings: list[Finding], *, title: str = "media-sanity") -> str:
    def esc(s: str) -> str:
        return html.escape(s, quote=True)

    rows = []
    for f in findings:
        issues = "<br>".join(esc(i) for i in (f.issues or ["(ok)"]))
        sig = esc(f.signature or "(unknown)")
        cls = "bad" if f.issues else "ok"
        rows.append(
            f"<tr class='{cls}'>"
            f"<td class='mono'>{esc(f.ext)}</td>"
            f"<td class='mono'>{sig}</td>"
            f"<td class='mono'>{f.size}</td>"
            f"<td class='mono'>{esc(f.path)}</td>"
            f"<td>{issues}</td>"
            f"</tr>"
        )

    bad = sum(1 for f in findings if f.issues)

    return f"""<!doctype html>
<html lang='en'>
<head>
  <meta charset='utf-8' />
  <meta name='viewport' content='width=device-width,initial-scale=1' />
  <title>{esc(title)}</title>
  <style>
    :root{{ --bg:#070707; --panel:rgba(255,255,255,.06); --border:rgba(255,255,255,.12);
      --text:#f6f6f6; --muted:#b9b9c2; --pink:#ff78c8; --pink2:#ffb3e6; }}
    body{{ margin:0; font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; background:var(--bg); color:var(--text); }}
    .wrap{{ max-width:1200px; margin:0 auto; padding:24px; }}
    .card{{ background:var(--panel); border:1px solid var(--border); border-radius:14px; padding:16px; margin:14px 0; }}
    .muted{{ color:var(--muted); }}
    .mono{{ font-variant-ligatures:none; }}
    table{{ width:100%; border-collapse:collapse; }}
    th,td{{ padding:10px 10px; border-bottom:1px solid rgba(255,255,255,.08); vertical-align:top; }}
    th{{ text-align:left; color:var(--muted); font-weight:600; }}
    tr.ok td{{ opacity:.88; }}
    tr.bad td{{ background:rgba(255,120,200,.06); }}
    code{{ color:var(--pink2); }}
  </style>
</head>
<body>
  <div class='wrap'>
    <div class='card'>
      <h1 style='margin:0 0 8px'>{esc(title)}</h1>
      <div class='muted'>generated {datetime.now().isoformat(timespec='seconds')} • files: {len(findings)} • flagged: {bad}</div>
    </div>
    <div class='card'>
      <table>
        <thead>
          <tr><th>ext</th><th>signature</th><th>bytes</th><th>path</th><th>issues</th></tr>
        </thead>
        <tbody>
          {''.join(rows)}
        </tbody>
      </table>
    </div>
  </div>
</body>
</html>"""
