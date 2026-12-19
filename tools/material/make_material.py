#!/usr/bin/env python3
"""Generate Prompt Desk's Material 3 view (material.html) from index.html.

Same code and the same drafts as the ink view; only the skin changes:
  * Material Web 2.5.0 components (buttons, text fields, checkbox), bundled into vendor/material-web-2.5.0.js
  * Material 3 colour tokens: tonal-spot scheme from seed #3b6a7a at contrast level 0.25 (text ~16:1)
  * Material Symbols (Rounded) icons, Roboto Flex for the interface, Literata kept for the manuscript
Run:  python3 make_material.py index.html tokens.json symbols_dir > material.html
Deterministic: run again whenever index.html changes.
"""
import sys, re, json, os
src, tok_path, sym_dir = sys.argv[1], sys.argv[2], sys.argv[3]
s = open(src, encoding="utf-8").read()
T = json.load(open(tok_path))
def need(cond, msg):
    if not cond: sys.exit("make_material: " + msg)
def R(a, b, n=1):
    global s
    c = s.count(a); need(c == n, f"anchor count {c}!={n}: {a[:70]!r}")
    s = s.replace(a, b)

# ---- 1. title, fonts, Material Web bundle ----
R("<title>Prompt Desk</title>", "<title>Prompt Desk · Material</title>")
s, _n = re.subn(r'<meta name="claude:search" content="[^"]*">', '<meta name="claude:search" content="The Material 3 view of Prompt Desk, a writing-prompt dashboard: generate prompts from a situation, place and feeling, then write against a countdown with research, editor\'s notes and ink illustrations. Same drafts as the ink view, in Google\'s Material Design 3 style.">', s, count=1)
need(_n == 1, "search meta")
R('<style id="desk-fonts">', '<link href="https://fonts.googleapis.com/css2?family=Roboto+Flex:opsz,wght@8..144,400;8..144,500;8..144,600&display=swap" rel="stylesheet">\n<script src="vendor/material-web-2.5.0.js"></script>\n<style id="desk-fonts">')

