"""Chequea el estado de todas las fuentes del relevamiento.

Deduplica por URL: varias fichas comparten fuente y no tiene sentido
golpear dos veces el mismo servidor. Prueba HEAD y, si el servidor lo
rechaza —cosa común—, reintenta con GET pidiendo sólo el principio.
"""
import json
import subprocess
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import urlsplit

UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140 Safari/537.36"
BASE = Path(__file__).resolve().parent.parent / "relevamiento.json"
SALIDA = Path(__file__).resolve().parent.parent / "fuentes-estado.json"


def estado(url: str) -> str:
    for args in (["-I"], ["-r", "0-2048"]):
        r = subprocess.run(
            ["curl", "-sS", "-o", "/dev/null", "-w", "%{http_code}", "-L",
             "--max-time", "25", "--connect-timeout", "12", "-A", UA, *args, url],
            capture_output=True, text=True,
        )
        codigo = r.stdout.strip()
        if codigo and codigo not in ("000", "405", "501"):
            return codigo
    return codigo or "ERR"


ins = json.loads(BASE.read_text())["instrumentos"]
por_url = defaultdict(list)
for x in ins:
    if x.get("fuente"):
        por_url[x["fuente"]].append(x["id"])

urls = sorted(por_url)
print(f"{len(ins)} fichas · {sum(1 for x in ins if not x.get('fuente'))} sin fuente · "
      f"{len(urls)} URL distintas")

with ThreadPoolExecutor(max_workers=12) as ex:
    codigos = list(ex.map(estado, urls))

res = {u: {"codigo": c, "fichas": por_url[u], "dominio": urlsplit(u).netloc}
       for u, c in zip(urls, codigos)}
SALIDA.write_text(json.dumps(res, ensure_ascii=False, indent=1))
print("guardado en", SALIDA)

cuenta = defaultdict(int)
for d in res.values():
    cuenta[d["codigo"]] += len(d["fichas"])
print("\nfichas por código:", dict(sorted(cuenta.items())))
