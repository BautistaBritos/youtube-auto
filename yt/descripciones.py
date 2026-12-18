"""Agrega el bloque de like / comentarios / suscripción / canal del otro idioma a videos YA subidos.

Cada actualización gasta 50 de cuota de la API (una subida gasta 1.600), así que va por los más vistos
y como mucho N por canal (por defecto 5). Los videos nuevos ya salen con el bloque (yt/build.py).

  python -m yt.descripciones [N]
"""
import json
import sys

from .build import engagement
from .config import ROOT, all_channels
from .upload import client, credentials_for


def main(argv):
    n = int(argv[0]) if argv else 5
    stats = json.loads((ROOT / "data" / "stats" / "latest.json").read_text(encoding="utf-8"))["channels"]
    for ch in all_channels():
        st = stats.get(ch["id"])
        cred = credentials_for(ch) if st else None
        if not cred:
            continue
        yt = client(cred)
        lang = ch.get("language", "es")
        hechos = 0
        for v in sorted(st["videos"], key=lambda v: -v.get("views", 0)):
            if hechos >= n:
                break
            it = yt.videos().list(part="snippet", id=v["id"]).execute().get("items") or []
            if not it:
                continue
            sn = it[0]["snippet"]
            desc = sn.get("description", "")
            if "sub_confirmation" in desc:
                continue
            block = engagement(ch["id"], lang)
            parts = desc.split("\n\n")
            k = next((i for i, p in enumerate(parts) if p.lstrip().startswith("#")), len(parts))
            parts.insert(k, block)
            body = {"id": v["id"], "snippet": {k2: sn[k2] for k2 in ("title", "categoryId", "tags", "defaultLanguage")
                                               if k2 in sn}}
            body["snippet"]["description"] = "\n\n".join(parts)[:4900]
            yt.videos().update(part="snippet", body=body).execute()
            hechos += 1
            print(f"✓ {ch['id']} {v['id']} ({v.get('views', 0)} vistas): {sn['title'][:60]}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
