"""kait card: a Claude Code window in kait's own black-red theme (palette.ts / themes/kait.json), in Overdrive."""
import random

from common import *  # noqa: F401,F403

# kait's palette, straight from the plugin
KT = {"bg": "#0b0505", "bar": "#1c0c0c", "red": "#e0262b", "hot": "#ff4a3d", "ember": "#ff6a3d", "deep": "#8c0d18",
      "dark": "#3a0a0e", "line": "#4d1a1a", "text": "#eddcdc", "dim": "#8c6b6b", "warn": "#ffb020", "empty": "#3a1717",
      "border": "#7d1a1a", "borderHi": "#d32f2f"}
# the pixel logo, same glyphs and row colours as hooks/pixel.ts
KT_GLYPHS = {
    "K": ["X...X", "X..X.", "X.X..", "XX...", "X.X..", "X..X.", "X...X"],
    "A": [".XXX.", "X...X", "X...X", "XXXXX", "X...X", "X...X", "X...X"],
    "I": ["XXXXX", "..X..", "..X..", "..X..", "..X..", "..X..", "XXXXX"],
    "T": ["XXXXX", "..X..", "..X..", "..X..", "..X..", "..X..", "..X.."],
}
KT_ROWS = ["#ff5a4a", "#ff3b30", "#f0262b", "#d81e28", "#b8141f", "#9a0f1a", "#7c0b15"]
KT_SHADOW = "#2e070b"
F = "cascadia"


def _logo(x0, y0, px):
    cells, shadow = [], []
    for li, ch in enumerate("KAIT"):
        g = KT_GLYPHS[ch]
        for y in range(7):
            for x in range(5):
                if g[y][x] == "X":
                    cx, cy = x0 + (li * 7 + x) * px, y0 + y * px
                    cells.append((cx, cy, KT_ROWS[y]))
                    shadow.append((cx + px, cy + px))
    sh = "".join(f'<rect x="{fmt(x)}" y="{fmt(y)}" width="{px}" height="{px}"/>' for x, y in shadow)
    body = "".join(f'<rect x="{fmt(x)}" y="{fmt(y)}" width="{px - .6}" height="{px - .6}" fill="{c}"/>' for x, y, c in cells)
    glow = "".join(f'<rect x="{fmt(x)}" y="{fmt(y)}" width="{px}" height="{px}"/>' for x, y, _ in cells)
    return sh, body, glow


def _tongue(cx, base, w, h, px, rng):
    """A pixel flame tongue: columns of blocks with a peaked, ragged profile."""
    cols = max(3, int(w / px))
    out = []
    for i in range(cols):
        t = (i + .5) / cols
        prof = (1 - abs(t - .5) * 2) ** 1.4
        ch = max(px, round(h * prof * rng.uniform(.75, 1.05) / px) * px)
        x = cx - w / 2 + i * px
        out.append(f"M{fmt(x)},{fmt(base)}h{px}v{fmt(-ch)}h{-px}z")
    return "".join(out)


