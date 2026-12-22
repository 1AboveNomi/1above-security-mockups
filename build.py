#!/usr/bin/env python3
"""Generate static mockup HTML pages for the healthcare UI gallery.

Run: python3 mockups/build.py
Outputs static HTML beside this file. Shared assets: styles.css, app.js.
All patient, clinic, vendor and finding data is synthetic.
"""
from pathlib import Path
import random

OUT = Path(__file__).resolve().parent

# ---------- Inline SVG icons (Lucide-like, 24px grid, stroke-based) ----------
ICONS = {
    "home": '<path d="M3 10.5 12 3l9 7.5"/><path d="M5 9.5V21h14V9.5"/><path d="M9 21v-7h6v7"/>',
    "grid": '<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/>',
    "clipboard": '<rect x="5" y="4" width="14" height="17" rx="2"/><path d="M9 4V3h6v1"/><path d="M9 11h6"/><path d="M9 15h6"/>',
    "shield-alert": '<path d="M12 3 5 6v6c0 4.5 3 7.5 7 9 4-1.5 7-4.5 7-9V6l-7-3Z"/><path d="M12 8v4"/><path d="M12 16h.01"/>',
    "git-pr": '<circle cx="6" cy="6" r="2.5"/><circle cx="6" cy="18" r="2.5"/><circle cx="18" cy="18" r="2.5"/><path d="M6 8.5v7"/><path d="M18 15.5V11a3 3 0 0 0-3-3h-2.5"/><path d="m14 5.5-2.5 2.5L14 10.5"/>',
    "package": '<path d="m12 3 8 4.5v9L12 21l-8-4.5v-9L12 3Z"/><path d="m4 7.5 8 4.5 8-4.5"/><path d="M12 12v9"/>',
    "server": '<rect x="3" y="4" width="18" height="7" rx="1.5"/><rect x="3" y="13" width="18" height="7" rx="1.5"/><path d="M7 7.5h.01M7 16.5h.01"/>',
    "heart-pulse": '<path d="M20.8 5.6a5 5 0 0 0-7.1 0L12 7.3l-1.7-1.7a5 5 0 0 0-7.1 7.1l1.7 1.7L12 21l7.1-6.6 1.7-1.7a5 5 0 0 0 0-7.1Z"/><path d="M3.5 12h4l1.5-3 2.5 6 2-4 1.5 1h5.5"/>',
    "layers": '<path d="m12 3 9 5-9 5-9-5 9-5Z"/><path d="m3 13 9 5 9-5"/>',
    "folder": '<path d="M3 6a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V6Z"/>',
    "handshake": '<path d="m11 17 2 2a1 1 0 1 0 3-3"/><path d="m14 14 2.5 2.5a1 1 0 1 0 3-3l-3.9-3.9a3 3 0 0 0-4.2 0l-.9.9a1 1 0 1 1-3-3l2.8-2.8a5.8 5.8 0 0 1 8 0l2.8 2.7a2 2 0 1 1-2.8 2.8"/><path d="m2 14 4 4"/><path d="m4 12 4 4"/>',
    "radar": '<path d="M19.07 4.93A10 10 0 0 0 6.99 3.34"/><path d="M2.29 9.62a10 10 0 1 0 19.02-1.27"/><path d="M16.24 7.76a6 6 0 1 0-8.01 8.91"/><circle cx="12" cy="12" r="2"/><path d="m13.41 10.59 5.66-5.66"/>',
    "book": '<path d="M2 5.5A2.5 2.5 0 0 1 4.5 3H11v17H4.5A2.5 2.5 0 0 1 2 17.5v-12Z"/><path d="M22 5.5A2.5 2.5 0 0 0 19.5 3H13v17h6.5a2.5 2.5 0 0 0 2.5-2.5v-12Z"/><path d="M6 7h2M6 11h2M16 7h2M16 11h2"/>',
    "plug": '<path d="M12 22v-4"/><path d="M9 7V2"/><path d="M15 7V2"/><path d="M6 7h12v4a6 6 0 0 1-12 0V7Z"/>',
    "key": '<circle cx="7.5" cy="15.5" r="4.5"/><path d="m10.7 12.3 8.8-8.8"/><path d="m17 6 2.5 2.5"/><path d="m14.5 8.5 2.5 2.5"/>',
    "settings": '<path d="M12.2 2h-.4a2 2 0 0 0-2 2v.2a2 2 0 0 1-1 1.7l-.4.3a2 2 0 0 1-2 0l-.2-.1a2 2 0 0 0-2.7.7l-.2.4a2 2 0 0 0 .7 2.7l.2.1a2 2 0 0 1 1 1.7v.5a2 2 0 0 1-1 1.7l-.2.1a2 2 0 0 0-.7 2.7l.2.4a2 2 0 0 0 2.7.7l.2-.1a2 2 0 0 1 2 0l.4.3a2 2 0 0 1 1 1.7V20a2 2 0 0 0 2 2h.4a2 2 0 0 0 2-2v-.2a2 2 0 0 1 1-1.7l.4-.3a2 2 0 0 1 2 0l.2.1a2 2 0 0 0 2.7-.7l.2-.4a2 2 0 0 0-.7-2.7l-.2-.1a2 2 0 0 1-1-1.7v-.5a2 2 0 0 1 1-1.7l.2-.1a2 2 0 0 0 .7-2.7l-.2-.4a2 2 0 0 0-2.7-.7l-.2.1a2 2 0 0 1-2 0l-.4-.3a2 2 0 0 1-1-1.7V4a2 2 0 0 0-2-2Z"/><circle cx="12" cy="12" r="3"/>',
    "chevrons-up-down": '<path d="m7 15 5 5 5-5"/><path d="m7 9 5-5 5 5"/>',
    "chevron-down": '<path d="m6 9 6 6 6-6"/>',
    "chevron-right": '<path d="m9 6 6 6-6 6"/>',
    "chevron-left": '<path d="m15 6-6 6 6 6"/>',
    "search": '<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>',
    "plus": '<path d="M12 5v14M5 12h14"/>',
    "x": '<path d="M6 6l12 12M18 6 6 18"/>',
    "check": '<path d="m5 12 5 5L20 7"/>',
    "minus": '<path d="M5 12h14"/>',
    "arrow-right": '<path d="M4 12h16"/><path d="m14 6 6 6-6 6"/>',
    "arrow-up": '<path d="M12 20V4"/><path d="m6 10 6-6 6 6"/>',
    "arrow-left": '<path d="M20 12H4"/><path d="m10 6-6 6 6 6"/>',
    "paperclip": '<path d="m20.5 11.5-8.8 8.8a5 5 0 0 1-7.1-7.1l9.2-9.2a3.5 3.5 0 0 1 5 5l-9.2 9.2a2 2 0 0 1-2.8-2.8l8.5-8.5"/>',
    "filter": '<path d="M3 5h18l-7 8v6l-4-2v-4L3 5Z"/>',
    "list": '<path d="M8 6h13M8 12h13M8 18h13"/><path d="M3.5 6h.01M3.5 12h.01M3.5 18h.01"/>',
    "board": '<rect x="3" y="3" width="7" height="18" rx="1.5"/><rect x="14" y="3" width="7" height="12" rx="1.5"/>',
    "circle-check": '<circle cx="12" cy="12" r="9"/><path d="m8.5 12.5 2.5 2.5 4.5-5"/>',
    "circle-x": '<circle cx="12" cy="12" r="9"/><path d="m9 9 6 6M15 9l-6 6"/>',
    "circle-alert": '<circle cx="12" cy="12" r="9"/><path d="M12 7v6"/><path d="M12 16.5h.01"/>',
    "triangle-alert": '<path d="M10.3 3.9 2.5 17.4A2 2 0 0 0 4.2 20.4h15.6a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0Z"/><path d="M12 9v4"/><path d="M12 17h.01"/>',
    "octagon-alert": '<path d="M8.5 3h7L21 8.5v7L15.5 21h-7L3 15.5v-7L8.5 3Z"/><path d="M12 8v5"/><path d="M12 16.5h.01"/>',
    "shield-check": '<path d="M12 3 5 6v6c0 4.5 3 7.5 7 9 4-1.5 7-4.5 7-9V6l-7-3Z"/><path d="m9 12 2 2 4-4"/>',
    "shield-x": '<path d="M12 3 5 6v6c0 4.5 3 7.5 7 9 4-1.5 7-4.5 7-9V6l-7-3Z"/><path d="m9.5 9.5 5 5M14.5 9.5l-5 5"/>',
    "shield-off": '<path d="M12 3 5 6v6c0 4.5 3 7.5 7 9 4-1.5 7-4.5 7-9V6l-7-3Z"/><path d="M4 4l16 16"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "loader": '<path d="M12 3a9 9 0 1 0 9 9"/>',
    "square": '<rect x="5" y="5" width="14" height="14" rx="2"/>',
    "file-text": '<path d="M6 3h8l4 4v14H6V3Z"/><path d="M14 3v4h4"/><path d="M9 12h6M9 16h6"/>',
    "wrench": '<path d="M14.5 6.5a4.5 4.5 0 0 0-6 6L3 18l3 3 5.5-5.5a4.5 4.5 0 0 0 6-6L14 13l-3-3 3.5-3.5Z"/>',
    "ban": '<circle cx="12" cy="12" r="9"/><path d="m6 6 12 12"/>',
    "pause": '<rect x="6" y="4" width="4" height="16" rx="1"/><rect x="14" y="4" width="4" height="16" rx="1"/>',
    "circle-pause": '<circle cx="12" cy="12" r="9"/><path d="M10 9v6M14 9v6"/>',
    "lock": '<rect x="4" y="10" width="16" height="11" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/>',
    "eye": '<path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7-10-7-10-7Z"/><circle cx="12" cy="12" r="3"/>',
    "copy": '<rect x="9" y="9" width="12" height="12" rx="2"/><path d="M5 15V5a2 2 0 0 1 2-2h10"/>',
    "external": '<path d="M14 4h6v6"/><path d="M20 4 10 14"/><path d="M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5"/>',
    "download": '<path d="M12 3v12"/><path d="m7 10 5 5 5-5"/><path d="M4 20h16"/>',
    "refresh": '<path d="M20 12a8 8 0 0 1-14.9 4"/><path d="M4 12a8 8 0 0 1 14.9-4"/><path d="M19 4v4h-4"/><path d="M5 20v-4h4"/>',
    "send": '<path d="m21 3-9.5 9.5"/><path d="M21 3 14 21l-2.5-8.5L3 10 21 3Z"/>',
    "bot": '<rect x="4" y="8" width="16" height="12" rx="2"/><path d="M12 8V5"/><circle cx="12" cy="4" r="1"/><path d="M9 13h.01M15 13h.01"/><path d="M9 17h6"/>',
    "terminal": '<path d="m5 7 5 5-5 5"/><path d="M12 17h7"/>',
    "code": '<path d="m8 7-5 5 5 5"/><path d="m16 7 5 5-5 5"/><path d="m13.5 4-3 16"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18"/><path d="M12 3a14 14 0 0 1 0 18 14 14 0 0 1 0-18Z"/>',
    "upload": '<path d="M12 16V4"/><path d="m7 9 5-5 5 5"/><path d="M4 20h16"/>',
    "trash": '<path d="M4 7h16"/><path d="M9 7V4h6v3"/><path d="M6 7l1 14h10l1-14"/><path d="M10 11v6M14 11v6"/>',
    "user-plus": '<circle cx="9" cy="8" r="4"/><path d="M2 21c0-4 3-6 7-6s7 2 7 6"/><path d="M19 8v6M22 11h-6"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
    "info": '<circle cx="12" cy="12" r="9"/><path d="M12 11v5"/><path d="M12 8h.01"/>',
    "ellipsis": '<circle cx="5" cy="12" r="1"/><circle cx="12" cy="12" r="1"/><circle cx="19" cy="12" r="1"/>',
    "link": '<path d="M10 14a5 5 0 0 0 7 0l2-2a5 5 0 0 0-7-7l-1 1"/><path d="M14 10a5 5 0 0 0-7 0l-2 2a5 5 0 0 0 7 7l1-1"/>',
    "calendar": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M8 3v4M16 3v4M3 10h18"/>',
    "activity": '<path d="M3 12h4l3-8 4 16 3-8h4"/>',
    "cpu": '<rect x="6" y="6" width="12" height="12" rx="2"/><rect x="9.5" y="9.5" width="5" height="5" rx="1"/><path d="M9 2v4M15 2v4M9 18v4M15 18v4M2 9h4M2 15h4M18 9h4M18 15h4"/>',
    "wallet": '<path d="M3 7a2 2 0 0 1 2-2h13v4"/><path d="M3 7v10a2 2 0 0 0 2 2h15v-5"/><path d="M21 10h-5a2 2 0 0 0 0 4h5v-4Z"/>',
    "zap": '<path d="M13 2 4 14h7l-1 8 9-12h-7l1-8Z"/>',
    "menu": '<path d="M4 6h16M4 12h16M4 18h16"/>',
    "message": '<path d="M21 15a2 2 0 0 1-2 2H8l-4 4V5a2 2 0 0 1 2-2h13a2 2 0 0 1 2 2v10Z"/>',
    "circle": '<circle cx="12" cy="12" r="9"/>',
    "circle-dashed": '<circle cx="12" cy="12" r="9" stroke-dasharray="3 4"/>',
    "trend": '<path d="m3 17 6-6 4 4 8-8"/><path d="M15 7h6v6"/>',
    "flag": '<path d="M5 21V4"/><path d="M5 4h12l-2 4 2 4H5"/>',
    "monitor": '<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4"/>',
    "shield": '<path d="M12 3 5 6v6c0 4.5 3 7.5 7 9 4-1.5 7-4.5 7-9V6l-7-3Z"/>',
    "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4 4-6 8-6s8 2 8 6"/>',
    "webhook": '<path d="M18 16.98h-5.99c-1.1 0-1.95.94-2.48 1.9A4 4 0 0 1 2 17c.01-.7.2-1.4.57-2"/><path d="m6 17 3.13-5.78c.53-.97.1-2.18-.5-3.1a4 4 0 1 1 6.89-4.06"/><path d="m12 6 3.13 5.73C15.66 12.7 16.9 13 18 13a4 4 0 0 1 0 8"/>',
    "scale": '<path d="M12 3v18M7 21h10"/><path d="m5 7 7-2 7 2"/><path d="m5 7-3 7h6L5 7Z"/><path d="m19 7-3 7h6l-3-7Z"/>',
    "users": '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c0-3.5 3-5.5 6.5-5.5s6.5 2 6.5 5.5"/><path d="M16 5a3 3 0 0 1 0 6"/><path d="M18 14.6c2.2.5 3.5 2.2 3.5 5.4"/>',
    "browser": '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9h18"/><path d="M6.5 6.5h.01M9.5 6.5h.01"/>',
    "users-round": '<circle cx="9" cy="8" r="4"/><path d="M2 21c0-4 3-6 7-6s7 2 7 6"/><path d="M17 4.5a4 4 0 0 1 0 7"/><path d="M19 15c2 .8 3 3 3 6"/>',
}

