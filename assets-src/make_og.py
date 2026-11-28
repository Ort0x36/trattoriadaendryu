"""Gera ../og-image.jpg (1200x630), a prévia do link no WhatsApp. Uso: python3 assets-src/make_og.py
Logo grande, nome, frase do que é, a foto real da caraffa e 2 selos verdadeiros (nota do Google, feste)."""
import pathlib
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).resolve().parent; IMG = (HERE.parent / "img").as_uri(); F = (HERE / "fonts").as_uri()
LOGO = (HERE.parent / "logo.svg").read_text(encoding="utf-8")
HTML = f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<style>
@font-face{{font-family:Capra;src:url({F}/Caprasimo-Regular.ttf)}}
@font-face{{font-family:Comm;src:url({F}/Commissioner.ttf);font-weight:100 900}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1200px;height:630px;overflow:hidden;background:#3a1806;font-family:Comm;color:#fbf4e8;position:relative}}
.tenda{{position:absolute;left:0;right:0;top:0;height:46px;background:#2d5a9a}}
.smerli{{position:absolute;left:0;right:0;top:46px;height:30px;background:radial-gradient(circle at 50% 0,#2d5a9a 70%,transparent 72%) 0 0/50px 30px repeat-x}}
.tx{{position:absolute;left:64px;top:104px;width:660px}}
.logo{{width:150px;height:150px;border-radius:50%;overflow:hidden;box-shadow:0 10px 30px rgba(0,0,0,.4)}}
.logo svg{{width:100%;height:100%}}
h1{{font-family:Capra;font-weight:400;font-size:78px;line-height:1;margin-top:26px;color:#fff1de}}
p{{font-size:27px;line-height:1.3;margin-top:14px;color:#ecd6b9;font-weight:500}}
.sel{{display:flex;gap:14px;margin-top:28px}}
.sel span{{font-size:24px;font-weight:600;padding:10px 20px;border-radius:999px;background:#f2d27a;color:#3a1806}}
.sel span+span{{background:#fbf4e8}}
.foto{{position:absolute;right:64px;top:110px;width:390px;height:488px;border-radius:200px 200px 26px 26px;overflow:hidden;border:8px solid #fbf4e8}}
.foto img{{width:100%;height:100%;object-fit:cover;object-position:60% 40%}}
</style></head><body><div class="tenda"></div><div class="smerli"></div>
<div class="tx"><div class="logo">{LOGO}</div><h1>Trattoria da Endryu</h1><p>Pranzi e cene a Termoli, a due passi dal Castello Svevo</p>
<div class="sel"><span>&#9733; 4,5 su Google</span><span>Prenota su WhatsApp</span></div></div>
<div class="foto"><img src="{IMG}/caraffa.jpg"></div></body></html>"""
tmp = HERE / "og-image.html"; tmp.write_text(HTML, encoding="utf-8")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1200, "height": 630})
    pg.goto(tmp.as_uri()); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(500)
    pg.screenshot(path=str(HERE.parent / "og-image.jpg"), type="jpeg", quality=86); b.close()
kb = (HERE.parent / "og-image.jpg").stat().st_size // 1024
print("og-image.jpg", kb, "KB", "(ATENÇÃO: acima de 300 KB)" if kb > 300 else "")
