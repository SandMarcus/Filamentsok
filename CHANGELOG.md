# Endringslogg

Versjonsnummeret (`config/version.json`) vises nederst på alle sider. Det økes når siden endres, men ikke for vanlige prisoppdateringer.

## 1.8 (30.12.2026)
- Ny butikk: Filamentlageret (filamentlageret.no). Prisene hentes hver natt fra butikkens Google Shopping-feed, og lenkene har `utm_source=filamentsok` så butikken kan se trafikken fra oss.

## 1.7 (14.12.2026)
- Materie X heter nå 3D Stedet (3dstedet.no). Prisene hentes fra butikkens nye Google Shopping-feed, og lenkene går til den nye nettadressen. Prishistorikken til gamle Materie X-tilbud starter på nytt.

## 1.6 (11.11.2026)
- Ny butikk: 3DFixit (3dfixit.no), filament 1,75 mm. Prisene hentes automatisk hver natt fra butikkens åpne Store API, på samme måte som NorMax3D og Stratum3D.

## 1.5 (5.11.2026)
- Prisendringer: siden viser nå alle tilbud som har endret pris minst én gang i perioden. Før telte bare tilbud der prisen var ulik ved start og nå, så 24 timer kunne gi flere treff enn 3 dager. Lengre perioder inneholder nå alltid alt fra de kortere. Tilbud som gikk ned og tilbake til samme pris får merket «Tilbake til samme pris».
- Prisendringer: ryddigere filtre. Sortering og «Vis» (alle, prisfall, prisøkning) er synlige, og butikk, materiale, størrelse på endring og på lager ligger under «Flere filtre» med antall valgte. Valgte filtre vises som piller som fjernes med ett trykk. Kort forklaring av perioden står over filtrene.
- Oppdatert kort på Funksjoner-siden og engelsk ordliste.

## 1.4 (5.11.2026)
- Prisendringer: velg egne datoer (Fra og Til) i tillegg til siste 24 timer, 3, 7 og 30 dager. Endringen vises som prisen ved starten av tidsrommet mot prisen nå.
- Prisendringer: tidspunktet for når prisen endret seg er fjernet, siden det bare var tidspunktet for byggingen som oppdaget endringen og dermed upresist.
- Prisendringer: ny knapp «Se historikk» på hver butikk med endret pris, som viser prisen over tid som graf og tabell (opptil 30 prisendringer per tilbud).
- Oppdatert kort på Funksjoner-siden og engelsk ordliste (retter også en utdatert engelsk tekst på kortet).

## 1.3 (4.11.2026)
- Nyanser (Rosegull, Kobber, Bronse, Regnbue m.fl.) har nå eget filter rett under Farge, med antall treff. Hurtigvalg-raden under søkefeltet er fjernet, så forsiden blir ryddigere. Søk som «rose gull» setter fortsatt filteret.

## 1.2 (4.11.2026)
- Søket forstår norsk og engelsk: «gull» og «gold» gir samme treff, og «rose gull», «rose-gull» og «rosegold» gir nyansen Rosegull.
- Nyanser (Rosegull, Kobber, Bronse, Regnbue, Neon, Pastell, Mint, Lavendel m.fl.) gjenkjennes på produktnavnet, kan velges som hurtigvalg under søkefeltet og vises som piller over resultatene.
- Nytt kort på Funksjoner-siden og engelsk ordliste for de nye tekstene.

## 1.1 (3.11.2026)
- Versjonsnummer nederst på alle sider.
- Prisendringer: sortering (nyeste, størst prisfall i % og kr, størst prisøkning, laveste pris) og filtre (retning, butikk, materiale, størrelse på endring, på lager).

## 1.0 (2.11.2026)
- Ny side: Prisendringer (prishistorikk, 24 timer til 30 dager, lenker til andre butikker).
- Nye butikker: Fjord3D. Merkene Fjord3D og Gilford gjenkjennes.
- Dustin vurdert, men ikke tatt i bruk (blokkerer automatiske kall).