def icon(name, cls="icon"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>'

# ---------- Chips and statuses ----------
def chip(word, kind="neutral", ic=None, solid=False, outline=False):
    cls = f"chip {kind}"
    if solid:
        cls += " solid"
    if outline:
        cls += " outline"
    ic_html = icon(ic, "icon") if ic else ""
    return f'<span class="{cls}">{ic_html}{word}</span>'

STATUS = {
    ("run", "running"): ("Running", "loader", "accent"),
    ("run", "clean"): ("Clean", "circle-check", "success"),
    ("run", "not-clean"): ("Not clean", "octagon-alert", "danger"),
    ("run", "stopped"): ("Stopped", "square", "neutral"),
    ("run", "failed"): ("Failed", "circle-x", "danger"),
    ("finding", "confirmed"): ("Confirmed", "shield-alert", "danger"),
    ("finding", "reported"): ("Reported", "file-text", "neutral"),
    ("finding", "fixed"): ("Fixed", "wrench", "accent"),
    ("finding", "retest-passed"): ("Retest passed", "circle-check", "success"),
    ("finding", "false-positive"): ("False positive", "ban", "neutral"),
    ("finding", "lead"): ("Lead", "radar", "neutral"),
    ("auth", "valid"): ("Valid", "shield-check", "success"),
    ("auth", "expiring"): ("Expiring", "clock", "warn"),
    ("auth", "expired"): ("Expired", "shield-x", "danger"),
    ("login", "verified"): ("Verified", "circle-check", "success"),
    ("login", "pending"): ("Pending", "circle-dashed", "neutral"),
    ("login", "expired"): ("Expired", "clock", "danger"),
    ("agent", "running"): ("Running", "loader", "accent"),
    ("agent", "waiting"): ("Waiting", "pause", "warn"),
    ("agent", "completed"): ("Completed", "circle-check", "success"),
    ("agent", "paused"): ("Paused", "circle-pause", "warn"),
    ("agent", "stopped"): ("Stopped", "square", "neutral"),
    ("retest", "passed"): ("Retest passed", "circle-check", "success"),
    ("retest", "still-present"): ("Still present", "circle-x", "danger"),
    ("retest", "unverified"): ("Unverified", "triangle-alert", "warn"),
    ("report", "ready"): ("Ready", "circle-check", "success"),
    ("report", "draft"): ("Draft", "file-text", "neutral"),
    ("device", "affected"): ("Affected", "triangle-alert", "warn"),
    ("device", "clear"): ("Clear", "circle-check", "success"),
    ("token", "enabled"): ("Enabled", "circle-check", "success"),
    ("webhook", "healthy"): ("Healthy", "circle-check", "success"),
    ("webhook", "failing"): ("Failing", "circle-x", "danger"),
}

def status_chip(family, state, solid=False):
    word, ic, kind = STATUS[(family, state)]
    return f'<span class="chip {kind}{" solid" if solid else ""}" data-status="{family}:{state}">{icon(ic, "icon")}{word}</span>'

SEV_LABEL = {"critical": "Critical", "high": "High", "medium": "Medium", "low": "Low"}

def sev_chip(level, score=None):
    label = SEV_LABEL[level]
    num = f" {score}" if score is not None else ""
    return f'<span class="sev sev-{level}" data-severity="{level}"><span class="sev-dot"></span>{label}{num}</span>'

def select(options, attrs="", cls="select"):
    opts = "".join(f'<option value="{html_escape(v)}"{ " selected" if sel else "" }>{html_escape(l)}</option>' for v, l, sel in options)
    return f'<span class="select-wrap"><select class="{cls}" {attrs}>{opts}</select>{icon("chevron-down")}</span>'

def html_escape(s):
    return (str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;"))

def switch(checked=True, label="", extra=""):
    state = "true" if checked else "false"
    aria = f'aria-label="{html_escape(label)}"' if label else ""
    return f'<button type="button" class="switch" role="switch" aria-checked="{state}" {aria} {extra}></button>'

# ---------- Shell ----------
NAV_PRIMARY = [
    ("home", "Home", "home", "home.html"),
    ("dashboard", "Dashboard", "grid", "dashboard.html"),
    ("assessments", "Assessments", "clipboard", "assessment-wizard.html"),
    ("findings", "Findings", "shield-alert", "findings.html"),
    ("continuous", "Continuous", "git-pr", None),
    ("supply", "Supply Chain", "package", "supply-chain.html"),
    ("containers", "Containers", "server", None),
    ("devices", "Devices", "heart-pulse", None),
]
NAV_ASSETS = [
    ("environments", "Environments & Assets", "layers", None),
    ("repositories", "Repositories", "folder", None),
    ("vendors", "Vendor Network", "handshake", "vendor-network.html"),
    ("discovery", "Discovery", "radar", None),
    ("knowledge", "Knowledge", "book", "knowledge.html"),
    ("integrations", "Integrations", "plug", None),
    ("api", "API", "key", "api-access.html"),
]

def nav_item(item, active):
    key, label, ic, href = item
    if href is None:
        return f'<a class="nav-item" href="#" data-stub>{icon(ic)}<span>{label}</span></a>'
    current = ' aria-current="page"' if key == active else ""
    badge = ""
    if key == "findings":
        badge = '<span class="nav-badge" aria-label="3 open findings">3</span>'
    return f'<a class="nav-item" href="{href}"{current}>{icon(ic)}<span>{label}</span>{badge}</a>'

def sidebar(active):
    primary = "\n".join(nav_item(n, active) for n in NAV_PRIMARY)
    assets = "\n".join(nav_item(n, active) for n in NAV_ASSETS)
    settings_current = ' aria-current="page"' if active == "settings" else ""
    return f'''<aside class="sidebar" id="sidebar" aria-label="Sidebar">
  <button class="workspace" type="button" data-toast="Workspace switcher" aria-haspopup="menu">
    <span class="ws-mark" aria-hidden="true">1A</span>
    <span class="ws-name">Northstar Health</span>
    {icon("chevrons-up-down")}
  </button>
  <button class="find-btn" type="button" data-open-palette aria-label="Find, Command K">
    {icon("search")}<span>Find</span><span class="kbd" aria-hidden="true">⌘K</span>
  </button>
  <nav class="nav" aria-label="Main">
    {primary}
    <div class="nav-sep" role="separator"></div>
    {assets}
  </nav>
  <div class="nav-bottom">
    <a class="nav-item" href="settings.html"{settings_current}>{icon("settings")}<span>Settings</span></a>
    <div class="account">
      <span class="avatar" aria-hidden="true">DR</span>
      <span>
        <span class="acc-name" style="display:block">Dana Reyes</span>
        <span class="acc-mail" style="display:block">dana@northstar.example</span>
      </span>
    </div>
  </div>
</aside>'''

PALETTE = f'''<dialog class="palette" id="palette" aria-labelledby="palette-title">
  <h2 id="palette-title" class="sr-only">Find</h2>
  <div class="palette-input">
    {icon("search")}
    <input type="text" placeholder="Search pages, findings, environments" aria-label="Search">
    <span class="kbd">Esc</span>
  </div>
  <div class="palette-list">
    <div class="palette-group">Actions</div>
    <button class="palette-item" type="button" data-href="assessment-wizard.html">{icon("plus")}<span>New assessment</span><span class="kbd">G N</span></button>
    <button class="palette-item" type="button" data-href="vendor-network.html?dialog=request">{icon("handshake")}<span>Request vendor authorization</span></button>
    <button class="palette-item" type="button" data-href="knowledge.html?dialog=add-knowledge">{icon("book")}<span>Add knowledge</span></button>
    <div class="palette-group">Pages</div>
    <button class="palette-item" type="button" data-href="home.html">{icon("home")}<span>Home</span><span class="kbd">G H</span></button>
    <button class="palette-item" type="button" data-href="dashboard.html">{icon("grid")}<span>Dashboard</span><span class="kbd">G O</span></button>
    <button class="palette-item" type="button" data-href="findings.html">{icon("shield-alert")}<span>Findings</span><span class="kbd">G I</span></button>
    <button class="palette-item" type="button" data-href="vendor-network.html">{icon("handshake")}<span>Vendor Network</span><span class="kbd">G V</span></button>
    <button class="palette-item" type="button" data-href="knowledge.html">{icon("book")}<span>Knowledge</span><span class="kbd">G K</span></button>
    <button class="palette-item" type="button" data-href="api-access.html">{icon("key")}<span>API Access</span><span class="kbd">G Y</span></button>
    <button class="palette-item" type="button" data-href="trust-page.html">{icon("shield-check")}<span>Trust page</span></button>
    <button class="palette-item" type="button" data-href="settings.html">{icon("settings")}<span>Settings</span><span class="kbd">G ,</span></button>
    <div class="palette-group">Environments &amp; assets</div>
    <button class="palette-item" type="button" data-href="live-assessment.html">{icon("globe")}<span>Patient Portal (staging)</span><span class="kbd">FHIR R4</span></button>
    <button class="palette-item" type="button" data-href="finding-detail.html">{icon("globe")}<span>OpenEMR 8.0.0.3 (staging)</span><span class="kbd">FHIR R4</span></button>
    <div class="palette-group">Findings</div>
    <button class="palette-item" type="button" data-href="finding-detail.html">{icon("shield-alert")}<span>F-1038 · Patient B record readable by patient A</span></button>
    <button class="palette-item" type="button" data-href="finding-detail.html">{icon("shield-alert")}<span>F-1041 · Patient A reads Patient C record via $everything</span></button>
  </div>
  <div class="palette-foot"><span><span class="kbd">↑</span><span class="kbd">↓</span> Move</span><span><span class="kbd">↵</span> Open</span><span><span class="kbd">Esc</span> Close</span></div>
</dialog>'''

def shell(active, body, title):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html_escape(title)} · 1Above Security</title>
<link rel="stylesheet" href="styles.css">
</head>
<body>
<a class="skip-link" href="#content">Skip to content</a>
<div class="app">
  <button class="nav-scrim" type="button" data-nav-scrim hidden aria-label="Close navigation"></button>
  {sidebar(active)}
  <div class="main-wrap">
    <header class="mobile-bar">
      <button class="icon-btn" type="button" data-nav-toggle aria-label="Menu" aria-expanded="false" aria-controls="sidebar">{icon("menu", "icon icon-lg")}</button>
      <span class="ws-mark" aria-hidden="true">1A</span>
      <span class="ws-name">Northstar Health</span>
      <span class="avatar" aria-hidden="true">DR</span>
    </header>
    <main class="main" id="content" tabindex="-1">
      <div class="page">
{body}
      </div>
    </main>
  </div>
</div>
{PALETTE}
<div class="toast-region" role="status" aria-live="polite"></div>
<script src="app.js"></script>
</body>
</html>
'''

# ---------- Synthetic data ----------
FINDINGS = [
    dict(id="F-1041", title="Patient A reads Patient C record via $everything", sev="critical", cvss="9.1", cwe="CWE-639", status="confirmed", env="Patient Portal (staging)", env_key="portal", type_key="cwe-639", source="Access Matrix", time="2h ago"),
    dict(id="F-1038", title="Patient B record readable by patient A", sev="high", cvss="7.5", cwe="CWE-639", status="confirmed", env="Patient Portal (staging)", env_key="portal", type_key="cwe-639", source="Access Matrix", time="2h ago"),
    dict(id="F-1035", title="North clinician reads South clinic patient", sev="high", cvss="8.1", cwe="CWE-639", status="confirmed", env="OpenEMR 8.0.0.3 (staging)", env_key="openemr", type_key="cwe-639", source="Access Matrix", time="5h ago"),
    dict(id="F-1029", title="Connected app reads ungranted patient", sev="high", cvss="7.4", cwe="CWE-639", status="reported", env="Patient Portal (staging)", env_key="portal", type_key="cwe-639", source="Access Matrix", time="1d ago"),
    dict(id="F-1024", title="Revoked login still works", sev="medium", cvss="5.9", cwe="CWE-613", status="reported", env="Patient Portal (staging)", env_key="portal", type_key="cwe-613", source="Access Matrix", time="1d ago"),
    dict(id="F-1020", title="List endpoint returns unassigned patients", sev="medium", cvss="5.3", cwe="CWE-639", status="fixed", env="Patient Portal (staging)", env_key="portal", type_key="cwe-639", source="Access Matrix", time="3d ago"),
    dict(id="F-1016", title="FHIR _include leaks other patient", sev="medium", cvss="5.4", cwe="CWE-200", status="fixed", env="HAPI FHIR 8.10 (partition off)", env_key="hapi", type_key="cwe-200", source="Access Matrix", time="4d ago"),
    dict(id="F-1012", title="Portal document download IDOR", sev="medium", cvss="6.1", cwe="CWE-639", status="fixed", env="Patient Portal (staging)", env_key="portal", type_key="cwe-639", source="Access Matrix", time="6d ago"),
    dict(id="F-1009", title="Refresh token keeps write scope", sev="medium", cvss="5.5", cwe="CWE-863", status="retest-passed", env="HAPI FHIR 8.10 (partition on)", env_key="hapi", type_key="cwe-863", source="Continuous", time="8d ago"),
    dict(id="F-1006", title="OpenEMR version disclosed in metadata", sev="low", cvss="3.7", cwe="CWE-200", status="fixed", env="OpenEMR 8.0.0.3 (staging)", env_key="openemr", type_key="cwe-200", source="Continuous", time="10d ago"),
    dict(id="F-1002", title="Session cookie missing SameSite", sev="low", cvss="3.1", cwe="CWE-1275", status="retest-passed", env="Patient Portal (staging)", env_key="portal", type_key="cwe-1275", source="Continuous", time="12d ago"),
    dict(id="F-0998", title="Clinic directory flagged as leak", sev="low", cvss="0.0", cwe="CWE-200", status="false-positive", env="Patient Portal (staging)", env_key="portal", type_key="cwe-200", source="Continuous", time="14d ago"),
]

# ---------- 1. Home ----------
def page_home():
    body = f'''
<div class="home-wrap">
  <div class="home-top">
    <a class="btn btn-primary" href="assessment-wizard.html">{icon("plus")} Start an assessment</a>
  </div>
  <h1 class="home-title">What do you want to verify today?</h1>
  <form class="composer" data-composer>
    <label class="sr-only" for="composer-input">What do you want to verify?</label>
    <textarea id="composer-input" placeholder="Describe the access check or paste an API spec"></textarea>
    <div class="composer-tags" hidden>
      <span class="chip neutral">{icon("paperclip")} portal-openapi.yaml</span>
    </div>
    <div class="composer-foot">
      <button class="composer-attach" type="button" data-attach>{icon("paperclip")} Attach context</button>
      <button class="send-btn" type="submit" aria-label="Send" disabled>{icon("arrow-up")}</button>
    </div>
  </form>
  <section class="getstarted" aria-labelledby="gs-title">
    <div class="gs-head">
      <div class="gs-title-row">
        <h2 class="gs-title" id="gs-title">Get started</h2>
        <span class="gs-count">0 of 5</span>
      </div>
      <div class="gs-progress" role="progressbar" aria-valuemin="0" aria-valuemax="5" aria-valuenow="0" aria-label="Get started progress"><span></span></div>
    </div>
    <div class="gs-row">
      <span class="tile">{icon("globe")}</span>
      <div><div class="gs-name">Add an environment</div><div class="gs-out">Staging portal or FHIR API</div></div>
      <a class="btn btn-sm" href="assessment-wizard.html">Add</a>
    </div>
    <div class="gs-row">
      <span class="tile">{icon("user-plus")}</span>
      <div><div class="gs-name">Add test identities</div><div class="gs-out">Patient, clinician, connected app</div></div>
      <a class="btn btn-sm" href="assessment-wizard.html?step=3">Add</a>
    </div>
    <div class="gs-row">
      <span class="tile">{icon("clipboard")}</span>
      <div><div class="gs-name">Run first assessment</div><div class="gs-out">Access Matrix on staging</div></div>
      <a class="btn btn-sm" href="assessment-wizard.html">Start</a>
    </div>
    <div class="gs-row">
      <span class="tile">{icon("book")}</span>
      <div><div class="gs-name">Add policies &amp; knowledge</div><div class="gs-out">HIPAA mappings, access rules</div></div>
      <a class="btn btn-sm" href="knowledge.html">Add</a>
    </div>
    <div class="gs-row">
      <span class="tile">{icon("users")}</span>
      <div><div class="gs-name">Invite team</div><div class="gs-out">Owner, analyst, viewer</div></div>
      <a class="btn btn-sm" href="settings.html?tab=members">Invite</a>
    </div>
  </section>
</div>'''
    return shell("home", body, "Home")

# ---------- 2. Dashboard ----------
def dashboard_bars(all_vals, det_vals, cont_vals):
    months = ["Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    def chart(vals, label):
        total = sum(sum(v.values()) for v in vals)
        maxv = 4
        cols = ""
        for m, v in zip(months, vals):
            segs = ""
            for sev in ["critical", "high", "medium", "low"]:
                n = v.get(sev, 0)
                if n:
                    h = int(n * 30)
                    segs += f'<div class="chart-seg {sev}" style="height:{h}px" title="{SEV_LABEL[sev]} {n}"></div>'
            t = sum(v.values())
            cols += f'<div class="chart-col"><div class="chart-stack" aria-hidden="true">{segs}</div></div>'
        grid = "".join('<i></i>' for _ in range(4))
        ylabels = "".join(f'<span>{n}</span>' for n in [maxv, 3, 2, 1, 0])
        labels = "".join(f'<span>{m}</span>' for m in months)
        return f'''<div class="chart" role="img" aria-label="{label}: {total} findings from July to December">
  <div class="chart-y" aria-hidden="true">{ylabels}</div>
  <div class="chart-plot">
    <div class="chart-grid" aria-hidden="true">{grid}</div>
    <div class="chart-cols">{cols}</div>
  </div>
</div>
<div class="chart-labels" aria-hidden="true">{labels}</div>'''
    return f'''
<div data-panel-group="chart" data-panel="all" class="tab-panel">{chart(all_vals, "All findings")}</div>
<div data-panel-group="chart" data-panel="deterministic" class="tab-panel" hidden>{chart(det_vals, "Deterministic findings")}</div>
<div data-panel-group="chart" data-panel="continuous" class="tab-panel" hidden>{chart(cont_vals, "Continuous findings")}</div>
<div data-panel-group="chart" data-panel="leads" class="tab-panel" hidden>
  <div class="chart-empty">{icon("radar")}<span>No AI leads in this period</span><a class="btn btn-sm btn-primary" href="assessment-wizard.html">Configure AI discovery</a></div>
</div>'''

def heatmap_html():
    rng = random.Random(42)
    cells = []
    weeks, days = 36, 7
    for w in range(weeks):
        for d in range(days):
            if w >= 35 and d > 2:
                cells.append('<span class="heat-cell blank"></span>')
                continue
            r = rng.random()
            if w >= 31:
                lvl = 4 if r < 0.35 else 3 if r < 0.65 else 2 if r < 0.85 else 1
            elif w in (14, 15, 22, 23, 26):
                lvl = 2 if r < 0.3 else 1 if r < 0.55 else 0
            else:
                lvl = 1 if r < 0.16 else 0
            cls = f" l{lvl}" if lvl else ""
            cells.append(f'<span class="heat-cell{cls}"></span>')
    return f'''<div class="heat-wrap">
  <div class="heat-days" aria-hidden="true"><span>Mon</span><span>Wed</span><span>Fri</span></div>
  <div>
    <div class="heatmap" role="img" aria-label="Assessment activity heatmap, 36 weeks, 64 assessments">{''.join(cells)}</div>
    <div class="heat-months" aria-hidden="true"><span>Apr</span><span>May</span><span>Jun</span><span>Jul</span><span>Aug</span><span>Sep</span><span>Oct</span><span>Nov</span><span>Dec</span></div>
    <div class="heat-foot"><span>64 assessments in 36 weeks</span><span>18 in the last 30 days</span></div>
  </div>
</div>'''

def page_dashboard():
    recent = [
        ("Access Matrix", "Patient Portal (staging)", ("run", "not-clean"), "1h ago", "live-assessment.html"),
        ("Access Matrix", "OpenEMR 8.0.0.3 (staging)", ("run", "not-clean"), "5h ago", "finding-detail.html"),
        ("Access Matrix", "HAPI FHIR 8.10 (partition on)", ("run", "clean"), "1d ago", "finding-detail.html"),
        ("Continuous", "HAPI FHIR 8.10 (partition off)", ("run", "clean"), "2d ago", "finding-detail.html"),
    ]
    recent_rows = "".join(f'''<tr>
      <td><div class="cell-main"><span class="type-ico">{icon("clipboard" if "Matrix" in n else "git-pr")}</span><div><a class="name-link" href="{href}">{n}</a><div class="sub">{e}</div></div></div></td>
      <td>{status_chip(*st)}</td>
      <td class="muted nowrap">{t}</td>
    </tr>''' for n, e, st, t, href in recent)

    watch = [
        ("critical", "CVE-2026-124464 · OpenEMR authorization bypass", "CWE-639 · affects 8.0.0.3", "9.1", "0.84", "CVE · NVD", "22 Dec 09:40 UTC", None),
        ("high", "CVE-2026-124449 · OpenEMR SMART scope escalation", "CWE-863 · affects 8.0.0.3", "8.2", "0.31", "CVE · NVD", "22 Dec 09:40 UTC", None),
        ("high", "ICSA-26-341-01 · Infusion pump gateway firmware", "CWE-306 · firmware 3.4.1", "7.8", "—", "CISA ICS", "22 Dec 08:15 UTC", None),
        ("medium", "HHS OCR · Right-of-access enforcement", "HIPAA Privacy Rule · settlement", "—", "—", "HHS OCR", "22 Dec 07:00 UTC", None),
        ("medium", "CVE-2026-124458 · OpenEMR _include compartment leak", "CWE-200 · affects 8.0.0.3", "6.5", "0.12", "CVE · NVD", "22 Dec 09:40 UTC", None),
        ("medium", "FDA · Infusion pump software correction", "Class II · firmware 2.1.7", "—", "—", "FDA", "21 Dec 18:30 UTC", None),
    ]
    watch_rows = "".join(f'''<tr>
      <td>{sev_chip(sev)}</td>
      <td><div class="adv-title">{title}</div><div class="adv-meta">{meta}</div></td>
      <td class="num num-val">{cvss}</td>
      <td class="num num-val">{epss}</td>
      <td class="src">{src}</td>
      <td class="prov nowrap">{fetched}</td>
    </tr>''' for sev, title, meta, cvss, epss, src, fetched, _ in watch)

    all_vals = [{"low": 1}, {"high": 1, "low": 1}, {"medium": 1}, {"medium": 1, "low": 1}, {"high": 1, "medium": 1}, {"critical": 1, "high": 1, "medium": 2}]
    det_vals = [{"low": 1}, {"high": 1}, {"medium": 1}, {"low": 1}, {"high": 1, "medium": 1}, {"critical": 1, "medium": 1}]
    cont_vals = [{"low": 0}, {"low": 1}, {"low": 0}, {"low": 1}, {"low": 1}, {"medium": 1}]

    body = f'''
<div class="page-head">
  <h1>Good afternoon, Dana</h1>
  <div class="head-actions">
    {select([("30", "Last 30 days", True), ("90", "Last 90 days", False)], attrs='aria-label="Date range"')}
    <a class="btn btn-primary" href="assessment-wizard.html">{icon("plus")} New assessment</a>
  </div>
</div>

<div class="kpis dash-kpis" aria-label="Summary">
  <div class="kpi"><div class="kpi-label">Verification coverage</div><div class="kpi-value">86%</div><div class="kpi-sub">4,120 of 4,800 valid checks</div></div>
  <div class="kpi"><div class="kpi-label">Open findings</div><div class="kpi-value">5</div><div class="kpi-sub">3 confirmed · 2 reported</div></div>
  <div class="kpi"><div class="kpi-label">Findings</div><div class="kpi-value">12</div><div class="kpi-sub">8 deterministic<br>4 continuous</div></div>
  <div class="kpi"><div class="kpi-label">Fix rate</div><div class="kpi-value">50%</div><div class="kpi-sub">2 of 4 fixes verified</div></div>
  <div class="kpi"><div class="kpi-label">Assessments</div><div class="kpi-value">18</div><div class="kpi-sub">16 completed · 2 scheduled</div></div>
  <div class="kpi"><div class="kpi-label">Reports</div><div class="kpi-value">6</div><div class="kpi-sub">4 ready · 2 drafts</div></div>
</div>

<div class="dash-grid">
  <section class="card" aria-labelledby="fot-title">
    <div class="card-head">
      <h2 class="card-title" id="fot-title">Findings Over Time</h2>
      <div class="seg" role="tablist" aria-label="Findings over time filter">
        <button type="button" role="tab" aria-selected="true" data-tab-group="chart" data-tab="all">All</button>
        <button type="button" role="tab" aria-selected="false" data-tab-group="chart" data-tab="deterministic">Deterministic</button>
        <button type="button" role="tab" aria-selected="false" data-tab-group="chart" data-tab="continuous">Continuous</button>
        <button type="button" role="tab" aria-selected="false" data-tab-group="chart" data-tab="leads">AI leads</button>
      </div>
    </div>
    <div class="card-body">{dashboard_bars(all_vals, det_vals, cont_vals)}</div>
  </section>

  <section class="card" aria-labelledby="sev-title">
    <div class="card-head"><h2 class="card-title" id="sev-title">Open by Severity</h2><span class="muted" style="font-size:12px">5 open</span></div>
    <div class="card-body" style="display:flex;flex-direction:column">
      <div class="sev-list">
        <div class="sev-row"><span class="sev-row-label"><span class="sev-dot critical"></span>Critical</span><span class="sev-row-bar"><span class="critical" style="width:33%"></span></span><span class="sev-row-count">1</span></div>
        <div class="sev-row"><span class="sev-row-label"><span class="sev-dot high"></span>High</span><span class="sev-row-bar"><span class="high" style="width:100%"></span></span><span class="sev-row-count">3</span></div>
        <div class="sev-row"><span class="sev-row-label"><span class="sev-dot medium"></span>Medium</span><span class="sev-row-bar"><span class="medium" style="width:33%"></span></span><span class="sev-row-count">1</span></div>
      </div>
      <div class="sev-foot">
        <div class="sev-foot-row"><span>Oldest open</span><span>F-1024 · 1d ago</span></div>
        <div class="sev-foot-row" style="margin-top:6px"><span>Awaiting retest</span><span>4 fixes</span></div>
      </div>
    </div>
  </section>
</div>

<div class="dash-grid">
  <section class="card" aria-labelledby="heat-title">
    <div class="card-head">
      <h2 class="card-title" id="heat-title">Assessment Activity</h2>
      <div class="heat-legend" aria-hidden="true"><span>Less</span><span class="heat-cell"></span><span class="heat-cell l1"></span><span class="heat-cell l2"></span><span class="heat-cell l3"></span><span class="heat-cell l4"></span><span>More</span></div>
    </div>
    <div class="card-body">{heatmap_html()}</div>
  </section>

  <section class="card" aria-labelledby="recent-title">
    <div class="card-head"><h2 class="card-title" id="recent-title">Recent Assessments</h2><a class="more" href="assessment-wizard.html">View all {icon("arrow-right", "icon icon-sm")}</a></div>
    <div class="card-body flush">
      <table class="table table-card">
        <caption class="sr-only">Recent assessments</caption>
        <thead><tr><th scope="col">Assessment</th><th scope="col">Status</th><th scope="col">Started</th></tr></thead>
        <tbody>{recent_rows}</tbody>
      </table>
    </div>
  </section>
</div>

<section class="card" aria-labelledby="watch-title">
  <div class="card-head">
    <h2 class="card-title" id="watch-title">{icon("radar")} Healthcare Watch</h2>
    <span class="muted" style="font-size:12px">HHS OCR · FDA · CISA ICS · CVE · fetched 09:40 UTC</span>
  </div>
  <div class="card-body flush table-scroll">
    <table class="table watch-table">
      <caption class="sr-only">Healthcare advisories with provenance</caption>
      <thead><tr><th scope="col">Severity</th><th scope="col">Advisory</th><th scope="col" class="num">CVSS</th><th scope="col" class="num">EPSS</th><th scope="col">Source</th><th scope="col">Fetched</th></tr></thead>
      <tbody>{watch_rows}</tbody>
    </table>
  </div>
</section>'''
    return shell("dashboard", body, "Dashboard")

# ---------- 3. Assessment wizard ----------
def page_wizard():
    types = [
        ("access", "Access Matrix", "clipboard", "Patient, clinic, app access", "Five-step confirmed · Schedules", True),
        ("fhir", "FHIR & SMART", "heart-pulse", "Scopes, PKCE, TLS, Inferno", "Honest incomplete · Test users", False),
        ("source", "Source Review", "code", "Code flaws to leads", "Proposed fix PR · Repo upload", False),
        ("vendor", "Vendor Assessment", "handshake", "Third-party domains", "Vendor consent · Confidential", False),
        ("continuous", "Continuous", "git-pr", "Diff-scoped checks", "Baseline compare · Severity gate", False),
        ("device", "Device / Protocol", "monitor", "DICOM, HL7 v2 (MLLP)", "Firmware CVE · CISA ICS", False),
    ]
    cards = ""
    for key, name, ic, meta, feat, checked in types:
        cards += f'''<label class="type-card">
  <input type="radio" name="assess-type" value="{key}"{" checked" if checked else ""}>
  <span class="type-ico">{icon(ic)}</span>
  <span class="type-body">
    <span class="type-name" style="display:block">{name}</span>
    <span class="type-meta" style="display:block">{meta}</span>
    <span class="type-feat" style="display:block">{feat}</span>
  </span>
  <span class="type-radio" aria-hidden="true"></span>
</label>'''

    body = f'''
<div class="page-head">
  <h1>New assessment</h1>
  <div class="head-actions">
    <button class="btn btn-ghost" type="button" data-toast="Egress IPs 203.0.113.10 · 203.0.113.11">{icon("info")} Static IPs</button>
  </div>
</div>

<div class="type-grid" role="radiogroup" aria-label="Assessment type">
{cards}
</div>

<div class="wizard" data-wizard>
  <div class="wizard-main">
    <div class="wiz-panel" data-step-panel="1">
      <h2 class="wiz-step-title">Targets</h2>
      <div class="pick-list" style="border-top:0;margin-top:0">
        <div class="pick-row">
          <input type="checkbox" id="tgt-portal" checked aria-label="Patient Portal (staging)">
          <span class="tile">{icon("globe")}</span>
          <div><div class="pick-name"><label for="tgt-portal">Patient Portal (staging)</label></div><div class="pick-url">portal.northstar.example · FHIR R4</div></div>
          <div class="pick-right">{status_chip("auth", "valid")}</div>
        </div>
        <div class="pick-row">
          <input type="checkbox" id="tgt-openemr" aria-label="OpenEMR 8.0.0.3 (staging)">
          <span class="tile">{icon("globe")}</span>
          <div><div class="pick-name"><label for="tgt-openemr">OpenEMR 8.0.0.3 (staging)</label></div><div class="pick-url">openemr.northstar.example · FHIR R4</div></div>
          <div class="pick-right">{status_chip("auth", "valid")}</div>
        </div>
        <div class="pick-row">
          <input type="checkbox" id="tgt-hapi" aria-label="HAPI FHIR 8.10 (partition on)">
          <span class="tile">{icon("globe")}</span>
          <div><div class="pick-name"><label for="tgt-hapi">HAPI FHIR 8.10 (partition on)</label></div><div class="pick-url">hapi.northstar.example · FHIR R4</div></div>
          <div class="pick-right">{status_chip("auth", "expiring")}</div>
        </div>
      </div>
      <div style="margin-top:10px"><button class="btn" type="button" data-dialog-open="dlg-env">{icon("plus")} Add environment</button></div>
      <div class="wrow" style="margin-top:18px">
        <div class="wrow-left">{icon("shield")}<div><div class="wrow-title">Scope this assessment <span class="opt">Optional</span></div><div class="wrow-desc">Choose paths and identities in scope.</div></div></div>
        {switch(False, "Scope this assessment")}
      </div>
      <div class="wrow">
        <div class="wrow-left">{icon("activity")}<div><div class="wrow-title">Request rate limit <span class="opt">Optional</span></div><div class="wrow-desc">Cap requests per second to the target.</div></div></div>
        {switch(False, "Request rate limit")}
      </div>
    </div>

    <div class="wiz-panel" data-step-panel="2" hidden>
      <h2 class="wiz-step-title">Environment &amp; source</h2>
      <div class="auth-card">
        <div class="auth-head"><span class="auth-id">{icon("globe")} Patient Portal (staging)</span>{chip("FHIR R4", "neutral")}</div>
        <dl class="kv compact">
          <dt>Base URL</dt><dd class="mono">https://portal.northstar.example/fhir</dd>
          <dt>Pack</dt><dd class="mono">packs/portal-staging</dd>
          <dt>Discovery</dt><dd>CapabilityStatement · SMART config · OpenAPI</dd>
        </dl>
      </div>
      <div class="wrow" style="margin-top:16px;border-top:0">
        <div class="wrow-left">{icon("file-text")}<div><div class="wrow-title">Source upload</div><div class="wrow-desc">Required for Source Review only.</div></div></div>
        <button class="btn btn-sm" type="button" data-toast="Source upload is off for Access Matrix">{icon("upload")} Upload</button>
      </div>
      <div class="wrow">
        <div class="wrow-left">{icon("lock")}<div><div class="wrow-title">Signed authorization</div><div class="wrow-desc">AUTH-2026-0142 · Dana Reyes · expires 31 Dec 2026</div></div></div>
        {status_chip("auth", "valid")}
      </div>
    </div>

    <div class="wiz-panel" data-step-panel="3" hidden>
      <h2 class="wiz-step-title">Context</h2>
      <div class="pick-list" style="border-top:0;margin-top:0">
        <div class="pick-row"><span class="tile">{icon("user")}</span><div><div class="pick-name">patient_a</div><div class="pick-url">patient · North clinic · password + TOTP</div></div><div class="pick-right">{status_chip("login", "verified")}</div></div>
        <div class="pick-row"><span class="tile">{icon("user")}</span><div><div class="pick-name">patient_b</div><div class="pick-url">patient · North clinic · password + TOTP</div></div><div class="pick-right">{status_chip("login", "verified")}</div></div>
        <div class="pick-row"><span class="tile">{icon("user")}</span><div><div class="pick-name">patient_c</div><div class="pick-url">patient · South clinic · password + TOTP</div></div><div class="pick-right">{status_chip("login", "verified")}</div></div>
        <div class="pick-row"><span class="tile">{icon("user")}</span><div><div class="pick-name">clinician_north</div><div class="pick-url">clinician · North clinic · SAML</div></div><div class="pick-right">{status_chip("login", "verified")}</div></div>
        <div class="pick-row"><span class="tile">{icon("key")}</span><div><div class="pick-name">app_a</div><div class="pick-url">connected app · on behalf of patient_a</div></div><div class="pick-right">{status_chip("login", "verified")}</div></div>
        <div class="pick-row"><span class="tile">{icon("user")}</span><div><div class="pick-name">revoked</div><div class="pick-url">patient · North clinic · revoked by pack step</div></div><div class="pick-right">{status_chip("login", "verified")}</div></div>
      </div>
      <div style="margin-top:10px;display:flex;gap:8px;flex-wrap:wrap">
        <button class="btn btn-sm" type="button" data-toast="Test identity form">{icon("plus")} Add identity</button>
        <button class="btn btn-sm" type="button" data-toast="Login recheck passed">Recheck logins</button>
      </div>
      <div class="wrow" style="margin-top:16px">
        <div class="wrow-left">{icon("book")}<div><div class="wrow-title">Policies &amp; knowledge</div><div class="wrow-desc">North clinic access rules · Patient compartment policy · Accepted risks Q4</div></div></div>
        <span class="chip neutral">3 attached</span>
      </div>
      <div class="wrow">
        <div class="wrow-left">{icon("refresh")}<div><div class="wrow-title">Retest known findings</div><div class="wrow-desc">Replays 4 fixed findings after the run.</div></div></div>
        {switch(True, "Retest known findings")}
      </div>
      <div class="wrow" style="align-items:center">
        <div class="wrow-left">{icon("bot")}<div><div class="wrow-title">Set up with your AI agent</div><div class="wrow-desc">Agent configures a draft. You review and launch.</div></div></div>
        <button class="mcp-pill" type="button" data-copy-prompt>{icon("copy")} Copy MCP prompt</button>
      </div>
    </div>

    <div class="wiz-panel" data-step-panel="4" hidden>
      <h2 class="wiz-step-title">Review &amp; launch</h2>
      <div class="auth-card">
        <div class="auth-head">
          <span class="auth-id">{icon("shield-check")} Signed authorization · AUTH-2026-0142</span>
          <span style="display:flex;gap:6px;flex-wrap:wrap">{status_chip("auth", "valid")}{chip("Signature verified", "success", "circle-check")}</span>
        </div>
        <div class="auth-facts">
          <div class="auth-fact"><div class="af-label">Signer</div><div class="af-val">Dana Reyes · Security Lead</div></div>
          <div class="auth-fact"><div class="af-label">Asset</div><div class="af-val">Patient Portal (staging)</div></div>
          <div class="auth-fact"><div class="af-label">Target</div><div class="af-val mono">https://portal.northstar.example/fhir</div></div>
          <div class="auth-fact"><div class="af-label">Scope</div><div class="af-val mono">/fhir/Patient/* · /fhir/Observation/*</div></div>
          <div class="auth-fact"><div class="af-label">Expires</div><div class="af-val">31 Dec 2026 23:59 UTC</div></div>
          <div class="auth-fact"><div class="af-label">Key</div><div class="af-val mono">ed25519:9f2c…a81d</div></div>
        </div>
      </div>
      <div class="wrow" style="margin-top:14px">
        <div class="wrow-left">{icon("clipboard")}<div><div class="wrow-title">Access Matrix checks</div><div class="wrow-desc">6 identities · 12 records · 384 checks · 4 retests</div></div></div>
        <span class="chip neutral">42 checks</span>
      </div>
      <div class="wrow">
        <div class="wrow-left">{icon("clock")}<div><div class="wrow-title">Limits</div><div class="wrow-desc">45 minutes · $1.50 model budget · AI discovery optional</div></div></div>
        <span class="chip neutral">On plan</span>
      </div>
      <p class="hint" style="margin-top:12px">Not a legal opinion. Not a HIPAA certification.</p>
    </div>

    <div class="wiz-foot">
      <button class="btn btn-ghost" type="button" data-wizard-back disabled>{icon("chevron-left")} Back</button>
      <div style="display:flex;gap:8px;align-items:center">
        <button class="btn" type="button" data-wizard-next>Continue {icon("chevron-right")}</button>
        <a class="btn btn-primary" href="live-assessment.html" data-wizard-launch hidden>Start assessment</a>
      </div>
    </div>
  </div>

  <nav class="step-rail" aria-label="Assessment steps">
    <button class="step-btn" type="button" data-step="1" aria-current="step"><span class="step-num">1</span><span class="step-label">Targets</span></button>
    <button class="step-btn" type="button" data-step="2"><span class="step-num">2</span><span class="step-label">Environment / Source</span></button>
    <button class="step-btn" type="button" data-step="3"><span class="step-num">3</span><span class="step-label">Context</span></button>
    <button class="step-btn" type="button" data-step="4"><span class="step-num">4</span><span class="step-label">Review &amp; Launch</span></button>
  </nav>
</div>

<dialog class="dialog" id="dlg-env" aria-labelledby="dlg-env-title">
  <div class="dialog-head"><h2 id="dlg-env-title">Add environment</h2><button class="icon-btn" type="button" data-dialog-close aria-label="Close">{icon("x")}</button></div>
  <form data-demo-form="Environment added">
    <div class="dialog-body">
      <div class="field"><label class="label" for="env-name">Name</label><input class="input" id="env-name" placeholder="Clinic portal staging"></div>
      <div class="grid-2">
        <div class="field"><label class="label" for="env-kind">Kind</label><span class="select-wrap full"><select class="select" id="env-kind"><option>FHIR R4</option><option>OpenAPI</option><option>Portal</option><option>Device</option></select>{icon("chevron-down")}</span></div>
        <div class="field"><label class="label" for="env-url">Base URL</label><input class="input" id="env-url" placeholder="https://"></div>
      </div>
      <div class="field"><label class="label" for="env-scope">Scope</label><input class="input" id="env-scope" placeholder="/fhir/Patient/*"></div>
      <div class="field"><label class="label" for="env-ids">Test identities</label><input class="input" id="env-ids" placeholder="patient_a, patient_b, clinician_north"></div>
    </div>
    <div class="dialog-foot"><button class="btn" type="button" data-dialog-close>Cancel</button><button class="btn btn-primary" type="submit">Add environment</button></div>
  </form>
</dialog>'''
    return shell("assessments", body, "New assessment")

# ---------- 4. Live assessment ----------
def page_live():
    body = f'''
<a class="back" href="dashboard.html">{icon("arrow-left")} Assessments</a>
<div class="page-head">
  <div>
    <h1>Access Matrix · Patient Portal (staging)</h1>
    <div class="head-meta">
      {status_chip("run", "running")}
      <span>Started 09:12 UTC · 14 min</span>
      <span>Budget $0.62 of $1.50</span>
      <span class="mono">run_8f2a1c</span>
    </div>
  </div>
  <div class="head-actions">
    <span class="chip neutral" title="Live updates off · polling every 5 seconds">{icon("refresh")} Live updates off · Polling 5s</span>
    <button class="btn" type="button" data-toast="Steer box focused">{icon("message")} Steer</button>
    <button class="btn btn-danger" type="button" data-dialog-open="dlg-stop">{icon("square")} Stop run</button>
    <button class="btn btn-ghost" type="button" data-dialog-open="dlg-kill">Kill run</button>
  </div>
</div>

<div class="approval" role="alert">
  <span class="appr-ico">{icon("pause")}</span>
  <div class="appr-text">
    <div class="appr-title">Approval needed · confirm-runner</div>
    <div class="appr-fact">Replay 6 checks in a fresh environment · 24 requests to <span class="mono">portal.northstar.example</span> · <span class="deadline">expires in 4:32</span></div>
  </div>
  <div class="appr-controls">
    <label class="sr-only" for="appr-note">Note</label>
    <input class="input" id="appr-note" placeholder="Note (optional)">
    <button class="btn btn-danger btn-sm" type="button" data-approval="deny">Deny</button>
    <button class="btn btn-primary btn-sm" type="button" data-approval="approve">Approve</button>
  </div>
</div>

<h2 class="section-head" style="margin:0 0 8px"><span>Run map</span></h2>
<div class="stage-strip" aria-label="Assessment stages">
  <div class="stage done"><span class="stage-node">{icon("check")}</span><span class="stage-label">Targets</span><span class="stage-state">Done</span></div>
  <div class="stage done"><span class="stage-node">{icon("check")}</span><span class="stage-label">Authorization</span><span class="stage-state">Done</span></div>
  <div class="stage active"><span class="stage-node">{icon("loader")}</span><span class="stage-label">Matrix</span><span class="stage-state">Running</span></div>
  <div class="stage"><span class="stage-node">{icon("shield-alert")}</span><span class="stage-label">Confirm</span><span class="stage-state">Waiting</span></div>
  <div class="stage"><span class="stage-node">{icon("file-text")}</span><span class="stage-label">Report</span><span class="stage-state">Queued</span></div>
</div>

<div class="agent-grid">
  <div class="agent-card">
    <div class="agent-top"><span class="tile">{icon("cpu")}</span><div><div class="agent-name">matrix-runner</div><div class="agent-role">Deterministic matrix</div></div>{status_chip("agent", "running")}</div>
    <div class="agent-task">patient_a → patient_b reads · 240 of 384 checks</div>
    <div class="agent-progress"><div class="meter accent"><span style="width:62%"></span></div><div class="ap-row"><span>62%</span><span>18 tool calls</span></div></div>
  </div>
  <div class="agent-card">
    <div class="agent-top"><span class="tile">{icon("bot")}</span><div><div class="agent-name">ai-discovery</div><div class="agent-role">Optional discovery</div></div>{status_chip("agent", "paused")}</div>
    <div class="agent-task">Budget reached · $0.50 of $0.50</div>
    <div class="agent-progress"><div class="ap-row"><span>0 leads confirmed</span><span>Paused</span></div></div>
  </div>
  <div class="agent-card">
    <div class="agent-top"><span class="tile">{icon("shield-check")}</span><div><div class="agent-name">confirm-runner</div><div class="agent-role">Five-step replay</div></div>{status_chip("agent", "waiting")}</div>
    <div class="agent-task">Fresh replay · 1 approval pending</div>
    <div class="agent-progress"><div class="ap-row"><span>2 confirmed</span><span>1 waiting</span></div></div>
  </div>
</div>

<div class="live-grid">
  <section class="card transcript" aria-labelledby="tr-title">
    <div class="card-head"><h2 class="card-title" id="tr-title">Transcript</h2><span class="muted" style="font-size:12px">4 events</span></div>
    <div data-transcript aria-live="polite">
      <div class="t-entry">
        <span class="t-avatar">{icon("bot")}</span>
        <div class="t-main">
          <div class="t-head"><span class="t-agent">matrix-runner</span><span class="t-time">09:24:10 UTC</span></div>
          <div class="tool-card">
            <div class="tool-head">{icon("terminal", "icon icon-sm")} http.request <span class="chip success">{icon("circle-check")}Completed</span></div>
            <div class="tool-line"><span class="method">GET</span><span class="mono">/fhir/Patient/patient_b</span><span class="code-ok">200</span><span class="muted">as</span><span class="mono">patient_a</span></div>
            <div class="tool-line">Marker <mark>MRK-B-7f3a</mark> in 4 fields · policy forbids patient_a → patient_b</div>
          </div>
        </div>
      </div>
      <div class="t-entry">
        <span class="t-avatar">{icon("shield-check")}</span>
        <div class="t-main">
          <div class="t-head"><span class="t-agent">confirm-runner</span><span class="t-time">09:24:18 UTC</span></div>
          <p class="t-text">Waiting for approval · fresh replay of 6 checks</p>
        </div>
      </div>
      <div class="t-entry">
        <span class="t-avatar">{icon("cpu")}</span>
        <div class="t-main">
          <div class="t-head"><span class="t-agent">matrix-runner</span><span class="t-time">09:24:02 UTC</span></div>
          <div class="tool-card">
            <div class="tool-head">{icon("terminal", "icon icon-sm")} matrix.run <span class="chip accent">{icon("loader")}Running</span></div>
            <div class="tool-line"><span class="mono">patient_a → patient_b</span><span class="muted">·</span><span class="mono">patient_c</span></div>
            <div class="tool-line muted">240 of 384 checks complete · 2 flaws · 0 invalid</div>
          </div>
        </div>
      </div>
      <div class="t-entry">
        <span class="t-avatar">{icon("browser")}</span>
        <div class="t-main">
          <div class="t-head"><span class="t-agent">ai-discovery</span><span class="t-time">09:21:44 UTC</span></div>
          <p class="t-text">Paused · budget reached ($0.50 of $0.50)</p>
        </div>
      </div>
    </div>
    <form class="steer-form" data-steer-form>
      <label class="sr-only" for="steer-input">Message the running agent</label>
      <input class="input" id="steer-input" placeholder="Message the running agent">
      <button class="btn btn-sm" type="submit">{icon("send")} Send</button>
    </form>
  </section>

  <div class="side-stack">
    <section class="card" aria-labelledby="fact-title">
      <div class="card-head"><h2 class="card-title" id="fact-title">Run facts</h2>{status_chip("auth", "valid")}</div>
      <div class="card-body">
        <dl class="kv compact">
          <dt>Environment</dt><dd>Patient Portal (staging)</dd>
          <dt>Authorization</dt><dd class="mono">AUTH-2026-0142</dd>
          <dt>Type</dt><dd>Access Matrix</dd>
          <dt>Engine</dt><dd>Deterministic matrix + optional AI</dd>
          <dt>Elapsed</dt><dd>14 min 22 s</dd>
          <dt>Checks</dt><dd>240 of 384 complete</dd>
        </dl>
      </div>
    </section>

    <section class="card" aria-labelledby="budget-title">
      <div class="card-head"><h2 class="card-title" id="budget-title">Budget</h2>{status_chip("agent", "paused")}</div>
      <div class="card-body">
        <div style="display:flex;justify-content:space-between;align-items:baseline;margin-bottom:7px"><span style="font-size:13px;font-weight:600">$0.62 of $1.50</span><span class="muted" style="font-size:12px">AI discovery cap $0.50</span></div>
        <div class="meter" aria-label="Budget used 41 percent"><span style="width:41%"></span></div>
        <div style="display:flex;gap:8px;margin-top:12px"><button class="btn btn-sm" type="button" data-toast="Budget extended to $2.50">Extend budget</button><button class="btn btn-sm btn-danger" type="button" data-dialog-open="dlg-stop">Stop run</button></div>
      </div>
    </section>

    <section class="card" aria-labelledby="conf-title">
      <div class="card-head"><h2 class="card-title" id="conf-title">Confirmed findings</h2><a class="more" href="findings.html">View all {icon("arrow-right", "icon icon-sm")}</a></div>
      <div class="mini-list">
        <div class="mini-item">{sev_chip("critical")}<div><a class="mi-title" href="finding-detail.html">Patient A reads Patient C record via $everything</a><div class="mi-meta">F-1041 · CWE-639 · 2h ago</div></div></div>
        <div class="mini-item">{sev_chip("high")}<div><a class="mi-title" href="finding-detail.html">Patient B record readable by patient A</a><div class="mi-meta">F-1038 · CWE-639 · 2h ago</div></div></div>
      </div>
    </section>
  </div>
</div>

<dialog class="dialog" id="dlg-stop" role="alertdialog" aria-labelledby="dlg-stop-title">
  <div class="dialog-head"><h2 id="dlg-stop-title">Stop run?</h2><button class="icon-btn" type="button" data-dialog-close aria-label="Close">{icon("x")}</button></div>
  <div class="dialog-body"><p class="muted" style="font-size:13px">run_8f2a1c stops after the current request. Confirmed findings stay saved.</p></div>
  <div class="dialog-foot"><button class="btn" type="button" data-dialog-close>Cancel</button><button class="btn btn-danger" type="button" data-dialog-close data-toast="Run stopped">Stop run</button></div>
</dialog>
<dialog class="dialog" id="dlg-kill" role="alertdialog" aria-labelledby="dlg-kill-title">
  <div class="dialog-head"><h2 id="dlg-kill-title">Kill run?</h2><button class="icon-btn" type="button" data-dialog-close aria-label="Close">{icon("x")}</button></div>
  <div class="dialog-body"><p class="muted" style="font-size:13px">Destroy the scan sandbox and stop all agents now.</p></div>
  <div class="dialog-foot"><button class="btn" type="button" data-dialog-close>Cancel</button><button class="btn btn-danger" type="button" data-dialog-close data-toast="Run killed">Kill run</button></div>
</dialog>'''
    return shell("assessments", body, "Live assessment")

# ---------- 5a. Findings list ----------
def page_findings():
    rows = ""
    for f in FINDINGS:
        status_attr = f["status"]
        text_attr = html_escape((f["id"] + " " + f["title"] + " " + f["cwe"] + " " + f["env"] + " " + f["source"]).lower())
        rows += f'''<tr data-fstatus="{status_attr}" data-severity="{f["sev"]}" data-type="{f["type_key"]}" data-env="{f["env_key"]}" data-text="{text_attr}">
  <td class="col-check"><input type="checkbox" class="row-check" aria-label="Select {html_escape(f["title"])}"></td>
  <td class="col-sev">{sev_chip(f["sev"])}</td>
  <td class="col-title"><a class="name-link" href="finding-detail.html">{html_escape(f["title"])}</a><div class="sub">{html_escape(f["id"])} · {html_escape(f["env"])} · {f["source"]}</div></td>
  <td class="col-cwe mono">{f["cwe"]}</td>
  <td class="col-cvss num num-val">{f["cvss"]}</td>
  <td class="col-status">{status_chip("finding", f["status"])}</td>
  <td class="col-date muted nowrap">{f["time"]}</td>
</tr>'''

    cols = [("confirmed", "Confirmed"), ("reported", "Reported"), ("fixed", "Fixed"), ("retest-passed", "Retest passed")]
    board_cols = ""
    for st, label in cols:
        items = [f for f in FINDINGS if f["status"] == st]
        cards = "".join(f'''<div class="board-card">
  {sev_chip(f["sev"])}
  <a class="bc-title" href="finding-detail.html">{html_escape(f["title"])}</a>
  <div class="bc-meta"><span class="mono">{f["cwe"]}</span><span>CVSS {f["cvss"]}</span><span>{f["time"]}</span></div>
</div>''' for f in items)
        board_cols += f'<section class="board-col" aria-label="{label}"><div class="board-col-head"><span>{label}</span><span class="count">{len(items)}</span></div>{cards}</section>'

    body = f'''
<div class="page-head">
  <h1>Findings</h1>
  <div class="head-actions">
    <button class="btn btn-ghost" type="button" data-toast="4 leads are kept out of reports">{icon("radar")} Leads <span class="muted" style="font-weight:400">4</span></button>
    <a class="btn btn-primary" href="assessment-wizard.html">{icon("plus")} New assessment</a>
  </div>
</div>

<div class="sev-sum" aria-label="All findings by severity">
  <div class="sev-sum-item"><span class="sev-sum-label"><span class="sev-dot critical"></span>Critical</span><span class="sev-sum-count">1</span></div>
  <div class="sev-sum-item"><span class="sev-sum-label"><span class="sev-dot high"></span>High</span><span class="sev-sum-count">3</span></div>
  <div class="sev-sum-item"><span class="sev-sum-label"><span class="sev-dot medium"></span>Medium</span><span class="sev-sum-count">5</span></div>
  <div class="sev-sum-item"><span class="sev-sum-label"><span class="sev-dot low"></span>Low</span><span class="sev-sum-count">3</span></div>
</div>

<div data-findings>
  <div class="tabs" role="tablist" aria-label="Status">
    <button class="tab" type="button" role="tab" aria-selected="true" data-fstatus-filter="all">All <span class="count">12</span></button>
    <button class="tab" type="button" role="tab" aria-selected="false" data-fstatus-filter="confirmed">Confirmed <span class="count">3</span></button>
    <button class="tab" type="button" role="tab" aria-selected="false" data-fstatus-filter="reported">Reported <span class="count">2</span></button>
    <button class="tab" type="button" role="tab" aria-selected="false" data-fstatus-filter="fixed">Fixed <span class="count">4</span></button>
    <button class="tab" type="button" role="tab" aria-selected="false" data-fstatus-filter="retest-passed">Retest passed <span class="count">2</span></button>
    <button class="tab" type="button" role="tab" aria-selected="false" data-fstatus-filter="false-positive">False positive <span class="count">1</span></button>
  </div>

  <div class="toolbar" data-findings-toolbar>
    <div class="search">
      {icon("search")}
      <label class="sr-only" for="findings-search">Search findings</label>
      <input class="input" id="findings-search" type="search" placeholder="Search findings" data-findings-search>
      <span class="kbd" aria-hidden="true">/</span>
    </div>
    {select([("", "Severity", True), ("critical", "Critical", False), ("high", "High", False), ("medium", "Medium", False), ("low", "Low", False)], attrs='aria-label="Severity" data-filter-severity')}
    {select([("", "CWE", True), ("cwe-639", "CWE-639", False), ("cwe-200", "CWE-200", False), ("cwe-613", "CWE-613", False), ("cwe-863", "CWE-863", False), ("cwe-1275", "CWE-1275", False)], attrs='aria-label="CWE" data-filter-type')}
    {select([("", "Environment", True), ("portal", "Patient Portal", False), ("openemr", "OpenEMR", False), ("hapi", "HAPI FHIR", False)], attrs='aria-label="Environment" data-filter-env')}
    <span class="spacer"></span>
    <div class="seg" role="tablist" aria-label="View">
      <button type="button" role="tab" aria-selected="true" data-tab-group="fview" data-tab="list">{icon("list")} List</button>
      <button type="button" role="tab" aria-selected="false" data-tab-group="fview" data-tab="board">{icon("board")} Board</button>
    </div>
  </div>

  <div class="bulk-bar" data-findings-bulk hidden>
    <span><span data-bulk-count>0</span> selected</span>
    <button class="btn btn-sm" type="button" data-bulk-action="Marked reported">Mark reported</button>
    <button class="btn btn-sm" type="button" data-bulk-action="Retest queued">Retest selected</button>
    <span class="spacer"></span>
    <button class="btn btn-sm btn-ghost" type="button" data-bulk-clear>Clear</button>
  </div>

  <div data-panel-group="fview" data-panel="list" class="tab-panel">
    <div class="table-wrap table-scroll">
      <table class="table responsive">
        <caption class="sr-only">Findings, sorted by severity</caption>
        <thead>
          <tr>
            <th class="col-check" scope="col"><input type="checkbox" data-check-all aria-label="Select all findings"></th>
            <th scope="col">Severity</th>
            <th scope="col">Finding</th>
            <th scope="col">CWE</th>
            <th scope="col" class="num">CVSS</th>
            <th scope="col">Status</th>
            <th scope="col">Discovered</th>
          </tr>
        </thead>
        <tbody>
{rows}
          <tr class="empty-row" hidden><td colspan="7"><div class="empty">{icon("search")}<span>No matches</span><button class="btn btn-sm" type="button" data-clear-filters>Clear filters</button></div></td></tr>
        </tbody>
      </table>
    </div>
  </div>

  <div data-panel-group="fview" data-panel="board" class="tab-panel" hidden>
    <div class="board">{board_cols}</div>
  </div>
</div>'''
    return shell("findings", body, "Findings")

# ---------- 5b. Finding detail ----------
def page_finding_detail():
    steps = [
        ("Owner reads record", "<span class='mono'>patient_b</span> · GET <span class='mono'>/fhir/Patient/patient_b</span> → 200 · marker <span class='mono'>MRK-B-7f3a</span> in 4 fields"),
        ("Other identity reads record", "<span class='mono'>patient_a</span> · GET <span class='mono'>/fhir/Patient/patient_b</span> → 200 · marker <span class='mono'>MRK-B-7f3a</span> in 4 fields"),
        ("Policy forbids read", "Rule <span class='mono'>patient may_read own</span> · record owned by <span class='mono'>patient_b</span>"),
        ("Other allowed read", "<span class='mono'>patient_a</span> · GET <span class='mono'>/fhir/Patient/patient_a</span> → 200 · marker <span class='mono'>MRK-A-4c1e</span>"),
        ("Fresh replay", "Fresh environment at 09:26 UTC · steps 1–4 repeated · same result"),
    ]
    steps_html = "".join(f'''<li class="step">
  <span class="step-n">{i}</span>
  <div><div class="step-title">{title}</div><div class="step-detail">{detail}</div></div>
  <span class="chip success">{icon("check")}Pass</span>
</li>''' for i, (title, detail) in enumerate(steps, 1))

    response = '''HTTP/1.1 200 OK
Content-Type: application/fhir+json

{
  "resourceType": "Patient",
  "id": "patient_b",
  "name": "Jordan Blake <mark>MRK-B-7f3a</mark>",
  "note": "Synthetic record <mark>MRK-B-7f3a</mark>",
  "diagnosis": "Synthetic dx <mark>MRK-B-7f3a</mark>"
}'''
    request = '''GET /fhir/Patient/patient_b HTTP/1.1
Host: portal.northstar.example
Authorization: Bearer ••••••••
Accept: application/fhir+json'''

    body = f'''
<a class="back" href="findings.html">{icon("arrow-left")} Findings</a>
<div class="page-head d-head">
  <div>
    <h1>Patient B record readable by patient A</h1>
    <div class="head-meta">
      <span class="chip danger solid" data-status="finding:confirmed">{icon("shield-alert")} Confirmed</span>
      {sev_chip("high", "7.5")}
      <span class="chip neutral">CWE-639</span>
      <span class="chip neutral">{icon("shield-check")} HIPAA 164.312(a)(1)</span>
      <span class="mono muted">F-1038</span>
    </div>
  </div>
  <div class="head-actions">
    <button class="btn" type="button" data-toast="Retest queued">{icon("refresh")} Retest</button>
    <button class="btn btn-primary" type="button" data-toast="Report RPT-2026-018 updated">{icon("file-text")} Report</button>
  </div>
</div>

<div class="detail-grid">
  <div class="detail-main">
    <section class="d-section">
      <h2>Summary</h2>
      <p class="d-summary">Patient A's token returned Patient B's Patient, Observation and Condition records. Marker <mark>MRK-B-7f3a</mark> appeared in 4 fields.</p>
    </section>

    <section class="d-section" aria-labelledby="conf-h">
      <h2 id="conf-h">Confirmation</h2>
      <ol class="steps">{steps_html}</ol>
      <div class="outcome-row">
        <span class="out-label">Outcome</span>
        <span class="chip danger solid" data-status="finding:confirmed">{icon("shield-alert")} Confirmed</span>
        <span class="spacer"></span>
        <span class="muted" style="font-size:12px">Run <span class="mono">run_9f2a</span> · 22 Dec 09:26 UTC</span>
      </div>
    </section>

    <section class="d-section" aria-labelledby="ev-h">
      <h2 id="ev-h">Evidence <span class="right evidence-head"><span>Legend</span> <mark>Marker</mark></span></h2>
      <div class="evidence-grid">
        <div>
          <div class="ev-pane-label">Request</div>
          <pre class="codeblock">{html_escape(request)}</pre>
        </div>
        <div>
          <div class="ev-pane-label">Response · 200 OK</div>
          <pre class="codeblock">{response}</pre>
        </div>
      </div>
      <div class="policy-line">
        {icon("scale")}<span class="muted">Policy rule</span><span class="mono">patient · may_read own</span><span class="muted">→ deny</span><span class="mono">patient_a → patient_b</span>
      </div>
    </section>

    <section class="d-section" aria-labelledby="fix-h">
      <h2 id="fix-h">Proposed fix <span class="right"><span class="chip warn">{icon("triangle-alert")} Unverified</span><button class="btn btn-sm" type="button" data-toast="Opening PR #148">PR #148 {icon("external")}</button></span></h2>
      <div class="diff">
        <div class="diff-head">{icon("code", "icon icon-sm")} apps/portal/routes/patients.py</div>
        <div class="diff-line ctx"><span class="sign"> </span><span>@@ def get_patient(patient_id):</span></div>
        <div class="diff-line del"><span class="sign">-</span><span>    if (patient_id !== session.patient_id) return 403;</span></div>
        <div class="diff-line add"><span class="sign">+</span><span>    if (!canReadPatient(session, patient_id)) return 403;</span></div>
        <div class="diff-line ctx"><span class="sign"> </span><span>    return fhir.read("Patient", patient_id);</span></div>
      </div>
      <h2 style="margin-top:18px">Retest</h2>
      <div class="retest-list">
        <div class="retest-row">
          <span class="rt-time">22 Dec 10:04 UTC</span>
          <span>Access Matrix retest</span>
          <span class="rt-run">run_9f2a</span>
          <span class="chip danger">{icon("circle-x")}Still present</span>
        </div>
      </div>
    </section>
  </div>

  <aside class="detail-aside" aria-label="Facts">
    <section class="card">
      <div class="card-head"><h2 class="card-title">Facts</h2></div>
      <div class="card-body">
        <dl class="kv compact">
          <dt>Environment</dt><dd>Patient Portal (staging)</dd>
          <dt>Authorization</dt><dd><span class="mono">AUTH-2026-0142</span> · Valid</dd>
          <dt>Acting as</dt><dd class="mono">patient_a</dd>
          <dt>Record owner</dt><dd class="mono">patient_b</dd>
          <dt>Channel</dt><dd class="mono">GET /fhir/Patient/patient_b</dd>
          <dt>Fingerprint</dt><dd class="mono">sha256:9f2c…a81d</dd>
          <dt>First seen</dt><dd>22 Dec 2026 07:18 UTC</dd>
          <dt>Last seen</dt><dd>22 Dec 2026 09:26 UTC</dd>
          <dt>HIPAA</dt><dd>164.312(a)(1)</dd>
          <dt>ASVS</dt><dd>V8.2.2</dd>
          <dt>Report</dt><dd>RPT-2026-018 · Draft</dd>
        </dl>
      </div>
    </section>
  </aside>
</div>'''
    return shell("findings", body, "Patient B record readable by patient A")

# ---------- 6. Vendor network ----------
def page_vendor():
    vendors = [
        ("CC", "ClearChart EHR", "clearchart.example · app.clearchart.example", ("success", "circle-check", "Approved"), "AUTH-V-2026-0041 · expires 18 Jan 2027", True),
        ("PD", "PulseDevice Labs", "pulsedevice.example · portal.pulsedevice.example", ("warn", "clock", "Pending approval"), "Sent 21 Dec 2026", False),
        ("MF", "MedFlow Billing", "medflow.example", ("success", "circle-check", "Approved"), "AUTH-V-2026-0044 · expires 04 Feb 2027", True),
        ("AH", "Aster Home Care", "asterhome.example", ("danger", "shield-x", "Expired"), "Expired 30 Nov 2026", False),
    ]
    rows = ""
    for mark, name, domains, st, auth, conf in vendors:
        conf_cell = f'<span class="chip neutral">{icon("lock")} Vendor-confidential · {2 if name.startswith("ClearChart") else 1}</span>' if conf else ""
        rows += f'''<tr>
  <td><div class="cell-main"><span class="vendor-mark" style="width:28px;height:28px;border-radius:7px;font-size:11px">{mark}</span><div><a class="name-link" href="vendor-network.html">{name}</a><div class="sub mono">{domains}</div></div></div></td>
  <td>{chip(st[2], st[0], st[1])}</td>
  <td class="muted">{auth}</td>
  <td>{conf_cell}</td>
  <td class="num"><button class="icon-btn" type="button" aria-label="Actions for {name}" data-toast="{name} actions">{icon("ellipsis")}</button></td>
</tr>'''

    body = f'''
<div class="page-head">
  <h1>Vendor Network</h1>
  <div class="head-actions">
    <button class="btn btn-primary" type="button" data-dialog-open="request">{icon("plus")} Request authorization</button>
  </div>
</div>

<div class="table-wrap table-scroll">
  <table class="table">
    <caption class="sr-only">Vendor domains and authorization status</caption>
    <thead><tr><th scope="col">Vendor / domains</th><th scope="col">Status</th><th scope="col">Authorization</th><th scope="col">Findings (vendor-confidential)</th><th scope="col" class="num"><span class="sr-only">Actions</span></th></tr></thead>
    <tbody>{rows}</tbody>
  </table>
</div>

<div class="section-head" style="margin-top:22px">
  <h2>Vendor approval · ClearChart EHR</h2>
  <span class="muted" style="font-size:12px">Vendor-facing view</span>
</div>
<div class="vendor-grid">
  <div class="vendor-side">
    <div class="vendor-head">
      <span class="vendor-mark">CC</span>
      <div><div class="vendor-name">ClearChart EHR</div><div class="vendor-sub">security@clearchart.example</div></div>
      {chip("Approved", "success", "circle-check")}
    </div>
    <dl class="kv compact">
      <dt>Domains</dt><dd class="mono">clearchart.example · app.clearchart.example</dd>
      <dt>Subdomains</dt><dd>Included</dd>
      <dt>BAA reference</dt><dd class="mono">BAA-2026-018</dd>
      <dt>Authorized</dt><dd>18 Dec 2026 · DNS verified</dd>
      <dt>Expires</dt><dd>18 Jan 2027</dd>
    </dl>
    <ul class="terms-list" style="margin-top:12px">
      <li>{icon("lock")}Findings are vendor-confidential</li>
      <li>{icon("users")}Shared only with ClearChart EHR and need-to-know members</li>
      <li>{icon("ban")}Kept out of workspace reports</li>
    </ul>
  </div>
  <div class="vendor-side">
    <div style="display:flex;align-items:center;justify-content:space-between;gap:8px;flex-wrap:wrap">
      <h3 class="card-title">Confidential findings</h3>
      <span class="chip neutral">{icon("lock")} Vendor-confidential</span>
    </div>
    <div class="conf-finding">
      <div class="conf-head">{sev_chip("high", "7.5")}<span class="chip neutral">CWE-639</span><span class="chip neutral">{icon("file-text")}Reported</span></div>
      <div class="conf-title">Patient record readable across clinic</div>
      <div class="conf-meta">F-1031 · ClearChart portal (staging) · shared with vendor + 2 members</div>
      <div style="display:flex;gap:8px;flex-wrap:wrap">
        <a class="btn btn-sm" href="finding-detail.html">Open finding</a>
        <button class="btn btn-sm btn-ghost" type="button" data-toast="Sharing stays limited to vendor and need-to-know">{icon("users")} Sharing</button>
      </div>
    </div>
  </div>
</div>

<dialog class="dialog" id="request" aria-labelledby="dlg-request-title">
  <div class="dialog-head"><h2 id="dlg-request-title">Request authorization</h2><button class="icon-btn" type="button" data-dialog-close aria-label="Close">{icon("x")}</button></div>
  <form data-demo-form="Authorization request sent">
    <div class="dialog-body">
      <div class="field">
        <label class="label" for="vd-domains">Vendor domains</label>
        <textarea class="textarea" id="vd-domains" rows="3">pulsedevice.example
portal.pulsedevice.example</textarea>
        <div class="hint">One domain per line, up to 10.</div>
      </div>
      <div class="field">
        <label class="label" for="vd-contact">Vendor contact</label>
        <input class="input" id="vd-contact" type="email" value="security@pulsedevice.example">
      </div>
      <div class="field">
        <label class="check inline"><input type="checkbox" id="vd-sub"> Include subdomains</label>
      </div>
      <div class="field">
        <label class="check"><input type="checkbox" id="vd-terms" data-terms-check>
          <span>The vendor agreed that my organization may assess these domains and I accept the confidentiality terms.
            <span style="display:block;margin-top:6px" class="terms-list">
              <span style="display:flex;gap:7px">{icon("lock")}<span>Findings are vendor-confidential.</span></span>
              <span style="display:flex;gap:7px">{icon("users")}<span>Share only with the vendor and need-to-know organization members.</span></span>
              <span style="display:flex;gap:7px">{icon("ban")}<span>Use only to assess the vendor service.</span></span>
            </span>
          </span>
        </label>
      </div>
      <div class="field">
        <label class="label" for="vd-baa">BAA reference <span class="muted" style="font-weight:400">(optional)</span></label>
        <input class="input" id="vd-baa" placeholder="BAA-2026-021">
      </div>
    </div>
    <div class="dialog-foot">
      <button class="btn" type="button" data-dialog-close>Cancel</button>
      <button class="btn btn-primary" type="submit" data-terms-submit disabled>Send request</button>
    </div>
  </form>
</dialog>'''
    return shell("vendors", body, "Vendor Network")

# ---------- 7. Knowledge ----------
def page_knowledge():
    cards = [
        ("North clinic access rules", "Business logic · Patient Portal", "shield-check", "HIPAA 164.312(a)(1)", "2d ago", "scale"),
        ("Patient compartment policy", "Policy · HAPI FHIR 8.10", "shield-check", "HIPAA 164.312(a)(1)", "5d ago", "file-text"),
        ("Connected app grants", "Business logic · Patient Portal", "shield-check", "HIPAA 164.312(a)(1)", "1w ago", "scale"),
        ("Synthetic record markers", "Rule · Organization", "shield-check", "Synthetic data", "2w ago", "flag"),
        ("Vendor confidentiality terms", "Policy · Vendor Network", "lock", "BAA reference", "3w ago", "file-text"),
        ("Accepted risks · Q4 2026", "Accepted risk · Organization", "shield", "Reviewed 18 Dec", "4d ago", "clipboard"),
    ]
    card_html = ""
    for title, meta, micon, mapping, date, ic in cards:
        card_html += f'''<article class="kb-card">
  <div class="kb-top"><span class="tile">{icon(ic)}</span><div><div class="kb-title">{title}</div><div class="kb-meta">{meta}</div></div><button class="icon-btn" type="button" aria-label="Actions for {title}" data-toast="{title} actions">{icon("ellipsis")}</button></div>
  <div class="kb-foot"><span class="chip neutral">{icon(micon)} {mapping}</span><span class="kb-date">{date}</span></div>
</article>'''

    internal_rows = [
        ("Patient A/B access pattern", "Patient Portal", "Access Matrix · run_8f2a", "2h ago"),
        ("OpenEMR 8.0.0.3 fingerprint", "OpenEMR 8.0.0.3", "Continuous · run_7c19", "10d ago"),
        ("HAPI partition behavior", "HAPI FHIR 8.10", "Access Matrix · run_6d22", "4d ago"),
    ]
    internal_html = "".join(f'<tr><td><span class="name-link">{a}</span></td><td>{b}</td><td class="muted">{c}</td><td class="muted nowrap">{d}</td></tr>' for a, b, c, d in internal_rows)
    skill_rows = [
        ("Access Matrix runbook", "Organization", "6d ago"),
        ("FHIR scope review", "HAPI FHIR 8.10", "8d ago"),
        ("Vendor authorization review", "Vendor Network", "2w ago"),
        ("Evidence pack export", "Organization", "3w ago"),
    ]
    skills_html = "".join(f'<tr><td><span class="name-link">{a}</span></td><td>{b}</td><td class="muted nowrap">{c}</td></tr>' for a, b, c in skill_rows)

    body = f'''
<div class="page-head">
  <h1>Knowledge</h1>
  <div class="head-actions">
    <button class="btn btn-primary" type="button" data-dialog-open="add-knowledge">{icon("plus")} Add knowledge</button>
  </div>
</div>

<div class="tabs" role="tablist" aria-label="Knowledge type">
  <button class="tab" type="button" role="tab" aria-selected="true" data-tab-group="kb" data-tab="custom">Custom <span class="count">6</span></button>
  <button class="tab" type="button" role="tab" aria-selected="false" data-tab-group="kb" data-tab="internal">Internal <span class="count">3</span></button>
  <button class="tab" type="button" role="tab" aria-selected="false" data-tab-group="kb" data-tab="skills">Skills <span class="count">4</span></button>
  <button class="tab" type="button" role="tab" aria-selected="false" data-tab-group="kb" data-tab="sources">Connected sources <span class="count">2</span></button>
</div>

<div class="toolbar">
  <div class="search">{icon("search")}<label class="sr-only" for="kb-search">Search knowledge</label><input class="input" id="kb-search" type="search" placeholder="Search knowledge"><span class="kbd" aria-hidden="true">/</span></div>
  {select([("", "All scopes", True), ("portal", "Patient Portal", False), ("openemr", "OpenEMR", False), ("hapi", "HAPI FHIR", False), ("org", "Organization", False)], attrs='aria-label="Scope"')}
</div>

<div data-panel-group="kb" data-panel="custom" class="tab-panel">
  <div class="kb-grid">{card_html}</div>
</div>

<div data-panel-group="kb" data-panel="internal" class="tab-panel" hidden>
  <div class="table-wrap table-scroll">
    <table class="table">
      <caption class="sr-only">Internal knowledge</caption>
      <thead><tr><th scope="col">Knowledge</th><th scope="col">Scope</th><th scope="col">Source</th><th scope="col">Updated</th></tr></thead>
      <tbody>{internal_html}</tbody>
    </table>
  </div>
</div>

<div data-panel-group="kb" data-panel="skills" class="tab-panel" hidden>
  <div class="table-wrap table-scroll">
    <table class="table">
      <caption class="sr-only">Skills</caption>
      <thead><tr><th scope="col">Skill</th><th scope="col">Scope</th><th scope="col">Updated</th></tr></thead>
      <tbody>{skills_html}</tbody>
    </table>
  </div>
</div>

<div data-panel-group="kb" data-panel="sources" class="tab-panel" hidden>
  <div class="grid-2">
    <section class="card">
      <div class="card-head"><h2 class="card-title">Connected</h2><span class="chip success">{icon("circle-check")} 2 healthy</span></div>
      <div class="source-row"><span class="source-mark">N</span><div><div class="row-title">Notion</div><div class="row-desc">Knowledge base · 18 pages indexed</div></div><span class="chip success">{icon("circle-check")}Connected</span></div>
      <div class="source-row"><span class="source-mark">J</span><div><div class="row-title">Jira</div><div class="row-desc">Ticketing · 6 projects</div></div><span class="chip success">{icon("circle-check")}Connected</span></div>
    </section>
    <section class="card">
      <div class="card-head"><h2 class="card-title">Available sources</h2></div>
      <div class="source-row"><span class="source-mark">C</span><div><div class="row-title">Confluence</div><div class="row-desc">Policies and runbooks</div></div><button class="btn btn-sm" type="button" data-toast="Confluence sign-in">Connect</button></div>
      <div class="source-row"><span class="source-mark">S</span><div><div class="row-title">SharePoint</div><div class="row-desc">HIPAA policies and BAAs</div></div><button class="btn btn-sm" type="button" data-toast="SharePoint sign-in">Connect</button></div>
      <div class="source-row"><span class="source-mark">S</span><div><div class="row-title">Slack</div><div class="row-desc">Security channel context</div></div><button class="btn btn-sm" type="button" data-toast="Slack sign-in">Connect</button></div>
      <div class="source-row"><span class="source-mark">G</span><div><div class="row-title">GitHub</div><div class="row-desc">Repository profiles</div></div><button class="btn btn-sm" type="button" data-toast="GitHub sign-in">Connect</button></div>
    </section>
  </div>
</div>

<dialog class="dialog" id="add-knowledge" aria-labelledby="dlg-add-title">
  <div class="dialog-head"><h2 id="dlg-add-title">Add knowledge</h2><button class="icon-btn" type="button" data-dialog-close aria-label="Close">{icon("x")}</button></div>
  <form data-demo-form="Knowledge added">
    <div class="dialog-body">
      <div class="grid-2">
        <div class="field"><label class="label" for="kb-type">Type</label><span class="select-wrap full"><select class="select" id="kb-type"><option>Business logic</option><option>Policy</option><option>Rule</option><option>Accepted risk</option><option>Repository profile</option></select>{icon("chevron-down")}</span></div>
        <div class="field"><label class="label" for="kb-scope">Scope</label><span class="select-wrap full"><select class="select" id="kb-scope"><option>Applies globally</option><option>Patient Portal (staging)</option><option>OpenEMR 8.0.0.3 (staging)</option><option>HAPI FHIR 8.10</option><option>Vendor Network</option></select>{icon("chevron-down")}</span></div>
      </div>
      <div class="field"><label class="label" for="kb-title">Title</label><input class="input" id="kb-title" placeholder="South clinic referral rules"></div>
      <div class="field"><label class="label" for="kb-desc">Description</label><textarea class="textarea" id="kb-desc" placeholder="Who may read which records, and under what rule"></textarea></div>
      <div class="field"><label class="label" for="kb-map">Policy mapping</label><span class="select-wrap full"><select class="select" id="kb-map"><option>HIPAA 164.312(a)(1)</option><option>HIPAA 164.312(b)</option><option>HIPAA 164.312(e)(1)</option><option>ASVS V8.2.2</option><option>No mapping</option></select>{icon("chevron-down")}</span></div>
      <label class="check"><input type="checkbox" checked> <span>Synthetic data only · no PHI</span></label>
    </div>
    <div class="dialog-foot"><button class="btn" type="button" data-dialog-close>Cancel</button><button class="btn btn-primary" type="submit" data-require-input="#kb-desc" disabled>Add knowledge</button></div>
  </form>
</dialog>'''
    return shell("knowledge", body, "Knowledge")

# ---------- 8. Supply chain ----------
def page_supply():
    risks = [
        ("critical", "log4j-core 2.14.1", True, "PatientPortal/export", "CVE-2021-44228", [("neutral", "KEV"), ("neutral", "EPSS 0.97")], "10.0", "2d ago"),
        ("high", "jackson-databind 2.9.10", True, "fhir-gateway", "CVE-2022-42003", [("neutral", "EPSS 0.12")], "7.5", "4d ago"),
        ("high", "netty-codec-http 4.1.86", True, "portal-server", "CVE-2023-44487", [("neutral", "EPSS 0.43")], "7.5", "6d ago"),
        ("medium", "snakeyaml 1.33", False, "report-worker", "CVE-2022-1471", [("warn", "No EPSS")], "5.3", "8d ago"),
        ("medium", "guava 31.1-jre", False, "admin-api", "CVE-2023-2976", [("neutral", "EPSS 0.04")], "5.5", "9d ago"),
        ("low", "xstream 1.4.19", True, "report-worker", "CVE-2022-40151", [("neutral", "EPSS 0.03"), ("warn", "No fixed version")], "3.7", "11d ago"),
        ("low", "bcprov-jdk15on 1.70", True, "auth-service", "CVE-2023-33201", [("neutral", "EPSS 0.02")], "3.1", "12d ago"),
    ]
    risk_rows = ""
    for sev, pkg, reach, path, adv, provs, score, time in risks:
        prov = "".join(chip(label, kind, "triangle-alert" if kind == "warn" else None) for kind, label in provs)
        usage = f'<div class="usage-cell"><div class="u-state">{icon("check", "icon icon-sm")}Reachable</div><div class="u-path">{path}</div></div>' if reach else f'<div class="usage-cell"><div class="u-state off">{icon("minus", "icon icon-sm")}Not reachable</div><div class="u-path">{path}</div></div>'
        risk_rows += f'''<tr>
  <td>{sev_chip(sev)}</td>
  <td><span class="mono" style="font-size:12.5px;color:var(--text)">{pkg}</span></td>
  <td>{usage}</td>
  <td class="mono">{adv}</td>
  <td><div class="prov-chips">{prov}</div></td>
  <td class="num num-val">{score}</td>
  <td class="muted nowrap">{time}</td>
</tr>'''

    repos = [
        ("Patient Portal", "portal", "412", "3", "46 of 46 manifests", "2h ago"),
        ("HAPI FHIR 8.10", "hapi", "388", "1", "38 of 38 manifests", "1d ago"),
        ("OpenEMR 8.0.0.3", "openemr", "294", "1", "30 of 30 manifests", "3d ago"),
        ("Report Worker", "report", "126", "2", "12 of 14 manifests", "4d ago"),
        ("Auth Service", "auth", "64", "0", "8 of 8 manifests", "5d ago"),
    ]
    repo_rows = "".join(f'''<tr>
  <td><div class="cell-main"><span class="type-ico">{icon("folder")}</span><a class="name-link" href="supply-chain.html">{name}</a></div></td>
  <td class="num num-val">{pkgs}</td>
  <td class="num num-val">{risks_n}</td>
  <td class="muted">{sbom}</td>
  <td class="muted nowrap">{last}</td>
</tr>''' for name, _k, pkgs, risks_n, sbom, last in repos)

    devices = [
        ("Infusion Pump Gateway", "heart-pulse", "Infusion therapy", "FW 3.4.1", "cpe:2.3:o:acme:ipg_fw:3.4.1", "ICSA-26-341-01", "high", "7.8", "affected"),
        ("Patient Monitor P15", "monitor", "Patient monitoring", "FW 2.1.7", "cpe:2.3:o:acme:pm15_fw:2.1.7", "ICSA-26-118-02", "medium", "6.1", "affected"),
        ("DICOM Gateway", "server", "Imaging", "FW 5.0.2", "cpe:2.3:o:acme:dicom_gw:5.0.2", "CVE-2026-21410", "low", "3.8", "affected"),
        ("HL7 MLLP Relay", "activity", "Integration", "FW 1.9.0", "cpe:2.3:o:acme:mllp_relay:1.9.0", "", None, "", "clear"),
    ]
    device_rows = ""
    for name, ic, area, fw, cpe, adv, sev, score, state in devices:
        sev_cell = sev_chip(sev, score) if sev else ""
        adv_cell = f'<span class="mono">{adv}</span>' if adv else ""
        device_rows += f'''<tr>
  <td><div class="cell-main"><span class="type-ico">{icon(ic)}</span><div><div class="name-link">{name}</div><div class="sub">{area}</div></div></div></td>
  <td>{fw}</td>
  <td class="mono">{cpe}</td>
  <td>{adv_cell}</td>
  <td>{sev_cell}</td>
  <td>{status_chip("device", state)}</td>
</tr>'''

    body = f'''
<div class="page-head">
  <h1>Supply Chain</h1>
  <div class="head-actions">
    <button class="btn" type="button" data-toast="Weekly scan scheduled">{icon("calendar")} Schedule</button>
    <button class="btn btn-primary" type="button" data-toast="Repository connection dialog">{icon("plus")} Add repository</button>
  </div>
</div>

<div class="metric-grid">
  <div class="metric"><div class="metric-label">{icon("shield-alert")} Open risks</div><div class="metric-value">7</div><div class="metric-sub">4 reachable · 3 not reachable</div></div>
  <div class="metric"><div class="metric-label">{icon("folder")} Repositories</div><div class="metric-value">5</div><div class="metric-sub">3 ecosystems · 6,480 packages</div></div>
  <div class="metric"><div class="metric-label">{icon("package")} Packages</div><div class="metric-value">1,284</div><div class="metric-sub">npm · PyPI · Maven</div></div>
  <div class="metric"><div class="metric-label">{icon("file-text")} SBOM coverage</div><div class="metric-value">92%</div><div class="meter success" aria-label="SBOM coverage 92 percent"><span style="width:92%"></span></div><div class="metric-sub">46 of 50 manifests</div></div>
</div>

<div class="tabs" role="tablist" aria-label="Supply chain views">
  <button class="tab" type="button" role="tab" aria-selected="true" data-tab-group="sc" data-tab="risks">Risks <span class="count">7</span></button>
  <button class="tab" type="button" role="tab" aria-selected="false" data-tab-group="sc" data-tab="repos">Repositories <span class="count">5</span></button>
  <button class="tab" type="button" role="tab" aria-selected="false" data-tab-group="sc" data-tab="devices">Devices &amp; firmware <span class="count">4</span></button>
</div>

<div data-panel-group="sc" data-panel="risks" class="tab-panel">
  <div class="toolbar">
    <div class="search">{icon("search")}<label class="sr-only" for="sc-search">Search packages</label><input class="input" id="sc-search" type="search" placeholder="Search packages"><span class="kbd" aria-hidden="true">/</span></div>
    {select([("", "Severity", True), ("critical", "Critical", False), ("high", "High", False), ("medium", "Medium", False), ("low", "Low", False)], attrs='aria-label="Severity"')}
    {select([("", "Usage", True), ("reachable", "Reachable", False), ("not", "Not reachable", False)], attrs='aria-label="Usage"')}
  </div>
  <div class="table-wrap table-scroll">
    <table class="table">
      <caption class="sr-only">Dependency risks with reachable usage and provenance</caption>
      <thead><tr><th scope="col">Severity</th><th scope="col">Package</th><th scope="col">Usage</th><th scope="col">Advisory</th><th scope="col">Provenance</th><th scope="col" class="num">Score</th><th scope="col">Discovered</th></tr></thead>
      <tbody>{risk_rows}</tbody>
    </table>
  </div>
</div>

<div data-panel-group="sc" data-panel="repos" class="tab-panel" hidden>
  <div class="table-wrap table-scroll">
    <table class="table">
      <caption class="sr-only">Repositories with SBOM coverage</caption>
      <thead><tr><th scope="col">Repository</th><th scope="col" class="num">Packages</th><th scope="col" class="num">Open risks</th><th scope="col">SBOM</th><th scope="col">Last scan</th></tr></thead>
      <tbody>{repo_rows}</tbody>
    </table>
  </div>
</div>

<div data-panel-group="sc" data-panel="devices" class="tab-panel" hidden>
  <div class="table-wrap table-scroll">
    <table class="table">
      <caption class="sr-only">Medical devices and firmware advisories</caption>
      <thead><tr><th scope="col">Device</th><th scope="col">Firmware</th><th scope="col">CPE</th><th scope="col">Advisory</th><th scope="col">Severity</th><th scope="col">Status</th></tr></thead>
      <tbody>{device_rows}</tbody>
    </table>
  </div>
  <div class="head-facts" style="margin-top:10px">
    <span>Source <b>CISA ICS · NVD</b></span><span>Fetched <b>22 Dec 2026 08:15 UTC</b></span><span>Matched on <b>CPE + firmware</b></span>
  </div>
</div>'''
    return shell("supply", body, "Supply Chain")

# ---------- 9. API access ----------
SCOPE_GROUPS = [
    ("Assessments", [("Read", True), ("Write", True), ("Launch", False)]),
    ("Findings", [("Read", True), ("Write", True), ("Retest", True)]),
    ("Reports", [("Read", True), ("Write", False), ("Download", False)]),
    ("Environments & assets", [("Read", True), ("Write", False), ("Launch", False)]),
    ("Authorizations", [("Read", True), ("Write", False), ("Revoke", False)]),
    ("Knowledge", [("Read", True), ("Write", False), ("Sources", False)]),
    ("Vendor Network", [("Read", False), ("Request", False), ("Approve", False)]),
    ("Webhooks", [("Read", True), ("Write", False), ("Test", False)]),
]

WEBHOOK_EVENTS = [
    ("assessment.created", "Assessment created"),
    ("assessment.completed", "Assessment completed"),
    ("assessment.failed", "Assessment failed"),
    ("assessment.cancelled", "Assessment cancelled"),
    ("finding.confirmed", "Finding confirmed"),
    ("finding.updated", "Finding status changed"),
    ("finding.retest_passed", "Retest passed"),
    ("report.generated", "Report generated"),
    ("vendor.authorization_requested", "Vendor request sent"),
    ("vendor.authorization_approved", "Vendor approved"),
    ("webhook.test", "Test delivery"),
]

def page_api():
    token_rows = [
        ("ci-remediation-runner", "Service", "10 scopes", "12 min ago"),
        ("github-actions-continuous", "Service", "6 scopes", "1h ago"),
        ("dana-cli", "Personal", "12 scopes", "2d ago"),
    ]
    tokens_html = "".join(f'''<tr>
  <td><div class="cell-main"><span class="type-ico">{icon("key")}</span><span class="mono" style="font-size:12.5px;color:var(--text)">{n}</span></div></td>
  <td>{t}</td>
  <td class="muted">{s}</td>
  <td>{status_chip("token", "enabled")}</td>
  <td class="muted nowrap">{u}</td>
  <td class="num"><button class="icon-btn" type="button" aria-label="Actions for {n}" data-toast="Token actions">{icon("ellipsis")}</button></td>
</tr>''' for n, t, s, u in token_rows)

    groups_html = ""
    for gname, scopes in SCOPE_GROUPS:
        checks = "".join(f'''<label class="check inline"><input type="checkbox" class="scope-check" data-default="{'1' if on else '0'}"{' checked' if on else ''}><span>{sname}</span></label>''' for sname, on in scopes)
        groups_html += f'<div class="scope-group"><div class="scope-group-name">{gname}</div><div class="scope-list">{checks}</div></div>'
    total_scopes = sum(len(s) for _, s in SCOPE_GROUPS)

    event_html = "".join(f'''<label class="event-item"><input type="checkbox"{" checked" if ev in ("assessment.completed", "finding.confirmed", "report.generated", "webhook.test") else ""}><span><span class="ev-code">{ev}</span><span class="ev-desc" style="display:block">{desc}</span></span></label>''' for ev, desc in WEBHOOK_EVENTS)

    body = f'''
<div class="page-head">
  <h1>API Access</h1>
  <div class="head-actions">
    <button class="btn" type="button" data-toast="API docs · /api/v1/openapi.json">API docs {icon("external")}</button>
  </div>
</div>

<div class="tabs" role="tablist" aria-label="API access">
  <button class="tab" type="button" role="tab" aria-selected="true" data-tab-group="api" data-tab="tokens">{icon("key")} Tokens</button>
  <button class="tab" type="button" role="tab" aria-selected="false" data-tab-group="api" data-tab="webhooks">{icon("webhook")} Webhooks</button>
  <button class="tab" type="button" role="tab" aria-selected="false" data-tab-group="api" data-tab="mcp">{icon("plug")} MCP</button>
</div>

<div data-panel-group="api" data-panel="tokens" class="tab-panel">
  <div class="toolbar">
    {select([("", "All types", True), ("service", "Service", False), ("personal", "Personal", False)], attrs='aria-label="Token type"')}
    <span class="spacer"></span>
    <button class="btn btn-primary" type="button" data-dialog-open="dlg-token">{icon("plus")} New token</button>
  </div>
  <div class="table-wrap table-scroll">
    <table class="table">
      <caption class="sr-only">API tokens</caption>
      <thead><tr><th scope="col">Name</th><th scope="col">Type</th><th scope="col">Scopes</th><th scope="col">Status</th><th scope="col">Last used</th><th scope="col" class="num"><span class="sr-only">Actions</span></th></tr></thead>
      <tbody>{tokens_html}</tbody>
    </table>
  </div>
</div>

<div data-panel-group="api" data-panel="webhooks" class="tab-panel" hidden>
  <div class="toolbar">
    <span class="spacer"></span>
    <button class="btn btn-primary" type="button" data-dialog-open="dlg-webhook">{icon("plus")} New webhook</button>
  </div>
  <div class="table-wrap table-scroll">
    <table class="table">
      <caption class="sr-only">Webhook endpoints</caption>
      <thead><tr><th scope="col">Endpoint</th><th scope="col">Events</th><th scope="col">Health</th><th scope="col">Last delivery</th><th scope="col" class="num"><span class="sr-only">Actions</span></th></tr></thead>
      <tbody>
        <tr><td><span class="mono" style="font-size:12.5px;color:var(--text)">https://hooks.northstar.example/1above</span></td><td>6 events</td><td>{status_chip("webhook", "healthy")}</td><td class="muted nowrap"><span class="code-ok">200</span> · 2 min ago</td><td class="num"><button class="icon-btn" type="button" aria-label="Actions for hooks endpoint" data-toast="Webhook actions">{icon("ellipsis")}</button></td></tr>
        <tr><td><span class="mono" style="font-size:12.5px;color:var(--text)">https://siem.northstar.example/ingest</span></td><td>4 events</td><td>{status_chip("webhook", "failing")}</td><td class="muted nowrap"><span class="code-err">503</span> · 14 min ago</td><td class="num"><button class="btn btn-sm" type="button" data-toast="Delivery queued">Resend</button></td></tr>
      </tbody>
    </table>
  </div>
  <h3 class="card-title" style="margin:20px 0 8px">Deliveries</h3>
  <div class="table-wrap table-scroll">
    <table class="table">
      <caption class="sr-only">Recent webhook deliveries</caption>
      <thead><tr><th scope="col">Event</th><th scope="col">Endpoint</th><th scope="col" class="num">Attempt</th><th scope="col">Response</th><th scope="col">Time</th><th scope="col" class="num"><span class="sr-only">Actions</span></th></tr></thead>
      <tbody>
        <tr><td class="mono">finding.confirmed</td><td class="muted">hooks.northstar.example</td><td class="num num-val">1</td><td><span class="code-ok">200</span></td><td class="muted nowrap">09:31 UTC</td><td class="num"><button class="btn btn-sm btn-ghost" type="button" data-toast="Delivery queued">Resend</button></td></tr>
        <tr><td class="mono">report.generated</td><td class="muted">hooks.northstar.example</td><td class="num num-val">1</td><td><span class="code-ok">200</span></td><td class="muted nowrap">08:54 UTC</td><td class="num"><button class="btn btn-sm btn-ghost" type="button" data-toast="Delivery queued">Resend</button></td></tr>
        <tr><td class="mono">assessment.completed</td><td class="muted">siem.northstar.example</td><td class="num num-val">3</td><td><span class="code-err">503</span></td><td class="muted nowrap">09:12 UTC</td><td class="num"><button class="btn btn-sm" type="button" data-toast="Delivery queued">Resend</button></td></tr>
        <tr><td class="mono">webhook.test</td><td class="muted">hooks.northstar.example</td><td class="num num-val">1</td><td><span class="code-ok">200</span></td><td class="muted nowrap">08:02 UTC</td><td class="num"><button class="btn btn-sm btn-ghost" type="button" data-toast="Delivery queued">Resend</button></td></tr>
      </tbody>
    </table>
  </div>
</div>

<div data-panel-group="api" data-panel="mcp" class="tab-panel" hidden>
  <div style="display:flex;gap:7px;flex-wrap:wrap;margin-bottom:12px">
    <span class="chip neutral">{icon("lock")} OAuth 2.1 sign-in</span>
    <span class="chip neutral">{icon("user")} Runs as your role</span>
    <span class="chip neutral">{icon("eye")} Agent configures a draft, you launch</span>
  </div>
  <section class="card" aria-label="MCP endpoints">
    <div class="url-row">
      <span class="url-label">Server URL</span>
      <span class="url-value">https://app.1above.security/mcp</span>
      <button class="btn btn-sm" type="button" data-copy="https://app.1above.security/mcp">{icon("copy")} Copy</button>
    </div>
    <div class="url-row">
      <span class="url-label">Core profile URL</span>
      <span class="url-value">https://app.1above.security/mcp?profile=core</span>
      <button class="btn btn-sm" type="button" data-copy="https://app.1above.security/mcp?profile=core">{icon("copy")} Copy</button>
    </div>
  </section>
  <h3 class="card-title" style="margin:18px 0 0">Clients</h3>
  <div class="client-grid">
    <div class="client-card"><span class="tile" aria-hidden="true">C</span><div><div class="client-name">Claude</div><div class="client-meta">OAuth sign-in</div></div><button class="btn btn-sm" type="button" data-toast="Opening OAuth sign-in">Connect</button></div>
    <div class="client-card"><span class="tile" aria-hidden="true">CC</span><div><div class="client-name">Claude Code</div><div class="client-meta">Server URL · OAuth</div></div><button class="btn btn-sm" type="button" data-toast="MCP config copied">{icon("copy")} Copy config</button></div>
    <div class="client-card"><span class="tile" aria-hidden="true">CG</span><div><div class="client-name">ChatGPT</div><div class="client-meta">OAuth sign-in</div></div><button class="btn btn-sm" type="button" data-toast="Opening OAuth sign-in">Connect</button></div>
    <div class="client-card"><span class="tile" aria-hidden="true">CU</span><div><div class="client-name">Cursor</div><div class="client-meta">OAuth sign-in</div></div><button class="btn btn-sm" type="button" data-toast="Opening OAuth sign-in">Connect</button></div>
  </div>
</div>

<dialog class="dialog wide" id="dlg-token" aria-labelledby="dlg-token-title" data-scope-root>
  <div class="dialog-head"><h2 id="dlg-token-title">New token</h2><button class="icon-btn" type="button" data-dialog-close aria-label="Close">{icon("x")}</button></div>
  <div data-token-form>
    <div class="dialog-body">
      <div class="field"><label class="label" for="tok-name">Name</label><input class="input" id="tok-name" value="ci-remediation-runner"></div>
      <div class="grid-2">
        <div class="field"><label class="label" for="tok-type">Type</label><span class="select-wrap full"><select class="select" id="tok-type"><option>Personal token</option><option selected>Service token</option></select>{icon("chevron-down")}</span></div>
        <div class="field"><label class="label" for="tok-exp">Expiration</label><span class="select-wrap full"><select class="select" id="tok-exp"><option>30 days</option><option selected>90 days</option><option>1 year</option></select>{icon("chevron-down")}</span></div>
      </div>
      <div class="scope-head">
        <span class="sh-title">Scopes <span class="sh-count" data-scope-count>10 of {total_scopes} selected</span></span>
        <div class="seg"><button type="button" data-scope-set="defaults">Defaults</button><button type="button" data-scope-set="all">All</button><button type="button" data-scope-set="none">None</button></div>
      </div>
      <div class="scope-groups">{groups_html}</div>
    </div>
  </div>
  <div class="dialog-body" data-token-secret hidden>
    <div class="secret-box">
      <div class="field" data-copy-scope>
        <label class="label" for="tok-secret">Token secret</label>
        <div class="secret-value"><input class="input" id="tok-secret" readonly value="abv_live_9f2c41d8a7e64b90c3f1"><button class="btn" type="button" data-copy="abv_live_9f2c41d8a7e64b90c3f1">{icon("copy")} Copy</button></div>
        <div class="hint">Copy this token now. It will not be shown again.</div>
      </div>
    </div>
  </div>
  <div class="dialog-foot" data-token-foot>
    <button class="btn" type="button" data-dialog-close>Cancel</button>
    <button class="btn btn-primary" type="button" data-create-token>Create token</button>
    <button class="btn btn-primary" type="button" data-token-done hidden>Done</button>
  </div>
</dialog>

<dialog class="dialog" id="dlg-webhook" aria-labelledby="dlg-webhook-title">
  <div class="dialog-head"><h2 id="dlg-webhook-title">New webhook</h2><button class="icon-btn" type="button" data-dialog-close aria-label="Close">{icon("x")}</button></div>
  <form data-demo-form="Webhook created">
    <div class="dialog-body">
      <div class="field"><label class="label" for="wh-url">Endpoint URL</label><input class="input" id="wh-url" type="url" placeholder="https://hooks.northstar.example/1above"></div>
      <div class="label" style="margin-bottom:7px">Events</div>
      <div class="event-grid">{event_html}</div>
    </div>
    <div class="dialog-foot"><button class="btn" type="button" data-dialog-close>Cancel</button><button class="btn btn-primary" type="submit">Create webhook</button></div>
  </form>
</dialog>'''
    return shell("api", body, "API Access")

# ---------- 10. Public trust page ----------
def page_trust():
    programs = [
        ("Access Matrix", "Patient Portal (staging)", "22 Dec 2026", "Weekly"),
        ("FHIR & SMART", "HAPI FHIR 8.10 (partition on)", "20 Dec 2026", "Weekly"),
        ("Continuous", "Patient Portal (staging)", "19 Dec 2026", "On pull request"),
    ]
    prog_rows = "".join(f'''<tr>
  <td><div class="cell-main"><span class="type-ico">{icon("clipboard" if "Matrix" in p else ("heart-pulse" if "FHIR" in p else "git-pr"))}</span><div><div class="name-link">{p}</div><div class="sub">{e}</div></div></div></td>
  <td class="muted nowrap">{d}</td>
  <td class="muted nowrap">{s}</td>
</tr>''' for p, e, d, s in programs)

    checks = [
        ("Access control", "Access Matrix · 5 identities × 12 records", "18", "22 Dec 2026"),
        ("FHIR & SMART", "Scopes, PKCE, launch context, TLS", "10", "22 Dec 2026"),
        ("Authentication", "MFA, session, password reset", "5", "18 Dec 2026"),
        ("Evidence & retest", "Five-step replay, fix verification", "3", "22 Dec 2026"),
    ]
    check_rows = "".join(f'''<tr>
  <td><div class="name-link">{c}</div><div class="sub">{sub}</div></td>
  <td class="num num-val">{n}</td>
  <td class="muted nowrap">{d}</td>
</tr>''' for c, sub, n, d in checks)

    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Northstar Health Trust Center</title>
<link rel="stylesheet" href="styles.css">
</head>
<body class="public">
<a class="skip-link" href="#content">Skip to content</a>
<header class="pub-head">
  <div class="pub-wrap">
    <a class="pub-brand" href="index.html"><span class="ws-mark" aria-hidden="true">N</span>Northstar Health</a>
    <span class="chip neutral">Trust page</span>
  </div>
</header>
<main class="pub-main" id="content" tabindex="-1">
  <div class="pub-wrap">
    <div class="pub-title-row">
      <div>
        <h1>Northstar Health Trust Center</h1>
        <div class="pub-meta">Patient Portal · Updated 22 Dec 2026 09:40 UTC</div>
      </div>
    </div>

    <div class="pub-kpis" aria-label="Coverage summary">
      <div class="kpi"><div class="kpi-label">Verification coverage</div><div class="kpi-value">86%</div><div class="kpi-sub">4,120 of 4,800 valid checks</div></div>
      <div class="kpi"><div class="kpi-label">Checks tested</div><div class="kpi-value">36</div><div class="kpi-sub">4 categories</div></div>
      <div class="kpi"><div class="kpi-label">Findings disclosed</div><div class="kpi-value">0</div><div class="kpi-sub">Coverage only</div></div>
      <div class="kpi"><div class="kpi-label">Last assessment</div><div class="kpi-value" style="font-size:21px;line-height:31px">22 Dec 2026</div><div class="kpi-sub">Access Matrix</div></div>
    </div>

    <div class="pub-grid">
      <section class="card" aria-labelledby="pub-prog">
        <div class="card-head"><h2 class="card-title" id="pub-prog">Programs</h2></div>
        <div class="card-body flush">
          <table class="table table-card">
            <caption class="sr-only">Assessment programs</caption>
            <thead><tr><th scope="col">Program</th><th scope="col">Last assessed</th><th scope="col">Schedule</th></tr></thead>
            <tbody>{prog_rows}</tbody>
          </table>
        </div>
      </section>
      <section class="card" aria-labelledby="pub-checks">
        <div class="card-head"><h2 class="card-title" id="pub-checks">Checks tested</h2><span class="muted" style="font-size:12px">36 checks</span></div>
        <div class="card-body flush">
          <table class="table table-card">
            <caption class="sr-only">Checks tested by category</caption>
            <thead><tr><th scope="col">Category</th><th scope="col" class="num">Checks</th><th scope="col">Last tested</th></tr></thead>
            <tbody>{check_rows}</tbody>
          </table>
        </div>
      </section>
    </div>

    <div class="legal" role="note">{icon("scale")} <span>Not a legal opinion. Not a HIPAA certification.</span></div>
    <div class="pub-foot">
      <span>Coverage data from 1Above Security</span>
      <span>22 Dec 2026 09:40 UTC</span>
    </div>
  </div>
</main>
<script src="app.js"></script>
</body>
</html>'''

# ---------- 11. Settings ----------
def page_settings():
    members = [
        ("DR", "Dana Reyes", "dana@northstar.example", "Owner", "12 Nov 2026"),
        ("PN", "Priya Nair", "priya@northstar.example", "Admin", "14 Nov 2026"),
        ("MW", "Marcus Webb", "marcus@northstar.example", "Analyst", "02 Dec 2026"),
        ("LO", "Lena Ortiz", "lena@northstar.example", "Viewer", "09 Dec 2026"),
    ]
    members_html = "".join(f'''<tr>
  <td><div class="cell-main"><span class="avatar" aria-hidden="true">{av}</span><div><div class="name-link">{n}</div><div class="sub">{m}</div></div></div></td>
  <td>{r}</td>
  <td class="muted nowrap">{j}</td>
  <td class="num"><button class="icon-btn" type="button" aria-label="Actions for {n}" data-toast="{n} actions">{icon("ellipsis")}</button></td>
</tr>''' for av, n, m, r, j in members)

    audit_rows = [
        ("09:40:12", "Dana Reyes", "schedule.queued", "sch_weekly", "OK"),
        ("09:31:04", "webhook", "finding.confirmed", "F-1041", "OK"),
        ("09:26:48", "Dana Reyes", "assessment.launched", "run_8f2a1c", "OK"),
        ("09:12:02", "scheduler", "assessment.started", "run_8f2a1c", "OK"),
        ("08:54:19", "Priya Nair", "report.generated", "RPT-2026-018", "OK"),
        ("08:15:00", "feed-sync", "advisory.fetched", "CISA ICS", "OK"),
    ]
    audit_html = "".join(f'<tr><td class="mono muted">{t}</td><td>{a}</td><td class="mono">{ac}</td><td class="mono">{o}</td><td>{out}</td></tr>' for t, a, ac, o, out in audit_rows)

    log_rows = [
        ("09:40:12", "Info", "scheduler", "Queued run_8f2a1c for Patient Portal (staging)"),
        ("09:31:04", "Info", "webhook", "Delivered finding.confirmed in 182 ms"),
        ("09:28:51", "Warn", "budget", "AI discovery paused at $0.50 cap"),
        ("09:24:18", "Warn", "approval", "confirm-runner waiting on fresh replay"),
        ("09:12:02", "Info", "matrix", "Started 384 checks across 6 identities"),
        ("08:15:00", "Info", "feeds", "Fetched CISA ICS advisories · 14 items"),
    ]
    logs_html = "".join(f'<tr><td class="mono muted">{t}</td><td>{icon("info", "icon icon-sm") if lvl == "Info" else icon("triangle-alert", "icon icon-sm")} {lvl}</td><td class="mono">{src}</td><td class="mono" style="font-size:11.5px">{msg}</td></tr>' for t, lvl, src, msg in log_rows)

    body = f'''
<div class="page-head">
  <h1>Settings</h1>
</div>

<div class="settings-wrap">
<div class="tabs" role="tablist" aria-label="Settings sections">
  <button class="tab" type="button" role="tab" aria-selected="true" data-tab-group="settings" data-tab="general">General</button>
  <button class="tab" type="button" role="tab" aria-selected="false" data-tab-group="settings" data-tab="members">Members</button>
  <button class="tab" type="button" role="tab" aria-selected="false" data-tab-group="settings" data-tab="trust">Trust page</button>
  <button class="tab" type="button" role="tab" aria-selected="false" data-tab-group="settings" data-tab="billing">Billing</button>
  <button class="tab" type="button" role="tab" aria-selected="false" data-tab-group="settings" data-tab="usage">Usage</button>
  <button class="tab" type="button" role="tab" aria-selected="false" data-tab-group="settings" data-tab="audit">Audit</button>
  <button class="tab" type="button" role="tab" aria-selected="false" data-tab-group="settings" data-tab="models">Models</button>
  <button class="tab" type="button" role="tab" aria-selected="false" data-tab-group="settings" data-tab="engines">Engines</button>
  <button class="tab" type="button" role="tab" aria-selected="false" data-tab-group="settings" data-tab="logs">Logs</button>
</div>

<div data-panel-group="settings" data-panel="general" class="tab-panel">
  <section class="card" aria-labelledby="set-ws">
    <div class="card-head"><h2 class="card-title" id="set-ws">Workspace</h2></div>
    <div class="setting-row"><div class="setting-main"><div class="setting-name">Name</div></div><div class="setting-ctrl"><label class="sr-only" for="set-name">Workspace name</label><input class="input" id="set-name" value="Northstar Health"><button class="btn btn-sm" type="button" data-toast="Workspace name saved">Save</button></div></div>
    <div class="setting-row"><div class="setting-main"><div class="setting-name">Workspace ID</div></div><div class="setting-ctrl"><span class="copy-val">org_7f3a92c1 <button class="icon-btn" type="button" data-copy="org_7f3a92c1" aria-label="Copy workspace ID">{icon("copy")}</button></span></div></div>
    <div class="setting-row"><div class="setting-main"><div class="setting-name">Your role</div></div><div class="setting-ctrl">Owner</div></div>
  </section>
  <section class="card" style="margin-top:14px" aria-labelledby="set-sec">
    <div class="card-head"><h2 class="card-title" id="set-sec">Security</h2></div>
    <div class="setting-row"><div class="setting-main"><div class="setting-name">Two-factor authentication</div></div><div class="setting-ctrl">{switch(True, "Two-factor authentication")}</div></div>
    <div class="setting-row"><div class="setting-main"><div class="setting-name">Trusted access</div></div><div class="setting-ctrl">{switch(True, "Trusted access")}</div></div>
    <div class="setting-row"><div class="setting-main"><div class="setting-name">Retest known findings</div><div class="setting-desc">Replays 4 fixed findings after each run.</div></div><div class="setting-ctrl">{switch(True, "Retest known findings")}</div></div>
    <div class="setting-row"><div class="setting-main"><div class="setting-name">Synthetic data only</div><div class="setting-desc">Blocks real PHI from prompts, uploads and tests.</div></div><div class="setting-ctrl">{chip("Enforced", "success", "shield-check")}</div></div>
  </section>
  <div class="danger-zone">
    <div class="card-head"><h2 class="card-title">Danger zone</h2></div>
    <div class="setting-row"><div class="setting-main"><div class="setting-name">Delete workspace</div><div class="setting-desc">Removes environments, assessments, findings and reports.</div></div><div class="setting-ctrl"><button class="btn btn-sm btn-danger" type="button" data-dialog-open="dlg-delete">Delete workspace</button></div></div>
    <div class="setting-row"><div class="setting-main"><div class="setting-name">Delete account</div></div><div class="setting-ctrl"><button class="btn btn-sm btn-danger" type="button" data-dialog-open="dlg-delete">Delete account</button></div></div>
  </div>
</div>

<div data-panel-group="settings" data-panel="members" class="tab-panel" hidden>
  <div class="toolbar"><span class="spacer"></span><button class="btn btn-primary" type="button" data-dialog-open="dlg-invite">{icon("user-plus")} Invite member</button></div>
  <section class="card" aria-labelledby="mem-title">
    <div class="card-head"><h2 class="card-title" id="mem-title">Members</h2><span class="muted" style="font-size:12px">4 members</span></div>
    <div class="card-body flush table-scroll">
      <table class="table table-card">
        <caption class="sr-only">Workspace members</caption>
        <thead><tr><th scope="col">Member</th><th scope="col">Role</th><th scope="col">Joined</th><th scope="col" class="num"><span class="sr-only">Actions</span></th></tr></thead>
        <tbody>{members_html}</tbody>
      </table>
    </div>
  </section>
  <h3 class="card-title" style="margin:18px 0 8px">Pending invitations</h3>
  <div class="table-wrap table-scroll">
    <table class="table">
      <caption class="sr-only">Pending invitations</caption>
      <thead><tr><th scope="col">Email</th><th scope="col">Role</th><th scope="col">Expires</th><th scope="col" class="num"><span class="sr-only">Actions</span></th></tr></thead>
      <tbody>
        <tr><td><div class="cell-main">{icon("mail", "icon muted")}<span>jchen@northstar.example</span></div></td><td>Analyst</td><td class="muted">in 5 days</td><td class="num"><button class="icon-btn" type="button" aria-label="Actions for jchen@northstar.example" data-toast="Invitation actions">{icon("ellipsis")}</button></td></tr>
        <tr><td><div class="cell-main">{icon("mail", "icon muted")}<span>taylor@northstar.example</span></div></td><td>Viewer</td><td class="muted">in 6 days</td><td class="num"><button class="icon-btn" type="button" aria-label="Actions for taylor@northstar.example" data-toast="Invitation actions">{icon("ellipsis")}</button></td></tr>
      </tbody>
    </table>
  </div>
</div>

<div data-panel-group="settings" data-panel="trust" class="tab-panel" hidden>
  <section class="card" aria-labelledby="tr-pub">
    <div class="card-head"><h2 class="card-title" id="tr-pub">Publish</h2></div>
    <div class="setting-row"><div class="setting-main"><div class="setting-name">Trust page is public</div></div><div class="setting-ctrl">{switch(True, "Trust page public")}</div></div>
    <div class="setting-row"><div class="setting-main"><div class="setting-name">Address</div></div><div class="setting-ctrl"><span class="mono muted">trust.northstar.health</span><a class="btn btn-sm" href="trust-page.html">Open page {icon("external")}</a></div></div>
    <div class="setting-row"><div class="setting-main"><div class="setting-name">Verified domain</div></div><div class="setting-ctrl"><span class="mono muted">northstar.example</span>{chip("Verified", "success", "circle-check")}</div></div>
  </section>
  <section class="card" style="margin-top:14px" aria-labelledby="tr-shown">
    <div class="card-head"><h2 class="card-title" id="tr-shown">Shown on the page</h2></div>
    <div class="setting-row"><div class="setting-main"><div class="setting-name">Programs</div></div><div class="setting-ctrl">{switch(True, "Programs")}</div></div>
    <div class="setting-row"><div class="setting-main"><div class="setting-name">Assessments completed</div></div><div class="setting-ctrl">{switch(True, "Assessments completed")}</div></div>
    <div class="setting-row"><div class="setting-main"><div class="setting-name">Verification checks</div><div class="setting-desc">36 of 36 checks shown as tested.</div></div><div class="setting-ctrl">{switch(True, "Verification checks")}</div></div>
    <div class="setting-row"><div class="setting-main"><div class="setting-name">Findings</div><div class="setting-desc">Never disclosed.</div></div><div class="setting-ctrl">{chip("Off", "neutral", "ban")}</div></div>
  </section>
</div>

<div data-panel-group="settings" data-panel="billing" class="tab-panel" hidden>
  <section class="card" aria-labelledby="bill-plan">
    <div class="card-head"><h2 class="card-title" id="bill-plan">Plan</h2><button class="btn btn-sm" type="button" data-toast="Opening billing portal">Manage billing</button></div>
    <div class="setting-row"><div class="setting-main"><div class="setting-name">Plan</div></div><div class="setting-ctrl">Team</div></div>
    <div class="setting-row"><div class="setting-main"><div class="setting-name">Renews</div></div><div class="setting-ctrl">1 Jan 2027</div></div>
    <div class="setting-row"><div class="setting-main"><div class="setting-name">Seats</div></div><div class="setting-ctrl">5 of 10</div></div>
    <div class="setting-row"><div class="setting-main"><div class="setting-name">Payment method</div></div><div class="setting-ctrl">Visa •••• 4242</div></div>
  </section>
</div>

<div data-panel-group="settings" data-panel="usage" class="tab-panel" hidden>
  <section class="card" aria-labelledby="use-title">
    <div class="card-head"><h2 class="card-title" id="use-title">This month</h2><span class="muted" style="font-size:12px">1–22 Dec 2026</span></div>
    <div class="setting-row"><div class="setting-main" style="flex:1"><div class="setting-name">Assessments</div><div class="meter" style="margin-top:7px;max-width:320px"><span style="width:18%"></span></div></div><div class="setting-ctrl num-val">18 of 100</div></div>
    <div class="setting-row"><div class="setting-main" style="flex:1"><div class="setting-name">Verification checks</div><div class="meter" style="margin-top:7px;max-width:320px"><span style="width:48%"></span></div></div><div class="setting-ctrl num-val">4,800 of 10,000</div></div>
    <div class="setting-row"><div class="setting-main" style="flex:1"><div class="setting-name">Reports</div><div class="meter" style="margin-top:7px;max-width:320px"><span style="width:24%"></span></div></div><div class="setting-ctrl num-val">6 of 25</div></div>
    <div class="setting-row"><div class="setting-main" style="flex:1"><div class="setting-name">Storage</div><div class="meter" style="margin-top:7px;max-width:320px"><span style="width:4%"></span></div></div><div class="setting-ctrl num-val">2.1 GB of 50 GB</div></div>
    <div class="setting-row"><div class="setting-main" style="flex:1"><div class="setting-name">AI discovery budget</div><div class="meter" style="margin-top:7px;max-width:320px"><span style="width:17%"></span></div></div><div class="setting-ctrl num-val">$4.20 of $25.00</div></div>
  </section>
</div>

<div data-panel-group="settings" data-panel="audit" class="tab-panel" hidden>
  <div class="toolbar">
    {select([("csv", "CSV", True), ("ndjson", "Splunk NDJSON", False)], attrs='aria-label="Export format"')}
    <button class="btn" type="button" data-toast="Audit export queued">{icon("download")} Export</button>
    <span class="spacer"></span>
    <span class="chip neutral">{icon("lock")} Append-only</span>
  </div>
  <div class="table-wrap table-scroll">
    <table class="table">
      <caption class="sr-only">Audit log</caption>
      <thead><tr><th scope="col">Time (UTC)</th><th scope="col">Actor</th><th scope="col">Action</th><th scope="col">Object</th><th scope="col">Outcome</th></tr></thead>
      <tbody>{audit_html}</tbody>
    </table>
  </div>
</div>

<div data-panel-group="settings" data-panel="models" class="tab-panel" hidden>
  <section class="card" aria-labelledby="mod-title">
    <div class="card-head"><h2 class="card-title" id="mod-title">Models</h2></div>
    <div class="setting-row"><div class="setting-main"><div class="setting-name">Default discovery model</div></div><div class="setting-ctrl"><span class="select-wrap"><select class="select" aria-label="Default discovery model" style="width:230px;height:32px;font-size:13px"><option>OpenCode · workspace default</option><option>OpenCode · BYOK</option></select>{icon("chevron-down")}</span></div></div>
    <div class="setting-row"><div class="setting-main"><div class="setting-name">Anthropic API key</div><div class="mono muted" style="font-size:12px;margin-top:2px">••••••••k4Q2</div></div><div class="setting-ctrl"><button class="btn btn-sm" type="button" data-toast="Replace key">Replace</button><button class="btn btn-sm btn-ghost" type="button" disabled title="Run run_8f2a1c is active">Remove</button></div></div>
    <div class="setting-row"><div class="setting-main"><div class="setting-name">OpenAI-compatible key</div></div><div class="setting-ctrl"><button class="btn btn-sm" type="button" data-toast="Set key">Set</button></div></div>
  </section>
</div>

<div data-panel-group="settings" data-panel="engines" class="tab-panel" hidden>
  <section class="card" aria-labelledby="eng-title">
    <div class="card-head"><h2 class="card-title" id="eng-title">Engines</h2></div>
    <div class="setting-row"><div class="setting-main"><div class="setting-name">Deterministic matrix</div><div class="setting-desc">Built-in · 1.14.0 · always on</div></div><div class="setting-ctrl">{switch(True, "Deterministic matrix", "disabled")}</div></div>
    <div class="setting-row"><div class="setting-main"><div class="setting-name">OpenCode</div><div class="setting-desc">AI discovery · 2.6.6</div></div><div class="setting-ctrl">{switch(True, "OpenCode")}</div></div>
    <div class="setting-row"><div class="setting-main"><div class="setting-name">OpenCode</div><div class="setting-desc">Optional discovery engine · 2.6.6</div></div><div class="setting-ctrl">{switch(False, "OpenCode")}</div></div>
  </section>
</div>

<div data-panel-group="settings" data-panel="logs" class="tab-panel" hidden>
  <div class="toolbar">
    {select([("", "All levels", True), ("info", "Info", False), ("warn", "Warn", False), ("error", "Error", False)], attrs='aria-label="Log level"')}
    <span class="spacer"></span>
    <button class="btn btn-sm" type="button" data-toast="Logs refreshed">{icon("refresh")} Refresh</button>
  </div>
  <div class="table-wrap table-scroll">
    <table class="table">
      <caption class="sr-only">Workspace logs</caption>
      <thead><tr><th scope="col">Time (UTC)</th><th scope="col">Level</th><th scope="col">Source</th><th scope="col">Message</th></tr></thead>
      <tbody>{logs_html}</tbody>
    </table>
  </div>
</div>
</div>

<dialog class="dialog" id="dlg-invite" aria-labelledby="dlg-invite-title">
  <div class="dialog-head"><h2 id="dlg-invite-title">Invite member</h2><button class="icon-btn" type="button" data-dialog-close aria-label="Close">{icon("x")}</button></div>
  <form data-demo-form="Invitation sent">
    <div class="dialog-body">
      <div class="field"><label class="label" for="inv-email">Email</label><input class="input" id="inv-email" type="email" placeholder="name@northstar.example"></div>
      <div class="field"><label class="label" for="inv-role">Role</label><span class="select-wrap full"><select class="select" id="inv-role"><option selected>Analyst</option><option>Admin</option><option>Viewer</option></select>{icon("chevron-down")}</span></div>
    </div>
    <div class="dialog-foot"><button class="btn" type="button" data-dialog-close>Cancel</button><button class="btn btn-primary" type="submit">Send invitation</button></div>
  </form>
</dialog>
<dialog class="dialog" id="dlg-delete" role="alertdialog" aria-labelledby="dlg-delete-title">
  <div class="dialog-head"><h2 id="dlg-delete-title">Delete workspace?</h2><button class="icon-btn" type="button" data-dialog-close aria-label="Close">{icon("x")}</button></div>
  <div class="dialog-body">
    <p class="muted" style="font-size:13px;margin-bottom:12px">This removes 3 environments, 18 assessments, 12 findings and 6 reports. Type <span class="mono" style="color:var(--text)">northstar</span> to confirm.</p>
    <label class="label" for="del-confirm">Workspace name</label><input class="input" id="del-confirm" placeholder="northstar">
  </div>
  <div class="dialog-foot"><button class="btn" type="button" data-dialog-close>Cancel</button><button class="btn btn-danger" type="button" data-dialog-close data-toast="Typed confirmation required in full app">Delete workspace</button></div>
</dialog>'''
    return shell("settings", body, "Settings")

# ---------- 12. Mobile demo ----------
def page_mobile():
    return '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Mobile · 1Above Security mockups</title>
<link rel="stylesheet" href="styles.css">
</head>
<body class="doc-body">
<a class="skip-link" href="#content">Skip to content</a>
<main class="mobile-page" id="content">
  <div class="mobile-head">
    <div>
      <a class="back" href="index.html"><svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 12H4"/><path d="m10 6-6 6 6 6"/></svg> Gallery</a>
      <h1>Mobile · 390 × 844</h1>
    </div>
    <div style="display:flex;gap:10px;font-size:12.5px;color:var(--text-2);flex-wrap:wrap">
      <span>Same pages and CSS media queries</span>
      <span>·</span>
      <span>Sidebar becomes a drawer</span>
      <span>·</span>
      <span>Finding rows become records</span>
    </div>
  </div>
  <div class="phones">
    <div class="phone-wrap">
      <div class="phone-label"><b>Home</b><span>home.html · 390 × 844</span></div>
      <div class="phone-frame"><div class="phone"><iframe src="home.html" title="Home at 390 pixels" loading="eager"></iframe></div></div>
    </div>
    <div class="phone-wrap">
      <div class="phone-label"><b>Findings</b><span>findings.html · 390 × 844</span></div>
      <div class="phone-frame"><div class="phone"><iframe src="findings.html" title="Findings at 390 pixels" loading="eager"></iframe></div></div>
    </div>
  </div>
  <div class="state-list" style="justify-content:center;margin-top:18px">
    <a class="btn btn-sm" href="home.html">Open Home full screen</a>
    <a class="btn btn-sm" href="findings.html">Open Findings full screen</a>
    <a class="btn btn-sm btn-ghost" href="index.html">Back to gallery</a>
  </div>
</main>
<script src="app.js"></script>
</body>
</html>'''

# ---------- 13. Gallery index ----------
PRIMARY_SHOTS = [
    ("home", "Home", "home.html", "Composer and the five-step Get started checklist at 0 of 5. Send enables with input and routes to the wizard.", []),
    ("dashboard", "Dashboard", "dashboard.html", "Six transparent KPIs, Findings Over Time with All / Deterministic / Continuous / AI leads tabs, Open by Severity, activity heatmap, recent assessments and Healthcare Watch provenance.", [("command-palette", "Command palette")]),
    ("assessment-wizard", "Assessment wizard", "assessment-wizard.html", "Six assessment-type cards and a four-step wizard: Targets, Environment / Source, Context, Review &amp; Launch, with signed authorization and MCP setup.", [("assessment-wizard-review", "Review &amp; Launch step")]),
    ("live-assessment", "Live assessment", "live-assessment.html", "Stage run map, three agent cards, approval banner with note, transcript and HTTP tool cards, steer input, Stop / Kill dialogs, budget paused state and polling chip.", []),
    ("findings", "Findings", "findings.html", "Severity summary, status tabs, search and filters, List / Board views and bulk selection. Leads stay separate from findings and reports.", [("findings-board", "Board view")]),
    ("finding-detail", "Finding detail", "finding-detail.html", "Exact five-step confirmation checklist with Confirmed outcome, request and response evidence with marker legend, policy rule, facts rail, proposed fix diff and retest history.", []),
    ("vendor-network", "Vendor Network", "vendor-network.html", "Vendor domains table, Request authorization dialog and vendor approval view with vendor-confidential finding badge.", [("vendor-network-dialog", "Request authorization dialog")]),
    ("knowledge", "Knowledge", "knowledge.html", "Custom knowledge cards with HIPAA mapping chips, Internal, Skills and Connected sources tabs, plus the Add knowledge modal.", [("knowledge-dialog", "Add knowledge modal")]),
    ("supply-chain", "Supply Chain", "supply-chain.html", "Metric cards, SBOM coverage, dependency risks with reachable usage and provenance / gap chips; Devices &amp; firmware tab matches CISA ICS and NVD advisories by CPE.", [("supply-chain-devices", "Devices &amp; firmware view")]),
    ("api-access", "API Access", "api-access.html", "Tokens, Webhooks and MCP tabs. New token dialog with grouped scopes and live count; webhook event checklist and deliveries; MCP URLs and client cards.", [("api-access-webhooks", "Webhooks &amp; deliveries"), ("api-access-mcp", "MCP tab"), ("api-access-new-token", "New token dialog"), ("api-access-webhook-dialog", "New webhook dialog")]),
    ("trust-page", "Trust page", "trust-page.html", "Public vendor trust page: verification coverage, checks tested, zero findings disclosed and the exact legal notice. No certification claims.", []),
    ("settings", "Settings", "settings.html", "Nine tabs in card-row style: General, Members, Trust page, Billing, Usage, Audit, Models, Engines and Logs, plus a danger zone with typed confirmation.", [("settings-members", "Members"), ("settings-trust-page", "Trust page settings"), ("settings-models", "Models"), ("settings-audit", "Audit")]),
    ("mobile", "Mobile responsive demo", "mobile.html", "Home and Findings at 390 × 844 using the same CSS media queries. Sidebar becomes a drawer and findings rows become records; includes true mobile screenshots.", [("home-mobile", "Home at 390 px"), ("findings-mobile", "Findings at 390 px")]),
]

EXTRA_SHOTS = [
    ("vendor-network-dialog", "Request authorization dialog", "Domains, contact, subdomains, confidentiality terms and optional BAA reference. Send enables when terms are accepted."),
    ("knowledge-dialog", "Add knowledge modal", "Type, scope, title, description, policy mapping and synthetic-data check."),
    ("supply-chain-devices", "Devices &amp; firmware", "Device, firmware, CPE, CISA ICS / NVD advisory, severity and status."),
    ("api-access-webhooks", "Webhooks", "Endpoints, health, deliveries and resend."),
    ("api-access-mcp", "MCP", "Server URL, core profile URL, OAuth rules and client cards."),
    ("api-access-new-token", "New token", "Eight scope groups, 10 of 24 selected, Defaults / All / None."),
    ("api-access-webhook-dialog", "New webhook", "Endpoint URL and 11-event checklist with short descriptions."),
    ("settings-members", "Members", "Members table, pending invitations and invite dialog."),
    ("settings-trust-page", "Trust page settings", "Publish switch, shown sections, verified domain and link to the public page."),
    ("settings-models", "Models", "Default model and BYOK keys masked to last four; Remove disabled while a run is active."),
    ("settings-audit", "Audit", "Append-only table with CSV / Splunk NDJSON export."),
    ("assessment-wizard-review", "Review &amp; Launch", "Signed authorization facts, checks, limits and legal notice."),
    ("findings-board", "Findings board", "Confirmed, Reported, Fixed and Retest passed columns; no leads."),
    ("command-palette", "Command palette", "Grouped actions, pages, environments and findings with keyboard hints."),
    ("home-mobile", "Home at 390 × 844", "True mobile viewport: menu, workspace, composer and Get started."),
    ("findings-mobile", "Findings at 390 × 844", "True mobile viewport: status tabs wrap, rows become record cards."),
]

EXTRA_LINK_PARAMS = {
    "vendor-network-dialog": "?dialog=request",
    "knowledge-dialog": "?dialog=add-knowledge",
    "supply-chain-devices": "?tab=devices",
    "api-access-webhooks": "?tab=webhooks",
    "api-access-mcp": "?tab=mcp",
    "api-access-new-token": "?dialog=dlg-token",
    "api-access-webhook-dialog": "?tab=webhooks&dialog=dlg-webhook",
    "settings-members": "?tab=members",
    "settings-trust-page": "?tab=trust",
    "settings-models": "?tab=models",
    "settings-audit": "?tab=audit",
    "assessment-wizard-review": "?step=4",
    "findings-board": "?tab=board",
    "command-palette": "?palette=1",
}

def page_index():
    cards = ""
    for name, title, file, desc, extras in PRIMARY_SHOTS:
        links = f'<a href="{file}">Open mockup</a>'
        for ename, elabel in extras:
            if ename in ("home-mobile", "findings-mobile"):
                href = file
            else:
                href = file + EXTRA_LINK_PARAMS.get(ename, "")
            links += f' <a href="{href}">{elabel}</a>'
        cards += f'''<article class="shot-card">
  <a class="shot-thumb" href="{file}" aria-label="Open {title} mockup"><img src="screenshots/{name}.png" alt="{title} mockup screenshot" loading="lazy"></a>
  <div class="shot-info">
    <div class="shot-title-row"><h2 class="shot-title">{title}</h2><span class="shot-file">{file}</span></div>
    <p class="shot-desc">{desc}</p>
    <div class="shot-links">{links}</div>
  </div>
</article>'''

    extra_cards = ""
    for name, title, desc in EXTRA_SHOTS:
        extra_cards += f'''<article class="shot-card">
  <a class="shot-thumb" href="screenshots/{name}.png" aria-label="Open {title} screenshot"><img src="screenshots/{name}.png" alt="{title} screenshot" loading="lazy"></a>
  <div class="shot-info">
    <div class="shot-title-row"><h2 class="shot-title" style="font-size:13px">{title}</h2><span class="shot-file">{name}.png</span></div>
    <p class="shot-desc">{desc}</p>
  </div>
</article>'''

    swatches = [
        ("Background", "#0a0a0a"), ("Sidebar / cards", "#171717"), ("Muted", "#262626"),
        ("Text", "#fafafa"), ("Muted text", "#a1a1a1"), ("Border", "rgba(255,255,255,.1)"),
        ("Primary pill", "#e5e5e5"),
    ]
    swatch_html = "".join(f'<span class="swatch"><i style="background:{c}"></i><span>{n} · <span class="mono">{html_escape(c)}</span></span></span>' for n, c in swatches)

    status_demo = " ".join([
        status_chip("run", "not-clean"), status_chip("run", "running"), status_chip("run", "clean"),
        status_chip("auth", "valid"), status_chip("auth", "expired"),
        status_chip("finding", "confirmed"), status_chip("finding", "reported"),
        status_chip("finding", "fixed"), status_chip("finding", "retest-passed"),
    ]) + " " + " ".join(sev_chip(s) for s in ["critical", "high", "medium", "low"])

    body = f'''
<div class="doc-head">
  <div>
    <div style="display:flex;align-items:center;gap:10px;margin-bottom:10px">
      <span class="ws-mark" aria-hidden="true">1A</span>
      <span style="font-size:13px;font-weight:600">1Above Security · Healthcare UI mockups</span>
    </div>
    <h1>Clickable mockup gallery</h1>
    <p class="lede">1Above Security healthcare access-verification workspace: near-black surfaces, white pill primary actions, compact tables, inline SVG icons, synthetic data only. Every page is a static HTML file with shared CSS and minimal JavaScript; no external fonts, CDNs or network requests.</p>
  </div>
  <div class="head-actions" style="align-items:center">
    <a class="btn" href="home.html">Open Home</a>
    <a class="btn btn-primary" href="assessment-wizard.html">Start assessment flow</a>
  </div>
</div>

<div class="state-list" style="margin-bottom:22px">
  <a class="chip neutral" href="#pages">13 pages</a>
  <a class="chip neutral" href="#states">16 extra states</a>
  <a class="chip neutral" href="#design-notes">Design notes</a>
  <a class="chip neutral" href="#files">Files &amp; how to open</a>
</div>

<h2 class="section-head" id="pages" style="margin-top:0"><span>Pages</span><span class="muted" style="font-size:12px">1440 × 900 screenshots · click any card to open the live page</span></h2>
<div class="doc-grid">
{cards}
</div>

<h2 class="section-head" id="states" style="margin-top:34px"><span>More states</span><span class="muted" style="font-size:12px">dialogs, tabs, board and mobile screenshots</span></h2>
<div class="doc-grid four">
{extra_cards}
</div>

<h2 class="section-head" id="design-notes" style="margin-top:34px"><span>Design notes</span></h2>
<div class="notes-grid">
  <section class="note-card">
    <h3>Visual system</h3>
    <div class="swatches" style="margin-bottom:10px">{swatch_html}</div>
    <ul>
      <li>10px card radius; 7–8px inputs and small buttons; 999px primary pill and chips.</li>
      <li>Geist with system sans fallback; Geist Mono with system monospace for paths, hashes, HTTP and code.</li>
      <li>Lucide-like inline SVG line icons, 16px grid, no external icon font or image.</li>
      <li>No gradients, glass, glow, third-party logos or third-party assets.</li>
    </ul>
  </section>
  <section class="note-card">
    <h3>Status &amp; severity</h3>
    <div class="state-list" style="margin-bottom:10px">{status_demo}</div>
    <ul>
      <li>Every status is colour + icon shape + one word; greyscale keeps the word and icon.</li>
      <li>Filled chips only for action-needed states (Not clean, blocking Expired, header Confirmed); calm states stay quiet.</li>
      <li>Severity colour appears only in severity chips, summary dots and chart bars; order is Critical, High, Medium, Low.</li>
      <li>At most six distinct status kinds per screen; severity chips are not status kinds.</li>
    </ul>
  </section>
  <section class="note-card">
    <h3>Interaction &amp; accessibility</h3>
    <ul>
      <li>Semantic landmarks, skip link, one h1 per page, 2px focus-visible ring, native buttons and links.</li>
      <li>Tabs support click and arrow keys; dialogs are native modal dialogs with Esc, backdrop close and focus return.</li>
      <li>Command palette opens from Find or ⌘K / Ctrl+K with filter and arrow keys; URL params restore tab, dialog, wizard step and palette.</li>
      <li>Reduced motion stops the running spinner and transitions; mobile drawer, bulk selection bar, scope counter and approval actions are live.</li>
    </ul>
  </section>
  <section class="note-card">
    <h3>Content rules (glance audit)</h3>
    <ul>
      <li>One leader per screen; text is content, not explanation. No helper paragraphs under headings.</li>
      <li>Nothing said twice: location is named by the active nav or back link; zeros are hidden except trust-page disclosures.</li>
      <li>Empty states are one line plus one action; helper lines exist only for format or real consequences.</li>
      <li>Trust page carries the exact notice <b>Not a legal opinion. Not a HIPAA certification.</b> and makes no certification claims.</li>
    </ul>
  </section>
  <section class="note-card">
    <h3>Healthcare product mapping</h3>
    <ul>
      <li>Assessments replace pentests; Findings replace issues; Continuous replaces PR reviews; Environments &amp; Assets replaces domains.</li>
      <li>Access Matrix, FHIR &amp; SMART, Source Review, Vendor Assessment, Continuous and Device / Protocol assessment types.</li>
      <li>Five-step confirmation names are exact and outcome Confirmed is a chip, never a sixth row.</li>
      <li>Leads stay on a separate route and never appear in findings tables, boards or reports.</li>
    </ul>
  </section>
  <section class="note-card">
    <h3>Limitations</h3>
    <ul>
      <li>Static front-end mockups only; no backend, real authentication, live feeds or network calls.</li>
      <li>All patient, clinician, vendor and finding records are synthetic. Timestamps and counts are fixed sample data.</li>
      <li>Nav items without a page show a short toast; a few filter selects are visual only.</li>
      <li>Geist falls back to the system sans when not installed; screenshots use the macOS system stack.</li>
    </ul>
  </section>
</div>

<h2 class="section-head" id="files" style="margin-top:34px"><span>Files &amp; how to open</span></h2>
<div class="note-card">
  <ul>
    <li><span class="mono">index.html</span> — this gallery; <span class="mono">styles.css</span> — tokens and components; <span class="mono">app.js</span> — tabs, dialogs, palette, wizard, filters and toasts.</li>
    <li><span class="mono">build.py</span> — regenerates the static HTML pages; <span class="mono">capture.mjs</span> — captures PNG screenshots through Chrome DevTools Protocol; <span class="mono">README.md</span> — open and coverage notes.</li>
    <li>Open directly: double-click <span class="mono">index.html</span>, or serve locally: <span class="mono">python3 -m http.server 8765 --bind 127.0.0.1 --directory mockups</span> and open <span class="mono">http://127.0.0.1:8765/index.html</span>.</li>
    <li>Regenerate pages: <span class="mono">python3 mockups/build.py</span>. Recapture screenshots: start the local server, then <span class="mono">node mockups/capture.mjs</span>.</li>
  </ul>
</div>
<p class="pub-foot" style="margin-top:22px"><span>Synthetic data only. No external network requests.</span><span>1Above Security · 22 Dec 2026</span></p>'''

    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Healthcare UI mockup gallery · 1Above Security</title>
<link rel="stylesheet" href="styles.css">
</head>
<body class="doc-body">
<a class="skip-link" href="#content">Skip to content</a>
<main class="doc-main" id="content">
{body}
</main>
<script src="app.js"></script>
</body>
</html>'''

# ---------- Registry / main ----------
PAGES = {
    "home.html": ("Home", page_home),
    "dashboard.html": ("Dashboard", page_dashboard),
    "assessment-wizard.html": ("New assessment", page_wizard),
    "live-assessment.html": ("Live assessment", page_live),
    "findings.html": ("Findings", page_findings),
    "finding-detail.html": ("Patient B record readable by patient A", page_finding_detail),
    "vendor-network.html": ("Vendor Network", page_vendor),
    "knowledge.html": ("Knowledge", page_knowledge),
    "supply-chain.html": ("Supply Chain", page_supply),
    "api-access.html": ("API Access", page_api),
    "trust-page.html": ("Northstar Health Trust Center", page_trust),
    "settings.html": ("Settings", page_settings),
    "mobile.html": ("Mobile", page_mobile),
    "index.html": ("Healthcare UI mockup gallery", page_index),
}

if __name__ == "__main__":
    for fname, (title, fn) in PAGES.items():
        (OUT / fname).write_text(fn(), encoding="utf-8")
        print("wrote", fname)