def kait_card():
    W, H = 1000, 360
    c = KT
    wx, wy, ww, wh = 12, 10, 962, 322
    bottom = wy + wh
    rng = random.Random(7)
    b = ['<defs>'
         f'<clipPath id="ktw"><rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="10"/></clipPath>'
         f'<linearGradient id="ktbar" x1="0" x2="1"><stop offset="0" stop-color="{c["deep"]}"/><stop offset=".6" stop-color="{c["red"]}"/><stop offset="1" stop-color="{c["hot"]}"/></linearGradient>'
         f'<linearGradient id="ktheat" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="{c["red"]}" stop-opacity=".55"/><stop offset=".45" stop-color="{c["deep"]}" stop-opacity=".22"/><stop offset="1" stop-color="{c["deep"]}" stop-opacity="0"/></linearGradient>'
         '<filter id="ktglow" x="-20%" y="-40%" width="140%" height="180%"><feGaussianBlur stdDeviation="7"/></filter>'
         '</defs>']
    # depth layers + window (same build as the SyHost card, in kait colours)
    b.append(f'<g class="pop" style="animation-delay:.05s">'
             f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="10" fill="#000" stroke="#fff" stroke-width="1.5" transform="translate(13 13)"/>'
             f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="10" fill="{c["deep"]}" transform="translate(7 7)"/>'
             f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="10" fill="{c["bg"]}" stroke="{c["line"]}" stroke-width="2"/></g>')
    inner = []
    # Overdrive turns the screen red: heat from below, pulsing, after the command lands
    inner.append(f'<g class="odOn"><rect class="heat" x="{wx}" y="{wy + 30}" width="{ww}" height="{wh - 30}" fill="url(#ktheat)"/></g>')
    inner.append("".join(f'<rect x="{wx}" y="{y}" width="{ww}" height="1" fill="#fff" opacity=".022"/>' for y in range(wy + 30, bottom, 4)))

    # ---- fire: pixel tongues flickering at the foot, embers rising (behind the text)
    px = 8
    fire = []
    layers = [(c["deep"], 1.0, 1.0), (c["red"], .72, .78), (c["ember"], .46, .55), (c["warn"], .22, .3)]
    for li, (col, hs, ws) in enumerate(layers):
        x = wx - 10
        k = 0
        while x < wx + ww + 10:
            w = rng.uniform(46, 86) * ws + 16
            # taller under the logo side, low under the text so it stays readable
            side = .45 + .55 * max(0, (x - 420) / 540)
            h = rng.uniform(50, 120) * hs * side + 10
            d = _tongue(x + w / 2, bottom + 2, w, h, px, rng)
            dur = rng.uniform(.5, .95)
            fire.append(f'<g class="flk" style="animation-duration:{dur:.2f}s;animation-delay:{-rng.uniform(0, 1):.2f}s;transform-origin:{fmt(x + w / 2)}px {bottom}px">'
                        f'<path d="{d}" fill="{col}" opacity="{.92 if li else .85}"/></g>')
            x += w * rng.uniform(.55, .8)
            k += 1
    embers = []
    for i in range(46):
        ex = rng.uniform(wx + 10, wx + ww - 10)
        side = max(.25, (ex - 380) / 560)
        rise = rng.uniform(120, 250) * min(1.0, side + .3)
        s = rng.choice([4, 5, 6, 6, 8])
        col = rng.choice([c["warn"], c["ember"], c["hot"], c["red"]])
        dur = rng.uniform(1.6, 3.2)
        embers.append(f'<rect class="emb" x="{fmt(ex)}" y="{bottom - 10}" width="{s}" height="{s}" fill="{col}" '
                      f'style="--r:-{rise:.0f}px;--d:{rng.uniform(-24, 24):.0f}px;animation-duration:{dur:.2f}s;animation-delay:{-rng.uniform(0, dur):.2f}s"/>')
    inner.append(f'<g class="odOn">{"".join(fire)}{"".join(embers)}</g>')

    # ---- title bar
    td, _ = text_d(F, "claude — kait · overdrive", 11.5, wx + 80, wy + 20)
    inner.append(f'<rect x="{wx}" y="{wy}" width="{ww}" height="30" fill="{c["bar"]}"/>'
                 f'<rect x="{wx}" y="{wy + 30}" width="{ww}" height="1" fill="{c["line"]}"/>'
                 + "".join(f'<circle cx="{wx + 20 + i * 17}" cy="{wy + 15}" r="5.5" fill="{col}"/>' for i, col in enumerate([c["red"], c["dim"], c["dark"]]))
                 + f'<path d="{td}" fill="{c["dim"]}"/>')
    sq, sqw = text_d(F, "SIDE QUEST", 10.5, 0, 0)
    inner.append(f'<g transform="translate({fmt(wx + ww - sqw - 26)} {wy + 19})"><rect x="-8" y="-12" width="{fmt(sqw + 16)}" height="17" rx="3" fill="{c["red"]}"/>'
                 f'<path d="{sq}" fill="{c["bg"]}"/></g>')

    # ---- left: the session
    x0 = wx + 24
    # prompt box, like Claude Code's input, border shimmering
    py = 76
    inner.append(f'<rect class="pbox" x="{x0 - 6}" y="{py - 22}" width="530" height="34" rx="7" fill="{c["bg"]}" stroke="{c["border"]}" stroke-width="1.6"/>')
    p1, p1w = text_d(F, ">", 14, x0 + 6, py)
    p2, p2w = text_d(F, " /kait overdrive", 14, x0 + 6 + p1w, py)
    inner.append(f'<path d="{p1}" fill="{c["dim"]}"/><path d="{p2}" fill="{c["text"]}"/>'
                 f'<rect class="type" style="animation-delay:.6s;animation-duration:1s;animation-timing-function:steps(16)" x="{fmt(x0 + 5 + p1w)}" y="{py - 15}" width="{fmt(p2w + 4)}" height="20" fill="{c["bg"]}"/>'
                 f'<rect class="caret" x="{fmt(x0 + 9 + p1w + p2w)}" y="{py - 14}" width="8" height="17" fill="{c["red"]}"/>')
    # Claude's answer
    y1 = 118
    bd, bw = text_d(F, "●", 13, x0, y1)
    ad, aw = text_d(F, " OVERDRIVE", 13.5, x0 + bw, y1)
    rd, _ = text_d(F, "  two accounts, one session", 13, x0 + bw + aw, y1)
    inner.append(f'<g class="fadeT" style="animation-delay:1.75s"><path d="{bd}" fill="{c["red"]}" class="blinkS"/><path d="{ad}" fill="{c["hot"]}"/>'
                 f'<path d="{rd}" fill="{c["text"]}"/></g>')
    # the two accounts, both filling at once
    cells = 16
    rows = [("ULTRA", "heavy · main loop", 87, 2.0, 3.4), ("PRO", "light · kait:hafif", 52, 2.15, 2.6)]
    for i, (name, role, pct, delay, dur) in enumerate(rows):
        y = 150 + i * 30
        ld, _ = text_d(F, "└", 13, x0 + 6, y)
        nd, _ = text_d(F, name, 13, x0 + 26, y)
        bx = x0 + 86
        on, bwid = text_d(F, "▰" * cells, 13, bx, y)
        pd, _ = text_d(F, f"{pct}%", 13, bx + bwid + 10, y)
        rl, _ = text_d(F, role, 12, bx + bwid + 54, y)
        inner.append(f'<g class="fadeT" style="animation-delay:{delay:.2f}s"><path d="{ld}" fill="{c["dim"]}"/><path d="{nd}" fill="{c["text"]}"/>'
                     f'<path d="{on}" fill="{c["empty"]}"/>'
                     f'<clipPath id="ktb{i}"><rect x="{bx}" y="{y - 14}" width="{fmt(bwid * pct / 100)}" height="18"/></clipPath>'
                     f'<g clip-path="url(#ktb{i})"><g class="fillK" style="animation-duration:{dur}s;animation-delay:{delay + .1:.2f}s;--w:-{fmt(bwid)}px"><path d="{on}" fill="url(#ktbar)"/></g></g>'
                     f'<path d="{pd}" fill="{c["hot"] if pct > 80 else c["text"]}"/><path d="{rl}" fill="{c["dim"]}"/></g>')
    # what it is, as a comment
    y4 = 222
    for j, ln in enumerate(["# Two Claude subscriptions in one Claude Code session.", "# Switches accounts by itself, waits out limits, keeps going."]):
        dd, _ = text_d(F, ln, 12, x0, y4 + j * 18)
        inner.append(f'<g class="fadeT" style="animation-delay:{2.5 + j * .1:.2f}s"><path d="{dd}" fill="{c["dim"]}"/></g>')
    # tags
    tx, y5 = x0, 290
    for i, t in enumerate(["Claude Code", "TypeScript"]):
        d, w = text_d(F, t, 11, 0, 0)
        inner.append(f'<g class="fadeT" style="animation-delay:{2.7 + i * .08:.2f}s"><g transform="translate({fmt(tx)} {y5})">'
                     f'<rect class="tagsel" style="animation-delay:{i * 1.2 - 2.4:.1f}s" x="0" y="-15" width="{fmt(w + 16)}" height="22" rx="5" fill="{c["bar"]}" stroke="{c["line"]}" stroke-width="1.6"/>'
                     f'<path d="{d}" transform="translate(8 0)" fill="{c["text"]}"/></g></g>')
        tx += w + 16 + 8
    # INSTALL: the selected entry, with the command next to it
    od, ow = text_d(F, "> INSTALL", 12, 0, 0)
    cd, cw = text_d(F, "/plugin marketplace add sykait/kaitisclauding", 11.5, 0, 0)
    ix = tx + 14
    inner.append(f'<g class="fadeT" style="animation-delay:2.9s"><g transform="translate({fmt(ix)} {y5})">'
                 f'<g class="nudgeT"><rect x="-10" y="-17" width="{fmt(ow + 20)}" height="26" rx="4" fill="{c["bg"]}" stroke="{c["red"]}" stroke-width="1.6"/>'
                 f'<rect x="-6" y="-13" width="{fmt(ow + 12)}" height="18" rx="2" fill="{c["red"]}" opacity=".18" stroke="{c["red"]}" stroke-width="1"/>'
                 f'<path d="{od}" fill="{c["text"]}"/></g>'
                 f'<rect x="{fmt(ow + 18)}" y="-15" width="{fmt(cw + 16)}" height="22" rx="4" fill="#000" stroke="{c["line"]}" stroke-width="1.2"/>'
                 f'<path d="{cd}" transform="translate({fmt(ow + 26)} 0)" fill="{c["ember"]}"/></g></g>')

    # ---- right: the pixel logo, glowing, with a flicker
    pxl = 11
    lw = 27 * pxl
    lx, ly = wx + ww - lw - 66, 74
    sh, body, glow = _logo(lx, ly, pxl)
    inner.append(f'<g class="pop" style="animation-delay:.3s"><g class="flick">'
                 f'<g class="glowP" filter="url(#ktglow)" fill="{c["red"]}">{glow}</g>'
                 f'<g fill="{KT_SHADOW}">{sh}</g>{body}'
                 f'<clipPath id="ktlogo">{glow}</clipPath>'
                 f'<g clip-path="url(#ktlogo)"><g class="sweepK"><rect x="{fmt(lx - 80)}" y="{ly - 4}" width="40" height="{7 * pxl + 8}" fill="#fff" opacity=".45" transform="skewX(-18)"/></g></g>'
                 f'</g></g>')
    # OVERDRIVE plate under the logo
    ovd, ovw = text_d(F, "OVERDRIVE", 15, 0, 0, tracking=4)
    ox = lx + (lw - ovw) / 2
    inner.append(f'<g class="odOn"><g transform="translate({fmt(ox)} {ly + 7 * pxl + 44})">'
                 f'<rect x="-14" y="-19" width="{fmt(ovw + 28)}" height="27" rx="3" fill="{c["bg"]}" stroke="{c["red"]}" stroke-width="1.6"/>'
                 f'<path d="{ovd}" fill="{c["hot"]}" class="blinkO"/></g>')
    sd, sw = text_d(F, "ULTRA → heavy   PRO → light", 11.5, 0, 0)
    inner.append(f'<path d="{sd}" transform="translate({fmt(lx + (lw - sw) / 2)} {ly + 7 * pxl + 74})" fill="{c["text"]}" opacity=".8"/></g>')

    b.append(f'<g clip-path="url(#ktw)">{"".join(inner)}</g>')
    css = (".type{transform-box:fill-box;transform-origin:100% 50%;animation-name:type;animation-fill-mode:both}"
           "@keyframes type{0%{transform:scaleX(1)}100%{transform:scaleX(0)}}"
           ".caret{animation:caret 1s steps(1) infinite}@keyframes caret{50%{opacity:0}}"
           ".fadeT{animation:fadeT .25s steps(2) both}@keyframes fadeT{0%{opacity:0}100%{opacity:1}}"
           ".blinkS{animation:blinkS 1.2s steps(1) infinite}@keyframes blinkS{50%{opacity:.25}}"
           ".blinkO{animation:blinkO 2.4s steps(1) infinite}@keyframes blinkO{0%,46%,54%,100%{opacity:1}50%{opacity:.35}}"
           ".odOn{animation:odOn .5s ease-out 1.65s both}@keyframes odOn{0%{opacity:0}100%{opacity:1}}"
           ".heat{animation:heat 2.2s ease-in-out infinite}@keyframes heat{0%,100%{opacity:.75}50%{opacity:1}}"
           ".flk{transform-box:view-box;animation:flk .7s ease-in-out infinite alternate}@keyframes flk{0%{transform:scaleY(.82)}100%{transform:scaleY(1.08)}}"
           ".emb{animation:emb 2.4s linear infinite}@keyframes emb{0%{transform:translate(0,0);opacity:0}10%{opacity:1}100%{transform:translate(var(--d),var(--r));opacity:0}}"
           ".fillK{animation-name:fillK;animation-iteration-count:infinite;animation-timing-function:steps(16);animation-fill-mode:both}"
           "@keyframes fillK{0%{transform:translateX(var(--w))}70%,100%{transform:translateX(0)}}"
           f".pbox{{animation:pbox 2.4s ease-in-out infinite}}@keyframes pbox{{0%,100%{{stroke:{c['border']}}}50%{{stroke:{c['borderHi']}}}}}"
           ".glowP{animation:glowP 1.8s ease-in-out infinite}@keyframes glowP{0%,100%{opacity:.45}50%{opacity:.95}}"
           ".flick{animation:flick 5s steps(1) infinite}@keyframes flick{0%,91%,93%,95%,100%{opacity:1}92%,94%{opacity:.55}}"
           ".sweepK{animation:sweepK 4s ease-in-out 1.4s infinite}@keyframes sweepK{0%{transform:translateX(0)}50%,100%{transform:translateX(420px)}}"
           f".tagsel{{animation:tagsel 2.4s steps(1) infinite both}}@keyframes tagsel{{0%,49%{{stroke:{c['red']};fill:#2a1012}}50%,100%{{stroke:{c['line']};fill:{c['bar']}}}}}"
           ".nudgeT{animation:nudgeT 1.6s ease-in-out infinite}@keyframes nudgeT{0%,100%{transform:translateX(0)}50%{transform:translateX(3px)}}")
    return svg_doc(W, H, "".join(b), css=css, title="kait project card")
