"""Genera muestras de voces para elegir la más natural.  python -m yt.voices"""
import asyncio
from pathlib import Path

import edge_tts

ES = ("¡Hola, chicos! ¿Sabían que el primer gol de Messi en el Barça se lo anularon? Sí, en serio. Quédense, que ahora les cuento cómo fue. "
      "Febrero de 1959. En una montaña de los Urales, nueve jóvenes hacen algo que no tiene ningún sentido. "
      "En plena noche, cortan su propia carpa desde adentro y salen a la nieve. Casi todos descalzos. ¿Por qué?")
EN = ("Hey guys! Did you know Messi's first goal for Barça was disallowed? Yep, for real. Stick around and I'll tell you how it happened. "
      "February 1959. On a mountain in the Urals, nine young hikers do something that makes no sense at all. "
      "In the middle of the night, they cut open their own tent and walk out into the snow. Most of them barefoot. Why?")
# actuales primero, después las más simpáticas / estilo TikTok
BASE_ES = ["es-US-AlonsoNeural", "es-MX-JorgeNeural", "es-AR-TomasNeural", "es-AR-ElenaNeural", "es-MX-DaliaNeural",
           "es-US-PalomaNeural", "es-CO-SalomeNeural", "es-ES-XimenaNeural", "es-MX-CandelaNeural", "es-MX-LibertoNeural"]
BASE_EN = ["en-GB-RyanNeural", "en-US-AndrewMultilingualNeural", "en-US-AvaMultilingualNeural", "en-US-EmmaMultilingualNeural",
           "en-US-AnaNeural", "en-US-JennyNeural", "en-US-AriaNeural", "en-US-SteffanNeural"]


async def main():
    out = Path("voice-samples")
    out.mkdir(exist_ok=True)
    voices = await edge_tts.list_voices()
    names = {v["ShortName"] for v in voices}
    print("== Voces en español ==")
    for v in sorted(voices, key=lambda v: v["ShortName"]):
        if v["Locale"].startswith("es-") or "Multilingual" in v["ShortName"]:
            print(f"  {v['ShortName']:40s} {v['Gender']}")
    es = [v for v in BASE_ES if v in names]
    en = [v for v in BASE_EN if v in names]
    for lang, text, lst in (("es", ES, es), ("en", EN, en)):
        for i, v in enumerate(dict.fromkeys(lst)):
            f = out / f"{lang}-{i + 1:02d}-{v}.mp3"
            await edge_tts.Communicate(text, v, rate="+12%", pitch="+2Hz").save(str(f))
            print("muestra:", f.name)


if __name__ == "__main__":
    asyncio.run(main())
