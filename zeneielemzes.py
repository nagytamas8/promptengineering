#!/usr/bin/env python3
"""
HF57 - Zenei művek érzelmi elemzése és hatásmechanizmusai
=========================================================
Egy klasszikus zenemű érzelmi hatásának elemzése a Google Gemini API
segítségével. A modellnek szenior zenetudós/zenepszichológus szerepkört
adunk, és Juslin BRECVEMA-keretrendszere szerinti elemzést kérünk.

Miért Gemini?
    A Google AI Studio kínál egy bőkezű ingyenes szintet bankkártya
    nélkül – Gmail-fiók is elegendő hozzá. Egy házi feladathoz, ami
    egyetlen API-hívást indít, bőven elég a napi kvóta.


Másik művet úgy elemezhetsz, hogy a MU szótár tartalmát átírod.
"""

import os
import sys

try:
    from google import genai
    from google.genai import types
except ImportError:
    sys.exit("Hiányzik a google-genai csomag. Telepítsd: pip install google-genai")


# ---------------------------------------------------------------------------
# AZ ELEMZENDŐ MŰ
# ---------------------------------------------------------------------------

MU = {
    "composer": "Wolfgang Amadeus Mozart",
    "title": "Requiem, d-moll, KV 626 – Lacrimosa",
}


# ---------------------------------------------------------------------------
# PROMPTOK
# ---------------------------------------------------------------------------

SYSTEM_PROMPT = """\
Te egy szenior zenetudós és zenepszichológus szakértő vagy. Szakterületed
a zenei művek érzelmi hatásmechanizmusainak elemzése.

Munkád során Patrik N. Juslin BRECVEMA-keretrendszerét alkalmazod, amely
nyolc mechanizmust különböztet meg:
  B - Brain stem reflex (agytörzsi reflex)
  R - Rhythmic entrainment (ritmikus szinkronizáció)
  E - Evaluative conditioning (értékelő kondicionálás)
  C - emotional Contagion (érzelmi átragadás)
  V - Visual imagery (vizuális képzelet)
  E - Episodic memory (epizodikus emlék)
  M - Musical expectancy (zenei várakozás)
  A - Aesthetic judgment (esztétikai ítélet)

Támaszkodsz a klasszikus zenepszichológiai szakirodalomra is:
Meyer (1956), Huron (2006), Gabrielsson (2002), Hevner (1936),
Juslin & Laukka (2003).

Szabályok:
- Mindig konkrét, hallható zenei eseményekre hivatkozz (motívum, hangnem,
  tempó, dinamika, hangszerelés, frazírozás), ne általánosíts.
- Külön térj ki a "felismert érzelem" (mit fejez ki a darab) és az
  "átélt érzelem" (mit érez a hallgató) különbségére.
- Magyarul válaszolj, akadémiai pontossággal, de érthetően."""


USER_PROMPT = f"""\
Elemezd részletesen érzelmi szempontból a következő zeneművet:

Szerző: {MU['composer']}
Cím:    {MU['title']}

A választ az alábbi öt szakasszal strukturáld:

1. Domináns érzelmi minőség (2-3 mondat)

2. Zenei elemzés: hangnem, tempó, metrum, dinamika, hangszerelés és
   jellegzetes motivika. Hivatkozz a darab konkrét pontjaira (max. 8-10
   mondat).

3. Hatásmechanizmusok: a BRECVEMA nyolc mechanizmusát egyenként vedd
   végig. Mindegyiknél döntsd el, hogy a darabnál aktiválódik-e, és ha
   igen, melyik konkrét zenei elem hordozza. Az inaktív mechanizmusokat
   is jelöld meg röviden.

4. Felismert vs. átélt érzelem: mi a különbség a darabnál, és miért élhet
   át egy hallgató pozitív esztétikai élményt egy negatív érzelmet
   kifejező zenétől? (3-4 mondat)

5. Tágabb kontextus: hol és miért alkalmazható ez a mű (vagy hasonló
   karakterű művek) terápiás, rituális vagy oktatási környezetben?
   (3-4 mondat)

A teljes válasz kb. 600-800 szó legyen."""


# ---------------------------------------------------------------------------
# FŐ LOGIKA
# ---------------------------------------------------------------------------

MODEL = "gemini-2.5-flash"   # ingyenes szinten elérhető
MAX_TOKENS = 10000


def main() -> None:
    api_key = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
    if not api_key:
        print("FIGYELEM: GEMINI_API_KEY nincs beállítva, demo módba megyek.\n"
              "Kulcs igénylése: https://aistudio.google.com/apikey\n")
        print("=" * 70, "SYSTEM PROMPT", "=" * 70, sep="\n")
        print(SYSTEM_PROMPT)
        print("\n" + "=" * 70, "USER PROMPT", "=" * 70, sep="\n")
        print(USER_PROMPT)
        return

    client = genai.Client(api_key=api_key)
    response = client.models.generate_content(
        model=MODEL,
        contents=USER_PROMPT,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT,
            max_output_tokens=MAX_TOKENS,
            temperature=0.7,
        ),
    )
    elemzes = response.text

    cim = f"{MU['composer']}: {MU['title']}"
    print(cim)
    print("=" * len(cim))
    print(elemzes)

    with open("elemzes.txt", "w", encoding="utf-8") as f:
        f.write(f"{cim}\n{'=' * len(cim)}\n\n{elemzes}\n")
    print("\n[Mentve: elemzes.txt]")


if __name__ == "__main__":
    main()