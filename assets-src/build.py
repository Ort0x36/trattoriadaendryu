"""Gera ../index.html, favicon.svg, logo.svg, robots.txt e sitemap.xml a partir de index.src.html.
Uso: python3 assets-src/build.py   (rodar dentro de endryu-termoli/site)
O _ferramentas/publicar.py troca SITE sozinho pelo domínio real da Vercel.

Logo: redesenhado em vetor a partir do avatar do Instagram (@trattoriadaendryu): o Castello Svevo
de Termoli ao tramonto, em sépia, com "TRATTORIA / DA ENDRYU" em serifa clara. As letras são
convertidas em curvas com a Domine Bold (fonts/), condensada a 84%, a mais próxima do original."""
import pathlib
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

HERE = pathlib.Path(__file__).resolve().parent; SITE_DIR = HERE.parent
SITE = "https://trattoriadaendryu.vercel.app/"
OG_VER = 1
PREVIEW = True   # noindex enquanto for prévia

FONT = TTFont(HERE / "fonts" / "Domine-Bold.ttf")
GS = FONT.getGlyphSet(); CMAP = FONT.getBestCmap(); UPM = FONT["head"].unitsPerEm


def r1(s):
    import re
    return re.sub(r"-?\d+\.\d+", lambda m: ("%.1f" % float(m.group())).rstrip("0").rstrip("."), s)


def testo(txt, size, cx, base, track=0.0, sx=0.84):
    """Texto em curvas (condensado em sx), centrado em cx, com linha de base em base."""
    k = size / UPM; kx = k * sx
    names = [CMAP[ord(c)] for c in txt]
    larg = sum(GS[n].width for n in names) * kx + track * (len(names) - 1)
    x = cx - larg / 2; d = ""
    for n in names:
        pen = SVGPathPen(GS)
        GS[n].draw(TransformPen(pen, (kx, 0, 0, -k, x, base)))
        d += pen.getCommands()
        x += GS[n].width * kx + track
    return r1(d)


# Silhueta do Castello Svevo (torre quadrada com a torretta e a cúpula, base em talude, torre redonda)
CASTELLO = (
    '<path d="M-10 200V151l52-2 6-50 24-2V44h20v-7c0-5 4-9 8-9s8 4 8 9v7h20v53l25 2 4 50 53 2v49z"/>'
    '<rect x="158" y="146" width="26" height="60" rx="11"/>'
)


def marca(uid="m"):
    t1 = testo("TRATTORIA", 30, 100, 93, 0.6)
    t2 = testo("DA ENDRYU", 22, 100, 124, 0.5)
    return (
        f'<svg viewBox="0 0 200 200" aria-hidden="true"><defs>'
        f'<linearGradient id="{uid}c" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4a2209"/>'
        f'<stop offset=".55" stop-color="#9a5a27"/><stop offset=".72" stop-color="#b4753f"/><stop offset="1" stop-color="#5e2e10"/></linearGradient>'
        f'<clipPath id="{uid}k"><circle cx="100" cy="100" r="100"/></clipPath></defs>'
        f'<g clip-path="url(#{uid}k)"><rect width="200" height="200" fill="url(#{uid}c)"/>'
        f'<ellipse cx="40" cy="58" rx="34" ry="9" fill="#c99665" opacity=".35"/><ellipse cx="160" cy="70" rx="30" ry="8" fill="#c99665" opacity=".3"/>'
        f'<path d="M-4 150h44v-44l-14-5-34 3z" fill="#c08a55" opacity=".8"/>'
        f'<g fill="#3d1a07" opacity=".9">{CASTELLO}</g>'
                f'<g fill="#f6e3c4" stroke="#f6e3c4" stroke-width=".9" stroke-linejoin="round"><path d="{t1}"/><path d="{t2}"/></g></g></svg>'
    )


