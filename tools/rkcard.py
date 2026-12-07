"""Re:Kaixen project card: the main quest, drawn as a small copy of the re.kaixen.online landing page
(header chips, kicker, title, tagline, lead, the two buttons, the rose emblem with its stars and the
PRESS THE ROSE tag, the words that burst out of it, the marquee band and falling petals)."""
from common import *  # noqa: F401,F403
from sections import chips, tape

W, H = 1000, 470
CARD = "8,8 992,4 986,456 4,462"
SLAB = "612,0 1010,0 1010,480 528,480"          # the red half of the landing page
EDGE = "600,0 614,0 530,480 516,480"            # white slant between the halves
EMB = (792, 196)                                 # rose emblem centre

# words and lists exactly as the site has them (js: BAND, WORDS; t-mid-home)
KICKER = ("DISCORD BOT", "WEB DASHBOARD")
TAGLINE = "Rule your server in style."
LEAD = [("Moderation, leveling, tickets, giveaways, gacha and an AI assistant.", 0),
        ("One bot, one dashboard,", 1), ("and every message it sends is yours to rewrite.", 0)]
BAND = ["MODERATION", "LEVELING", "TICKETS", "GIVEAWAYS", "GACHA", "AI ASSISTANT",
        "INVITES", "VERIFICATION", "ANTI-NUKE", "AUTO ROLES", "LOGGING"]
WORDS = ["SHOW TIME", "BLOOM", "CUT!", "EN GARDE", "ROSE UP"]
TAGS = ["discord.js", "Node.js", "SQLite", "OpenAI", "AI assistant"]


def rich_lines(segments, key, size, maxw):
    """Word-wrap runs of (text, style) into lines of [(text, style), ...]."""
    lines, cur, curw = [], [], 0.0
    space = measure(key, " ", size)
    for text, style in segments:
        for word in text.split():
            w = measure(key, word, size)
            if cur and curw + space + w > maxw:
                lines.append(cur)
                cur, curw = [], 0.0
            if not cur:
                cur.append([word, style])
                curw = w
            elif cur[-1][1] == style:
                cur[-1][0] += " " + word
                curw += space + w
            else:
                cur.append([" " + word, style])
                curw += space + w
    if cur:
        lines.append(cur)
    return lines


def btn(label, x, y, white, star_first, delay):
    """The landing page's two buttons: a slanted plate with a sparkle on one side."""
    d, w = text_d("archivo", label, 15, 0, 0, tracking=1.4)
    pad, gap = 18, 22
    bw = w + pad * 2 + gap
    box, ink, edge = (WHITE, BLACK, BLACK) if white else (BLACK, WHITE, WHITE)
    tx = pad + (gap if star_first else 0)
    sx = pad + 7 if star_first else pad + w + 15
    return (f'<g transform="translate({fmt(x)} {fmt(y)})"><g class="pop" style="animation-delay:{delay:.2f}s">'
            f'<polygon points="6,-24 {fmt(bw + 8)},-26 {fmt(bw)},12 -2,13" fill="{RED}" transform="translate(5 5)"/>'
            f'<polygon points="6,-24 {fmt(bw + 8)},-26 {fmt(bw)},12 -2,13" fill="{box}" stroke="{edge}" stroke-width="2.5" stroke-linejoin="round"/>'
            f'<path d="{d}" transform="translate({fmt(tx)} -1)" fill="{ink}"/>'
            f'<g transform="translate({fmt(sx)} -7)"><path class="twk" d="{sparkle(8)}" fill="{RED}"/></g></g></g>'), bw


def word_burst(i, text, x, y):
    """One of the words the rose throws out when pressed; they take turns."""
    items, tw = ransom(text, 25, seed=40 + i, styles=["wb", "rw", "bw", "wr", "wb", "bw", "rw", "wb", "bw"], jitter=.9)
    letters = place(items, -tw / 2, 0, pop=None, bob=None)
    return (f'<g transform="translate({x} {y}) rotate({[-8, 6, -5, 9, -7][i]})"><g class="wd" style="animation-delay:{1.6 + i * 2.4:.1f}s">'
            f'{letters}</g></g>')