# ---- 2. Material 3 tokens + component styling (appended after the main stylesheet, so it wins) ----
def block(d): return ";".join(f"--md-sys-color-{k}:{v}" for k, v in d.items() if not k.startswith("x-"))
L, D = T["L"], T["D"]
m3 = f"""
<style id="m3">
/* Material 3 view. Colours: tonal-spot scheme from #3b6a7a, contrast level 0.25 (body text ~16:1 light, ~16:1 dark, never pure white on black). */
:root{{{block(L)};--x-keep:{L['x-keep']};--x-keep-c:{L['x-keep-container']};--x-warn:{L['x-warn']};--x-warn-c:{L['x-warn-container']};color-scheme:light}}
@media (prefers-color-scheme: dark){{:root:not([data-theme="light"]){{{block(D)};--x-keep:{D['x-keep']};--x-keep-c:{D['x-keep-container']};--x-warn:{D['x-warn']};--x-warn-c:{D['x-warn-container']};color-scheme:dark}}}}
:root[data-theme="dark"]{{{block(D)};--x-keep:{D['x-keep']};--x-keep-c:{D['x-keep-container']};--x-warn:{D['x-warn']};--x-warn-c:{D['x-warn-container']};color-scheme:dark}}
:root,:root[data-theme]{{
  --paper:var(--md-sys-color-surface);--surface:var(--md-sys-color-surface-container-low);--ink:var(--md-sys-color-on-surface);
  --muted:var(--md-sys-color-on-surface-variant);--rule:var(--md-sys-color-outline-variant);
  --pencil:var(--md-sys-color-primary);--pencil-soft:color-mix(in srgb,var(--md-sys-color-primary) 11%,var(--md-sys-color-surface));
  --cut:var(--md-sys-color-error);--cut-soft:var(--md-sys-color-error-container);
  --keep:var(--x-keep);--keep-soft:var(--x-keep-c);--warn:var(--x-warn);--warn-soft:var(--x-warn-c);--seal:var(--md-sys-color-primary);--on-seal:var(--md-sys-color-on-primary);--seal-soft:var(--md-sys-color-primary-container);--panel:var(--md-sys-color-surface-container);--sec:var(--md-sys-color-tertiary);
  --font-ui:"Roboto Flex","Roboto",system-ui,sans-serif;--font-display:"Roboto Flex","Roboto",system-ui,sans-serif;
  --md-ref-typeface-brand:"Roboto Flex";--md-ref-typeface-plain:"Roboto Flex";--r:12px}}
body{{background-image:none;font-size:15px;letter-spacing:.01em}}
.brand::before{{content:none}}
.brand{{font:500 22px/28px var(--font-ui);letter-spacing:0}}
.top{{background:var(--md-sys-color-surface-container);border-bottom:0;min-height:64px}}
h1,h2,h3,.panel h2,.home h2,.drafts h2,.options h2,.spec h3,.card h3,.mbox h2{{font-family:var(--font-ui);font-weight:500;letter-spacing:0}}
.home h2,.panel h2{{font-size:24px;line-height:32px}} .card h3{{font-size:20px;line-height:28px}}
#editor h1{{font-family:var(--font-body);font-weight:600}}
.panel,.cont,.card{{background:var(--md-sys-color-surface-container-low);border:0;border-radius:12px;box-shadow:0 1px 2px rgba(0,0,0,.18),0 1px 3px 1px rgba(0,0,0,.08)}}
.drow{{background:var(--md-sys-color-surface-container-lowest);border:1px solid var(--md-sys-color-outline-variant);border-radius:12px}}
.palmenu{{display:none}}
.right{{border-radius:16px;border:0;box-shadow:0 2px 6px 2px rgba(0,0,0,.15),0 1px 2px rgba(0,0,0,.3)}}
.railopen{{background:var(--md-sys-color-secondary-container);color:var(--md-sys-color-on-secondary-container);border:0;border-radius:16px;min-height:48px}}
.chip{{border-radius:8px;font:500 13px/18px var(--font-ui);padding:3px 10px;letter-spacing:.01em}}
.chip.alt{{background:transparent;border:1px solid var(--md-sys-color-outline-variant)}}
.cont .kicker,.spec .kicker,.spec .h4{{color:var(--md-sys-color-primary);text-transform:none;letter-spacing:.01em;font-size:14px}}
/* tabs: M3 primary tabs */
.top .tab,.rtabs .tab{{border-radius:0;background:transparent;color:var(--md-sys-color-on-surface-variant);font:500 14px/20px var(--font-ui);padding:12px 16px}}
.top .tab[aria-current="true"],.rtabs .tab[aria-current="true"]{{color:var(--md-sys-color-primary);box-shadow:inset 0 -3px 0 var(--md-sys-color-primary);background:transparent}}
.top .tab:hover,.rtabs .tab:hover{{background:color-mix(in srgb,var(--md-sys-color-on-surface) 8%,transparent)}}
/* segmented buttons */
.seg{{border:1px solid var(--md-sys-color-outline);border-radius:20px;overflow:hidden;background:transparent}}
.seg button{{min-height:40px;padding:0 14px;font:500 14px var(--font-ui);color:var(--md-sys-color-on-surface)}}
.seg button[aria-pressed="true"]{{background:color-mix(in srgb,var(--md-sys-color-primary) 16%,var(--md-sys-color-surface));color:var(--md-sys-color-on-surface)}}
/* native buttons that stay native (toolbar, menus) */
.tb{{border-radius:20px;min-width:40px;min-height:40px;color:var(--md-sys-color-on-surface-variant)}}
.tb:hover{{background:color-mix(in srgb,var(--md-sys-color-on-surface) 8%,transparent)}}
.tb.on{{background:var(--md-sys-color-secondary-container);color:var(--md-sys-color-on-secondary-container)}}
.toolbar{{background:var(--md-sys-color-surface-container-low);border-bottom:0}}
.brief,.clock{{background:var(--md-sys-color-surface-container-low)}}
details.menu .mlist{{border:0;border-radius:4px;background:var(--md-sys-color-surface-container);box-shadow:0 2px 6px 2px rgba(0,0,0,.15),0 1px 2px rgba(0,0,0,.3);padding:8px 0}}
.mi{{border-radius:0;padding:10px 16px;min-height:48px}}
.mi:hover{{background:color-mix(in srgb,var(--md-sys-color-on-surface) 8%,transparent)}}
details.menu > summary.btn{{border-radius:20px;border:1px solid var(--md-sys-color-outline);background:transparent;color:var(--md-sys-color-primary);font:500 14px var(--font-ui);padding:8px 16px}}
/* dialogs and snackbar */
.modal{{background:color-mix(in srgb,var(--md-sys-color-scrim) 32%,transparent)}}
.mbox{{background:var(--md-sys-color-surface-container-high);border:0;border-radius:28px;padding:24px}}
.mbox h2{{font-size:24px;line-height:32px;margin-bottom:16px}}
.toast{{background:var(--md-sys-color-inverse-surface);color:var(--md-sys-color-inverse-on-surface);border-radius:4px;left:24px;transform:none;padding:14px 16px;font-size:14px}}
/* native fields that stay native */
.field input,.field textarea,.field select,select,textarea,input[type="text"],input[type="url"],input[type="number"]{{border-radius:4px;border:1px solid var(--md-sys-color-outline);background:transparent;color:var(--md-sys-color-on-surface)}}
input:focus-visible,select:focus-visible,textarea:focus-visible{{outline:2px solid var(--md-sys-color-primary);outline-offset:-1px}}
/* Material Web components */
md-filled-button,md-outlined-button,md-text-button,md-filled-tonal-button{{--md-sys-typescale-label-large-font:"Roboto Flex";vertical-align:middle}}
.mbtn.small{{--md-filled-button-container-height:36px;--md-outlined-button-container-height:36px;--md-text-button-container-height:36px;--md-filled-tonal-button-container-height:36px}}
.mbtn.big{{--md-filled-button-container-height:48px;--md-filled-button-label-text-size:16px}}
.mbtn.danger{{--md-text-button-label-text-color:var(--md-sys-color-error);--md-text-button-hover-label-text-color:var(--md-sys-color-error);--md-outlined-button-label-text-color:var(--md-sys-color-error)}}
.mbtn .ic{{width:18px;height:18px}}
.row3 md-outlined-text-field{{width:100%}}
md-outlined-text-field{{--md-outlined-text-field-container-shape:4px}}
.donebox md-checkbox{{flex:0 0 auto;margin-top:2px}}
.viewswitch{{color:var(--md-sys-color-primary);font:500 14px var(--font-ui);text-decoration:none;padding:8px 12px;border-radius:20px}}
.viewswitch:hover{{background:color-mix(in srgb,var(--md-sys-color-primary) 8%,transparent)}}
.acctwarn{{background:var(--md-sys-color-error-container);color:var(--md-sys-color-on-error-container);padding:12px 20px;font-size:14px}}
.acctwarn a{{color:inherit;font-weight:600}}
@media (max-width:760px){{.top{{gap:4px;padding:6px 10px}} .brand{{font-size:18px}} .top .tab{{padding:10px 8px}} .viewswitch{{padding:8px 6px}} #saveBtn{{--md-outlined-button-container-height:34px;--md-outlined-button-leading-space:12px;--md-outlined-button-trailing-space:12px}}}}
</style>"""
R("</style>\n</head>", "</style>" + m3 + "\n</head>")

