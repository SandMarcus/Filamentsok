"""Henter filament fra Filamentlageret (filamentlageret.no) via Google Shopping-feeden og skriver data/filamentlageret.csv.

Bruk:
    python tools/lageret_feed.py [data/filamentlageret.csv]                  # henter https://filamentlageret.no/?fl_feed=google
    python tools/lageret_feed.py data/filamentlageret.csv --sample feed.xml  # leser en lagret feed (uten nett)

Feeden har samme format som hos 3D Stedet (RSS med g:-felt, én <item> per variant), så skriptet bruker logikken i
tools/stedet_feed.py. Forskjellene: produkttypen er «Filament > PLA» osv., og butikken ber oss legge `utm_source=filamentsok`
på lenkene, så de kan se hvor mange som kommer via Filamentsøk. Utdata har kolonnene Lenke,Bilde,Navn,Farge,Pris,Førpris,Lager.
Prisene i feeden inkluderer mva. Feiler noe, skrives ikke filen, så den gamle blir liggende.
"""
import sys
import urllib.parse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import stedet_feed as sf  # noqa: E402

FEED = "https://filamentlageret.no/?fl_feed=google"
UTM = ("utm_source", "filamentsok")


def is_filament(item):
    # «Filament > PLA», «Filament > PETG» og så videre; resin, tilbehør og annet tas ikke med.
    ptype = sf.val(item, "product_type").split(">")[0].strip().lower()
    return ptype in ("filament", "refill") and not sf.NOT_FILAMENT.search(sf.val(item, "title"))


def with_utm(url):
    """Legger utm_source=filamentsok på lenken (beholder variantparametere), og sørger for https."""
    if not url:
        return url
    if "://" not in url:
        url = "https://" + url.lstrip("/")
    parts = urllib.parse.urlsplit(url)
    query = urllib.parse.parse_qsl(parts.query, keep_blank_values=True)
    if not any(k == UTM[0] for k, _ in query):
        query.append(UTM)
    return urllib.parse.urlunsplit(parts._replace(query=urllib.parse.urlencode(query)))


def convert(xml_bytes, dst):
    old = sf.is_filament
    sf.is_filament = is_filament  # rows_from_feed bruker modulens egen filtrering
    try:
        rows = sf.rows_from_feed(xml_bytes)
    finally:
        sf.is_filament = old
    for r in rows:
        r[0] = with_utm(r[0])
    return sf.write_rows(rows, dst)


def main(argv):
    args = [a for a in argv if not a.startswith("--")]
    if "--sample" in argv:
        src = argv[argv.index("--sample") + 1]
        rest = [a for a in args if a != src]
        dst = rest[0] if rest else "data/filamentlageret.csv"
        data = Path(src).read_bytes()
    else:
        dst = args[0] if args else "data/filamentlageret.csv"
        data = sf.fetch(FEED)
    print(f"Skrev {convert(data, dst)} rader til {dst}")


if __name__ == "__main__":
    main(sys.argv[1:])
