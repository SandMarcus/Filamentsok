import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from tools import lageret_feed as lf  # noqa: E402

FEED = """<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:g="http://base.google.com/ns/1.0"><channel><title>Filamentlageret</title>
<item><g:id>fl-15</g:id><g:title>Bambu Lab PLA Basic – Jadehvit (10100) – 1,75 mm 1 kg – Refill (uten spole)</g:title>
<g:link>filamentlageret.no/product/bambu-lab-pla-basic-1-75mm-1kg/?attribute_pa_farge=jadehvit&amp;attribute_pa_spole=refill</g:link>
<g:image_link>https://x/10100.jpg</g:image_link><g:price>165.00 NOK</g:price><g:availability>in_stock</g:availability><g:color>Jadehvit</g:color><g:product_type>Filament &gt; PLA</g:product_type></item>
<item><g:id>fl-17</g:id><g:title>Bambu Lab PLA Basic – Jadehvit (10100) – 1,75 mm 1 kg – Med spole</g:title>
<g:link>https://filamentlageret.no/product/bambu-lab-pla-basic-1-75mm-1kg/?utm_source=annet</g:link>
<g:image_link>https://x/10100.jpg</g:image_link><g:price>179.00 NOK</g:price><g:availability>out_of_stock</g:availability><g:color>Jadehvit</g:color><g:product_type>Filament &gt; PETG</g:product_type></item>
<item><g:id>fl-99</g:id><g:title>Dyse 0.4 mm</g:title><g:link>https://filamentlageret.no/product/dyse/</g:link><g:price>99.00 NOK</g:price><g:product_type>Tilbehør</g:product_type></item>
</channel></rss>""".encode()


def test_lenker_far_utm_source_og_beholder_variantparametere():
    assert lf.with_utm("filamentlageret.no/p/?a=1&b=2") == "https://filamentlageret.no/p/?a=1&b=2&utm_source=filamentsok"
    assert lf.with_utm("https://x.no/p/") == "https://x.no/p/?utm_source=filamentsok"
    assert lf.with_utm("https://x.no/p/?utm_source=annet") == "https://x.no/p/?utm_source=annet"  # settes ikke to ganger


def test_henter_filament_men_ikke_tilbehor(tmp_path):
    out = tmp_path / "f.csv"
    assert lf.convert(FEED, out) == 2
    rows = list(csv.DictReader(out.open(encoding="utf-8")))
    assert rows[0]["Lenke"] == "https://filamentlageret.no/product/bambu-lab-pla-basic-1-75mm-1kg/?attribute_pa_farge=jadehvit&attribute_pa_spole=refill&utm_source=filamentsok"
    assert rows[0]["Pris"] == "165" and rows[0]["Lager"] == "På lager" and rows[0]["Farge"] == "Jadehvit"
    assert rows[1]["Lager"] == "Utsolgt" and all("Dyse" not in r["Navn"] for r in rows)