# ---- 3. Material Web buttons ----
KIND = lambda cls: ("md-filled-button" if "primary" in cls.split() else
                    "md-text-button" if ("ghost" in cls.split()) else
                    "md-outlined-button")
pat = re.compile(r'<button class="btn((?: [\w-]+)*)"((?:=>|[^>])*?)>(.*?)</button>', re.S)
def sub(m):
    cls = m.group(1).split(); tag = KIND(" ".join(cls))
    keep = " ".join(c for c in cls if c not in ("primary", "ghost"))
    return f'<{tag} class="mbtn {keep}".strip(){m.group(2)}>{m.group(3)}</{tag}>'.replace('".strip()', '"').replace('class="mbtn "', 'class="mbtn"')
before = s.count('<button class="btn')
s, n = pat.subn(sub, s)
need(n == before and '<button class="btn' not in s, f"converted {n} of {before} buttons")
for t in ("md-filled-button", "md-outlined-button", "md-text-button"):
    need(s.count("<" + t) == s.count("</" + t + ">"), f"unbalanced {t}")
# focus trap and lookups that expect native buttons
R('m.querySelectorAll("button:not([disabled]),a[href],input,select,textarea")', 'm.querySelectorAll("button:not([disabled]),md-filled-button:not([disabled]),md-outlined-button:not([disabled]),md-text-button:not([disabled]),a[href],input,select,textarea")')

