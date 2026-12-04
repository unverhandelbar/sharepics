# Unbeirrbarer Pessimismus – fortgeschrieben bis WEO 2026

Deutsche Fortschreibung der Economist-Grafik „Unshakable pessimism“ (2024, Quelle IEA): jährlicher weltweiter Zubau erneuerbarer Stromkapazität (rot) vs. IEA-Prognosen (grau). Ergänzt um Ist-Werte 2024/2025, die Jahresprognose 2026 und die seither erschienenen World Energy Outlooks 2024, 2025 und 2026 – nach derselben Methodik wie die Vorlage.

## Methodik (wie Vorlage, rekonstruiert und geprüft)

- **Rot:** Ist-Zubau laut IEA, am Ende ergänzt um die aktuelle IEA-Jahresprognose (Vorlage: „2024 forecast“; hier: „Prognose 2026“, gestrichelt).
- **WEO 2026 nicht dargestellt** (bewusste Entscheidung zugunsten der Lesbarkeit). Werte in der CSV: Start 733 (2026, Prognose), 715 (2035), 689 GW (2040).
- **Grau:** je World Energy Outlook eine Linie. Szenario mit bestehenden Politiken, untere Schätzung (bis 2019 Current Policies, 2020–2024 Stated Policies, da kein CPS veröffentlicht; ab 2025 wieder Current Policies).
  - Start im Erscheinungsjahr des WEO auf der roten Linie.
  - Punkte = Ø jährlicher Nettozubau je Periode, berechnet als Differenz der installierten EE-Kapazität (Annex A, Tab. A.3a „World electricity sector“) geteilt durch die Jahre; eingezeichnet am Periodenende.
- **Prüfung an der Vorlage:**
  - WEO 2022 STEPS: 3 278 GW (2021) → 6 707 (2030) → 10 666 (2040) ⇒ Ø 381 GW/Jahr bei 2030, Ø 396 bei 2040. Economist-Linie (digitalisiert): ~379 / ~389. ✔
  - WEO 2023 STEPS: 3 629 (2022) → 8 611 (2030) → 11 949 (2035) → 14 965 (2040) ⇒ 623 / 668 / 603. Economist: ~624 / ~643 / ~630. 2030 ✔; 2035/2040 weichen um ~25 GW ab (Ursache unklar; möglicherweise andere Periodenaufteilung oder Ablesefehler).

## Szenarienwechsel ab WEO 2025 (Sensitivität)

Die IEA hat 2025 das Current Policies Scenario (CPS) wieder eingeführt. Nach der Vorlagen-Regel („untere Schätzung“) wird ab 2025 das CPS gezeigt. Der Knick der WEO-2025-Linie geht überwiegend auf diesen Wechsel zurück:

| Ø GW/Jahr | WEO 2024 STEPS | WEO 2025 STEPS | WEO 2025 CPS | WEO 2026 STEPS | WEO 2026 CPS |
|---|---|---|---|---|---|
| bis 2035 | 789 (bis 2030) / 865 (2030–35) | 795 | 702 | 803 | 715 |
| 2035–2040 | 776 | 770 | 603 | 798 | 689 |

Im STEPS-Vergleich bleibt das Niveau über die Jahrgänge 2024–2026 weitgehend stabil (~770–860 GW/Jahr).

## Datenbasis

| Wert | Status | Quelle |
|---|---|---|
| Ist 2000–2023 | digitalisiert (Näherung, ca. ±5 GW) | The Economist (2024) nach IEA; 2023 ≈ 560 GW deckt sich mit IEA |
| Ist 2024 ≈ 690 GW | eigene Berechnung | 800 GW / 1,16 (IEA Global Energy Review 2026: 2025 = 800 GW, +16 %); IEA Renewables 2025 nannte 683 GW |
| Ist 2025 = 800 GW | amtlich (IEA) | IEA Global Energy Review 2026 |
| Prognose 2026 = 733 GW | amtlich (IEA) | IEA Renewables 2026, Kap. 1: „decline 11% to 733 GW in 2026“. Daraus implizit ~824 GW für 2025 – die IEA hat 2025 gegenüber dem Global Energy Review (800 GW) offenbar nach oben revidiert. Die rote Linie zeigt für 2025 weiterhin den veröffentlichten Wert 800 GW; der sichtbare Rückgang (−8 %) ist daher kleiner als die von der IEA genannten −11 %. |
| WEO-Linien bis 2023 | digitalisiert (Näherung) | The Economist (2024) |
| WEO 2024 (STEPS) | eigene Berechnung aus amtl. Tabelle | Tab. A.3a S. 299: 4 246 (2023) / 9 768 (2030) / 14 095 (2035) / 17 974 GW (2040) → Start 690 (2024), 789 (2030), 865 (2035), 776 (2040) |
| WEO 2025 (CPS) | eigene Berechnung aus amtl. Tabelle | Tab. A.3a S. 418: 4 935 (2024) / 12 652 (2035) / 15 665 GW (2040) → Start 800 (2025), 702 (2035), 603 (2040) |
| WEO 2026 (CPS) – nicht geplottet | eigene Berechnung aus amtl. Tabelle | Tab. A.3a S. 456: 5 779 (2025) / 12 932 (2035) / 16 377 GW (2040) → Start 733 (2026), 715 (2035), 689 (2040) |

## Einschränkungen

- WEO 2025 und 2026 enthalten im Annex keine 2030-Spalte; die erste Periode reicht daher bis 2035.
- Nettozubau (Kapazitätsdifferenz) unterschätzt den Bruttozubau, sobald Altanlagen ersetzt werden.
- IEA vs. IRENA: IRENA meldet für 2025 nur 692–693 GW (Differenz v. a. Solar-PV). Durchgängig IEA-Basis wie in der Vorlage.
- WEO-Annex A steht unter CC BY-NC-SA 4.0 (Haupttext CC BY 4.0).

## Dateien

- `daten/daten_ist.csv`, `daten/daten_prognosen.csv` – Daten inkl. Status und Quelle (Prüfreihe `pruef_weo2023` wird nicht geplottet)
- `grafik.py` – erzeugt `grafik/ee_prognosen.png` (2160 × 2700 px), `.svg` und `.pdf`

## Quellen

- IEA (2022–2026), World Energy Outlook, Annex A, Tab. A.3a (CC BY-NC-SA 4.0)
- IEA (2026), Global Energy Review 2026; Renewables 2026 (CC BY 4.0)
- The Economist (2024), „Unshakable pessimism“, Quelle IEA

Grafik: Dr. Florian Rauser, CC BY 4.0