def rekaixen_card():
    b = ['<defs>' + glow_def() + PETAL_DEF + halftone_defs("rkd", "rkm", 0, 0, .55, .8, color=RED, op=.3)
         + f'<clipPath id="rkc"><polygon points="{CARD}"/></clipPath>'
         '<linearGradient id="rkbg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1c0709"/><stop offset="1" stop-color="#0b0405"/></linearGradient>'
         '</defs>']
    # the card itself (red drop, white edge), same build as before, only wider
    b.append(f'<g class="pop" style="animation-delay:.05s"><polygon points="{CARD}" fill="{RED}" transform="translate(7 7)"/>'
             f'<polygon points="{CARD}" fill="url(#rkbg)" stroke="#fff" stroke-width="4" stroke-linejoin="round"/></g>')

    bg = []
    bg.append(f'<rect width="{W}" height="{H}" fill="url(#rkd)" mask="url(#rkm)"/>')
    # faint ghost emblem in the dark half, like the site's background emblems
    bg.append(f'<g transform="translate(470 330)"><g class="spin"><path d="{starburst(20, 520)}" fill="{RED}" opacity=".05"/></g></g>')
    bg.append(f'<g class="slideR" style="animation-delay:.15s">{red_tex("rks", SLAB, rays=EMB)}'
              f'<polygon points="{EDGE}" fill="#fff"/></g>')
    # the red slash line that cuts across the page
    bg.append(f'<g class="fade" style="animation-delay:.5s"><polygon points="-20,444 1020,386 1020,390 -20,449" fill="{RED}"/></g>')
    bg.append(petals(11, W, H, seed=21, scale=(.9, 1.7)))

    fg = []
    # ---- header: badge + address on the left, the site's chips on the right
    d, w = text_d("archivo", "MAIN QUEST", 13, 0, 0, tracking=1.5)
    kd, kw = text_d("jpd", "本命", 15, w + 14, 1)
    fg.append(f'<g transform="translate(32 42) rotate(-3)"><g class="slideL" style="animation-delay:.25s">'
              f'<polygon points="-10,-19 {fmt(w + kw + 28)},-22 {fmt(w + kw + 23)},8 -13,9" fill="{WHITE}"/>'
              f'<path d="{d}" fill="{BLACK}"/><path d="{kd}" fill="{RED}"/></g></g>')
    ud, _ = text_d("mono", "re.kaixen.online", 12, 0, 0)
    fg.append(f'<g class="fade" style="animation-delay:.6s"><path d="{ud}" transform="translate({fmt(52 + w + kw + 28)} 44)" fill="#fff" opacity=".55"/></g>')
    cx = W - 34
    for i, lab in enumerate(["LOG IN", "EFFECTS"]):
        cd, cw = text_d("archivo", lab, 11, 0, 0, tracking=1.6)
        cx -= cw + 26
        fg.append(f'<g transform="translate({fmt(cx)} 40)"><g class="slideD" style="animation-delay:{.3 + i * .08:.2f}s">'
                  f'<polygon points="2,-17 {fmt(cw + 26)},-17 {fmt(cw + 20)},8 -4,8" fill="{BLACK}" stroke="#fff" stroke-width="1.8"/>'
                  f'<path d="{cd}" transform="translate(11 0)" fill="#fff"/></g></g>')
        cx -= 10

    # ---- left: the landing page copy
    x0 = 34
    k1, k1w = text_d("archivo", KICKER[0], 12, x0, 88, tracking=3)
    k2, _ = text_d("archivo", KICKER[1], 12, x0 + k1w + 34, 88, tracking=3)
    fg.append(f'<g class="slideL" style="animation-delay:.35s"><path d="{k1}{k2}" fill="#ff2a3c"/>'
              f'<path d="{sparkle(7)}" transform="translate({fmt(x0 + k1w + 17)} 83)" fill="#fff"/></g>')
    items, _ = ransom("Re:Kaixen", 62, seed=301, styles=["wb", "bw", "rw", "wb", "bw", "wr", "ow", "wb", "bw"], jitter=1)
    fg.append(place(items, x0 - 4, 134, delay=.4, step=.06))
    td, _ = text_d("anton", TAGLINE.upper(), 31, x0, 208)
    fg.append(f'<g class="slideL" style="animation-delay:.7s"><path d="{td}" transform="translate(3 3)" fill="{RED}"/><path d="{td}" fill="#fff"/></g>')
    size, lh, ly = 16, 22, 240
    for li, line in enumerate(rich_lines(LEAD, "barlow", size, 470)):
        lx, parts = x0, []
        for text, strong in line:
            sd, sw = text_d("barlow", text, size, lx, ly + li * lh)
            if strong:  # the bold words sit on a red marker, the leading space left out
                t0 = len(text) - len(text.lstrip())
                ox = measure("barlow", text[:t0], size)
                parts.append(f'<polygon points="{fmt(lx + ox - 4)},{fmt(ly + li * lh - 15)} {fmt(lx + sw + 4)},{fmt(ly + li * lh - 16)} '
                             f'{fmt(lx + sw + 2)},{fmt(ly + li * lh + 5)} {fmt(lx + ox - 5)},{fmt(ly + li * lh + 5)}" fill="{RED}"/>')
            parts.append(f'<path d="{sd}" fill="#fff" opacity="{1 if strong else .86}"/>')
            lx += sw
        fg.append(f'<g class="fade" style="animation-delay:{.8 + li * .06:.2f}s">{"".join(parts)}</g>')
    by = 336
    b1, b1w = btn("ADD TO DISCORD", x0, by, True, True, 1.0)
    b2, _ = btn("LOG IN", x0 + b1w + 26, by, False, False, 1.1)
    fg.append(b1 + b2)
    fg.append(chips(TAGS, x0, 386, 480, 301))

    # ---- right: the emblem, its stars, the hint tag and the words it throws
    ex, ey = EMB
    for sx, sy, r, col, edge, dl in [(ex - 132, ey - 96, 15, WHITE, BLACK, .9), (ex + 138, ey - 70, 12, BLACK, WHITE, 1.1), (ex + 118, ey + 104, 17, RED, WHITE, 1.3)]:
        fg.append(f'<g transform="translate({sx} {sy})"><g class="pop" style="animation-delay:{dl}s"><g class="spinS">'
                  f'<polygon points="{star5(r)}" fill="{col}" stroke="{edge}" stroke-width="2.4" stroke-linejoin="round"/></g></g></g>')
    fg.append(f'<g transform="translate({ex} {ey})"><circle r="128" fill="none" stroke="#fff" stroke-width="2" stroke-dasharray="2 10" opacity=".55" class="spinF"/></g>')
    fg.append(rose_emblem(ex, ey, 176, 112, 90, .5, seed=4))
    # a slash across the rose each time a word bursts out
    for i in range(len(WORDS)):
        fg.append(f'<g transform="translate({ex} {ey}) rotate(-11)"><g class="slash" style="animation-delay:{1.6 + i * 2.4:.1f}s">'
                  f'<polygon points="-170,-3 170,-1 170,1 -170,3" fill="#fff"/></g></g>')
    for i, word in enumerate(WORDS):
        fg.append(word_burst(i, word, ex - 8, ey - 128))
    hd, hw = text_d("archivo", "PRESS THE ROSE", 11, 0, 0, tracking=1.8)
    fg.append(f'<g transform="translate({ex - 168} {ey + 142}) rotate(-13)"><g class="pop" style="animation-delay:1.4s"><g class="hint">'
              f'<polygon points="-10,-15 {fmt(hw + 10)},-16 {fmt(hw + 8)},7 -12,8" fill="{BLACK}" stroke="#fff" stroke-width="1.6"/>'
              f'<path d="{hd}" fill="#fff"/></g></g></g>')
    od, ow = text_d("archivo", "OPEN", 15, 0, 0, tracking=2)
    fg.append(f'<g transform="translate({W - ow - 78} 352)"><g class="pop" style="animation-delay:1.5s">'
              f'<polygon points="-12,-20 {fmt(ow + 40)},-22 {fmt(ow + 36)},8 -15,9" fill="{WHITE}" stroke="{BLACK}" stroke-width="2"/>'
              f'<path d="{od}" fill="{BLACK}"/>'
              f'<g transform="translate({fmt(ow + 14)} -6)"><path class="nudge" d="M0,-7 L10,0 L0,7 Z" fill="{RED}"/></g></g></g>')

    # ---- the marquee band across the foot, as on the landing page
    band, bcss = tape("rkband", 436, -3.2, "#f4f1ee", BLACK, BLACK, BAND, 46, size=14)
    fg.append(f'<g class="fade" style="animation-delay:1.2s">{band}</g>')

    b.append(f'<g clip-path="url(#rkc)">{"".join(bg)}{"".join(fg)}'
             f'<g class="shine" style="animation-delay:3s"><polygon points="0,0 50,0 -40,480 -90,480" fill="#fff" opacity=".1"/></g></g>')
    b.append(sparkles([(560, 28, 9, .6), (24, 300, 8, 1.8), (972, 300, 9, 2.6)]))
    css = (PETAL_CSS + bcss +
           ".nudge{animation:nudge 1s ease-in-out infinite}@keyframes nudge{0%,100%{transform:translateX(0)}50%{transform:translateX(5px)}}"
           ".twk{transform-box:fill-box;transform-origin:50% 50%;animation:twk 2.2s ease-in-out infinite}@keyframes twk{0%,100%{transform:scale(1) rotate(0)}50%{transform:scale(.6) rotate(45deg)}}"
           ".spinS{transform-box:fill-box;transform-origin:50% 50%;animation:spinS 7s ease-in-out infinite}@keyframes spinS{0%,100%{transform:rotate(-12deg) scale(1)}50%{transform:rotate(14deg) scale(1.12)}}"
           ".hint{animation:hint 1.8s ease-in-out infinite}@keyframes hint{0%,100%{transform:translateY(0)}50%{transform:translateY(-4px)}}"
           ".wd{opacity:0;transform-box:fill-box;transform-origin:50% 50%;animation:wd 12s cubic-bezier(.2,1.4,.4,1) infinite}"
           "@keyframes wd{0%{opacity:0;transform:scale(.2) rotate(-25deg)}3%{opacity:1;transform:scale(1.15)}6%{transform:none}15%{opacity:1;transform:none}19%,100%{opacity:0;transform:translateY(-14px) scale(.9)}}"
           ".slash{opacity:0;transform-box:fill-box;transform-origin:50% 50%;animation:slash 12s ease-out infinite}"
           "@keyframes slash{0%{opacity:0;transform:scaleX(0)}1%{opacity:.95}4%{opacity:.95;transform:scaleX(1)}7%,100%{opacity:0;transform:scaleX(1)}}")
    return svg_doc(W, H, "".join(b), css=css, title="Re:Kaixen project card")