# ---- 4. text fields and checkbox ----
for fid, lab in (("in-sit", "Situation"), ("in-loc", "Location"), ("in-emo", "Emotion")):
    m = re.search(r'<div class="field"><label for="%s">%s</label><input id="%s" type="text" autocomplete="off" placeholder="([^"]*)"></div>' % (fid, lab, fid), s)
    need(m, "field " + fid)
    s = s.replace(m.group(0), f'<md-outlined-text-field id="{fid}" label="{lab}" placeholder="{m.group(1)}" autocomplete="off"></md-outlined-text-field>')
R('<input type="checkbox" id="doneFlag" ${draft.doneFlag ? "checked" : ""} ${draft.complete ? "disabled" : ""}>',
  '<md-checkbox id="doneFlag" touch-target="wrapper" aria-label="Ready for review" ${draft.doneFlag ? "checked" : ""} ${draft.complete ? "disabled" : ""}></md-checkbox>')

# ---- 5. Material Symbols (Rounded) instead of Phosphor ----
SYM = {"hourglass":"hourglass","bolt":"bolt","plusclock":"more_time","plus":"add","flag":"flag","archive":"inventory_2",
       "calendar":"calendar_today","start":"play_arrow","check":"check","lock":"lock","pen":"edit","pause":"pause","play":"play_arrow",
       "reset":"restart_alt","clock":"schedule","para":"format_paragraph","quote":"format_quote","bold":"format_bold","italic":"format_italic",
       "under":"format_underlined","ul":"format_list_bulleted","ol":"format_list_numbered","undo":"undo","redo":"redo","focus":"fullscreen_exit",
       "spark":"casino","help":"help","x":"close","panel":"right_panel_open","chev":"keyboard_arrow_down"}
def sym(n):
    t = open(os.path.join(sym_dir, n + ".svg")).read()
    return re.search(r"<svg[^>]*>(.*)</svg>", t, re.S).group(1)
sprite = "\n".join(f'  <symbol id="i-{k}" viewBox="0 -960 960 960" fill="currentColor">{sym(v)}</symbol>' for k, v in SYM.items())
s, n = re.subn(r'  <!-- Phosphor Icons \(Light\), MIT License -->\n(?:  <symbol[^\n]*\n)+', "  <!-- Material Symbols Rounded, Apache-2.0 -->\n" + sprite + "\n", s, count=1)
need(n == 1, "icon sprite")

# ---- 6. view switch, and a warning if this page can't reach the account ----
R('<a class="viewswitch" href="material.html" title="Same drafts in Google\'s Material Design 3 style">Material view</a>', '<a class="viewswitch" href="index.html" title="Back to the desk view (same drafts)">Desk view</a>')
R('<main>', '<div class="acctwarn" id="acctWarn" hidden>This view can\'t reach your account, so anything you write here saves only in this browser. <a href="index.html">Go back to the desk view</a> to keep writing in your account.</div>\n<main>')
R('let storeKind = "browser";', 'let storeKind = "browser";\nsetTimeout(() => { const w = document.getElementById("acctWarn"); if (w) w.hidden = storeKind === "account"; }, 12000);')
print(s, end="")
