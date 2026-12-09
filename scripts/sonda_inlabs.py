"""Mostra a estrutura de links do INLABS (sem imprimir texto da página, que pode ter dados da conta)."""
import re
import sys
from datetime import date

from dou_md import inlabs

for txt in sys.argv[1:]:
    d = date.fromisoformat(txt)
    for url in (inlabs.url_dia(d), f"{inlabs.URL}/index.php"):
        status, final, corpo = inlabs._get(url)
        html = corpo.decode("utf-8", "replace")
        hrefs = sorted(set(re.findall(r"""(?:href|action|src)\s*=\s*["']([^"']+)["']""", html, re.I)))
        hrefs = [h for h in hrefs if not h.lower().startswith("mailto")]
        print(f"== {url} -> HTTP {status}, {len(corpo)} bytes, final {final.split('?')[0]}")
        print("   .zip/dl:", [h for h in hrefs if "zip" in h.lower() or "dl=" in h.lower()][:20])
        print("   outros:", [h for h in hrefs if not re.search(r"\.(css|js|png|gif|jpg|ico)", h, re.I)][:40])
        print("   menções a zip no html:", re.findall(r".{0,80}\.zip.{0,40}", html)[:5])