MARCA = marca("m")
# Cena grande do topo: o mesmo castelo, com nuvens que andam e o sol que muda com a hora de Roma
SCENA = (
    '<svg class="scena" viewBox="0 0 400 500" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><defs>'
    '<linearGradient id="cielo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" class="c1"/>'
    '<stop offset=".62" class="c2"/><stop offset="1" class="c3"/></linearGradient>'
    '<radialGradient id="sole"><stop offset="0" stop-color="#ffe9c2" stop-opacity=".95"/><stop offset=".3" stop-color="#f3b46c" stop-opacity=".5"/>'
    '<stop offset="1" stop-color="#f3b46c" stop-opacity="0"/></radialGradient></defs>'
    '<rect width="400" height="500" fill="url(#cielo)"/>'
    '<circle class="sole" cx="300" cy="250" r="160" fill="url(#sole)"/>'
    '<g class="nuvole" fill="#f8e4c6"><ellipse cx="70" cy="110" rx="70" ry="13"/><ellipse cx="110" cy="99" rx="38" ry="11"/>'
    '<ellipse cx="320" cy="160" rx="62" ry="10"/><ellipse cx="520" cy="80" rx="70" ry="12"/><ellipse cx="640" cy="140" rx="50" ry="10"/></g>'
    '<path d="M0 410h78v-80l-26-10-52 6z" fill="#c08a55" opacity=".7"/>'
    '<path d="M14 340h10v14H14zm24 0h10v14H38zm-24 30h10v14H14zm24 0h10v14H38z" fill="#7a4620" opacity=".5"/>'
    '<g transform="translate(30 150) scale(1.75)" fill="#3a1806">' + CASTELLO + '</g>'
    '<path d="M0 418h400v82H0z" fill="#3a1806"/>'
    '<path class="mare" d="M0 470c30 0 30-7 60-7s30 7 60 7 30-7 60-7 30 7 60 7 30-7 60-7 30 7 60 7 30-7 60-7v40H0z" fill="#2d5a9a" opacity=".6"/>'
    '</svg>'
)

I = {
 "MARCA": MARCA,
 "SCENA": SCENA,
 "WA": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15L2 22l5.2-1.4A10 10 0 1 0 12 2zm5.2 14c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.5-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.8s.7-2 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 2c.1.2.1.3 0 .5l-.4.6c-.1.1-.3.3-.1.6.7 1.1 1.5 1.8 2.6 2.4.3.1.5.1.6-.1l.8-1c.2-.2.4-.2.6-.1l1.9.9c.3.1.4.2.5.3.1.3.1.8-.1 1.4z"/></svg>',
 "PIN": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a7 7 0 0 0-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>',
 "TEL": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg>',
 "IG": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.3" cy="6.7" r=".9" fill="currentColor" stroke="none"/></svg>',
}
t = (HERE / "index.src.html").read_text(encoding="utf-8")
t = t.replace("{{SITE}}", SITE).replace("{{OG_VER}}", str(OG_VER)).replace("{{ROBOTS}}", '<meta name="robots" content="noindex">' if PREVIEW else "")
for k, v in I.items():
    t = t.replace("{{%s}}" % k, v)
assert "{{" not in t, "marcador sem valor: " + t[t.index("{{"):t.index("{{") + 30]
(SITE_DIR / "index.html").write_text(t, encoding="utf-8")
svg = lambda s: s.replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" ', 1).replace(' aria-hidden="true"', '')
(SITE_DIR / "favicon.svg").write_text(svg(marca("f")), encoding="utf-8")
(SITE_DIR / "logo.svg").write_text(svg(marca("l")), encoding="utf-8")
(SITE_DIR / "robots.txt").write_text(("User-agent: *\nDisallow: /\n" if PREVIEW else "User-agent: *\nAllow: /\n") + f"Sitemap: {SITE}sitemap.xml\n", encoding="utf-8")
(SITE_DIR / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{SITE}</loc></url></urlset>\n', encoding="utf-8")
print("index.html", (SITE_DIR / "index.html").stat().st_size // 1024, "KB")
