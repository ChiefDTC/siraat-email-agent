# Personable (SMS-agents Sam en Alex): attributie-update, 3 dec 2026

Vervolg op `2026-11-24-impact-abandoned-flows.md`, zelfde methode. Bronnen: Slack #personable-siraat (volledige geschiedenis 14 okt t/m 3 dec, inclusief threads), Klaviyo (flow-series checkout QUBUQV, cart TZG9Mx, browse WdRz5k + QNZyEb; 11.842 Placed Order-events 23 nov t/m 2 dec; Received/Opened/Clicked Email per koper; SMS-afmeldingen), Shopify ShopifyQL (kortingscodes, winkelomzet). Alleen gelezen, niets aangepast. Periode in de data: 26 nov t/m 2 dec 2026 (UTC-dagen in Klaviyo, winkeltijd in Shopify). Het Personable-dashboard telt 27 nov t/m 3 dec, dus een dag verschoven.

## 1. Tijdlijn uit Slack

| Datum | Wat | Bron (rol) |
|---|---|---|
| 14 okt | Gedeeld kanaal geopend; Personable vraagt kennisdocumenten en CS-SOP's; contract "in platform sign up". | Personable (accountlead) |
| 15 okt | Siraat stuurt bedrijfsgegevens, Personable stuurt het contract. Vraag om de SMS-integratie (Klaviyo SMS) te koppelen. | Personable (onboarding) |
| 16 okt | Eerste verkoop gezien. Volume "insanely low" (3 gesprekken per dag). Kanaal: abandoned checkout/cart (ACR/Cart). | Floris, Personable |
| 17 okt | Betalen per kaart via Whop: eerste afschrijving dekt "from when you started to today", daarna "charges run nightly for the fees from orders we recovered that day". | Personable (billing) |
| 19 okt | Floris: "we're paying 15% on every order you guys recover, but some of those people probably would've come back through our emails anyway ... is it anyone you texted or only people who replied or clicked your link?" Antwoord: "We want incrementality", "one transaction ... led us to change an internal attribution model", "getting a detailed answer over later". Een uitgewerkt antwoord staat nergens in het kanaal. | Floris, Personable (accountlead) |
| 23 okt | Slechts ~12% van de abandoned checkouts is per SMS bereikbaar; SMS-opt-in aan in checkout, consenttekst. | Personable (onboarding) |
| 3 tot 4 nov | 35 gesprekken in 7 dagen, ~35% reply rate. | Personable (accountlead) |
| 5 nov | Siraat geeft de mailcode BF-CVX79 (extra 10%, "used for abandoned especially") door aan Personable. | Floris |
| 7 tot 11 nov | Gratis titanium snijplank als SMS-aanbod, op 11 nov uitgezet. | Personable (onboarding) |
| 12 nov | Nieuwe Klaviyo API-key (Metrics: Read erbij) "to scale up and add a ton more volume to your flows". | Personable (billing) |
| 14 tot 15 nov | "we have started to scale", "just dropped another 17k on new lines". Text Us-embed: code geïnstalleerd, live op de 12-delige set-PDP op 18 nov. | Personable (accountlead), Floris |
| 18 nov | Attributie-bug: orders met telefoon alleen in het bezorgveld werden niet gematcht; "we are NOT billing the difference"; "we are also shrinking our attribution window". | Personable (accountlead) |
| 19 nov | Personable crediteert gesprekken die "did not deserve credit". Floris: Text Us maximaal 5% korting, want "15% personable, 15% off, 30% less margin". | Personable (accountlead), Floris |
| 21 nov | Floris vraagt lagere codes (5%); afspraak wordt 10% ("yes, i say we do 10%", "Lets see for 10% now"). Vanaf 22 nov SAM10 in plaats van SAM15. | Floris, Personable (accountlead) |
| 25 nov | Personable wil een "hail mary code" voor post-purchase upsell/cross-sell; "for siraat its going to take a slightly bigger code". | Personable (accountlead) |
| 26 nov | "just got welcome flow up for you guys, should see a shit ton more volume". Dezelfde dag eerste ALEX10-orders (26 orders). | Personable (onboarding) |
| 27 tot 30 nov | Agents krijgen ook campagnecodes door: BF499 (12-delig $499), LUCKY499, FLASH119, en op 30 nov SPECIALSET ($100 af, set $549) met als reden van Floris: "Because we also have to pay commission to personable". | Floris, Personable (support) |
| 28 nov | Kaart werd steeds geweigerd, saldo liep op; nieuwe kaart gekoppeld. | Personable (billing), Floris |

Startdata per kanaal (afgeleid uit Slack en codes): ACR/Cart vanaf ~16 okt (laag volume tot 14 nov); Text Us live 18 nov (breder vanaf ~20 tot 24 nov); Upsell besproken 7 en 25 nov, zichtbaar als ALEX20/ALEX25 vanaf 27 nov; Welcome live 26 nov. Het dashboard noemt "subscriptions tracked since Nov 3".

Wat er NIET in Slack staat: geen afspraak over een holdout of controlegroep, geen wachttijd na de eerste mail, geen schriftelijke attributieregel (venster, alleen replies of iedereen die een tekst kreeg), geen limiet per kanaal voor kortingen behalve de 10%-afspraak van 21 nov.

## 2. Verdienmodel

- 15% commissie op de omzet van orders die Personable "recovered" noemt (Floris 19 okt en 19 nov, niet tegengesproken). Geen vaste fee genoemd.
- Nachtelijke afschrijving via Whop voor de orders van die dag.
- Dashboard 27 nov t/m 3 dec: "attributed revenue, what you're billed on" $155.520,54, dus een fee van ongeveer **$23.328 voor die week**. "Recovered, not billed" $50.164 (138 orders) wordt niet gefactureerd.
- Attributieregel: niet vastgelegd. Uit de data blijkt dat de gefactureerde omzet vrijwel precies gelijk is aan de orders met een agentcode: Shopify ALEX*/SAM* 26 nov t/m 2 dec = $157.844 (Klaviyo: 441 orders, $159.899, AOV $363) tegen dashboard $155.521 bij 426 orders, AOV $365. De $50k "not billed" zijn waarschijnlijk orders die via telefoonnummer gematcht zijn zonder agentcode (bijvoorbeeld met BF499/LUCKY499). Dat is een afleiding, geen bevestiging.

## 3. Cijfers

Personable-codes in Shopify, 26 nov t/m 2 dec:

| Code | Orders | Omzet (total sales) | Korting |
|---|---|---|---|
| ALEX10 | 407 | $148.176 | $16.487 |
| ALEX25 | 9 | $1.810 | $587 |
| ALEX20 | 4 | $2.186 | $539 |
| SAM15 | 9 | $1.738 | $455 |
| SAM10 | 7 | $3.673 | $405 |
| SAM25 | 1 | $262 | $87 |
| **Totaal** | **437** | **$157.844** | **$18.560** |

Winkel in dezelfde week: 9.850 orders, $3.016.810 total sales, $152.456 korting. Personable-codes = **5,2% van de winkelomzet** (week ervoor, 19 t/m 25 nov, SAM-codes ~129 orders, ~$45k, 3,3%). De dashboardclaim van $205.685 is 6,8% van de winkelomzet. Codes die agents ook uitdeelden maar die ook in mails stonden (BF499 207 orders, LUCKY499 146, FLASH119 37, SPECIALSET 2) zijn hier niet meegeteld; we kunnen niet zien wie van die kopers via SMS kwam.

Abandoned flows (Klaviyo, conversie Placed Order):

| Periode | Checkout ontv / orders / omzet / $ per ontv | Cart | Browse | Flowomzet per unieke checkout-starter | Winkelomzet per unieke checkout-starter | Personable-orders / omzet |
|---|---|---|---|---|---|---|
| Voor, 26 okt t/m 8 nov (14 d) | 5.161 / 91 / $28.498 / $5,52 | 10.646 / 122 / $33.909 / $3,19 | 16.542 / 60 / $13.977 / $0,84 | $9,84 | $177 | 15 / $5.744 |
| Na, 9 t/m 22 nov (14 d) | 7.667 / 148 / $44.148 / $5,76 | 17.792 / 206 / $61.842 / $3,48 | 44.112 / 183 / $45.173 / $1,02 | $13,51 | $220 | 190 / $57.067 |
| Week 19 t/m 25 nov (7 d) | 3.979 / 88 / $27.628 / $6,94 | 9.348 / 106 / $33.735 / $3,61 | 25.730 / 125 / $35.237 / $1,37 | $16,86 | $234 | ~129 / ~$45k |
| **BFCM 26 nov t/m 2 dec (7 d)** | **5.922 / 169 / $54.913 / $9,27** | **14.631 / 195 / $69.573 / $4,76** | **37.740 / 208 / $55.982 / $1,48** | **$16,12** | **$261** | **441 / $159.899** |

Unieke checkout-starters BFCM-week 11.195 (week ervoor 5.729), unieke add-to-carts 15.809 (8.864).

**Hield de flowomzet stand?** Ja per ontvanger: checkout $6,94 naar $9,27, cart $3,61 naar $4,76, browse $1,37 naar $1,48, alle drie het hoogste tot nu toe. Per unieke checkout-starter zakte de flowomzet licht ($16,86 naar $16,12, min 4%) terwijl de winkelomzet per checkout-starter met 11% steeg. Dat is een zwak signaal dat Alex een deel van de mailconversies wegneemt, maar binnen de ruis van een BFCM-week met veel kortingscodes.

## 4. Overlap en dubbeltelling

Per Personable-order (441 orders met ALEX*/SAM*, 26 nov t/m 2 dec) gekeken naar mails in de 3 dagen voor de order:

| Groep | Orders | Omzet |
|---|---|---|
| Kreeg een mail (flow of campagne) | 400 (91%) | |
| Kreeg een abandoned-flowmail (checkout, cart of browse) | 277 (63%) | $101.779 |
| Kreeg geen enkele mail | 41 (9%) | $14.267 |
| **Opende of klikte een mail (Klaviyo telt deze ook mee)** | **154 (35%)** | **$58.567** |
| waarvan via abandoned flow (checkout 25, cart 42, browse 31, overlap mogelijk) | 82 | $30.625 |
| waarvan via campagne | 40 | $14.116 |
| Klikte een mail (strikt) | 69 | $26.674 |
| Order binnen 1 uur na eerste abandoned-flowmail | 105 | $39.015 |

Mediaan tussen eerste abandoned-flowmail en order: 2,4 uur (vorige meting 3,9 uur). 130 orders binnen 2 uur, 166 binnen 4 uur. In november was de overlap 79% (abandoned flow) en 29% open/klik; nu ontvangt 63% een abandoned-flowmail (Alex bereikt via de welcome flow ook mensen buiten de abandoned flows) en is 35% ook in Klaviyo toegeschreven.

**Dubbel geteld en wat het kost (15% commissie):**

| Schatting | Omzet dubbel | Fee per week |
|---|---|---|
| Ruim: open of klik op een mail binnen 3 dagen | $58.567 | **$8.785** |
| Alleen abandoned-flowmail geopend of geklikt | $30.625 | $4.594 |
| Strikt: mail geklikt | $26.674 | $4.001 |
| Order binnen 1 uur na eerste flowmail (mail deed waarschijnlijk het werk) | $39.015 | $5.852 |

Middenschatting: **ongeveer $4.600 tot $8.800 per week aan commissie op omzet die Klaviyo ook claimt**, ofwel 20 tot 38% van de fee. Let op: Apple Mail Privacy maakt opens te hoog, dus de ruime schatting is een bovengrens; de strikte (klik) is een ondergrens. Dubbeltelling bewijst nog geen niet-incrementaliteit: iemand kan de mail openen en toch pas na de tekst kopen.

## 5. Kortingskosten

- Korting op Personable-codes: **$18.560 in 7 dagen**, gemiddeld $42 per order (AOV $363). Dat is 12% van alle korting in de winkel die week, bij 5% van de omzet.
- ALEX10 is 10% bovenop BFCM-prijzen; ALEX20/ALEX25 en SAM15/SAM25 komen nog steeds voor (23 orders, $1.668 korting), terwijl op 21 nov 10% is afgesproken.
- Totale kosten van Personable deze week: fee ~$23.328 + korting ~$18.560 = **~$41.900, ongeveer 27% van de gefactureerde omzet**. Op de 105 orders binnen een uur na de eerste mail ging ~$39k omzet, waarop Siraat zowel korting als fee betaalde.

## 6. Opt-out

- Dashboard: SMS opt-out 3,1%, plus 35%.
- Klaviyo, afmeldingen Text Messaging Marketing per week: 997 (12 t/m 18 nov), 2.118 (19 t/m 25 nov), 5.286 (26 nov t/m 2 dec). Ontvangen Klaviyo-SMS steeg van 49.570 naar 114.710, de ratio bleef 4,3% naar 4,6%. Ongeveer de helft (2.522) hangt aan Klaviyo-SMS-campagnes (BFCM-campagnes van Homestead). Afmeldingen zonder Klaviyo-campagne (STOP-reply zonder campagne, of zonder methode, mogelijk via API/sync van Personable) stegen van 1.133 naar 2.764 (plus 144%), sneller dan de orders (plus 111%). Wie welke afmelding veroorzaakt is niet hard te scheiden; Personable's eigen afmeldingen zitten maar deels in Klaviyo.

## 7. Confounders

- BFCM: orders per dag ~670 naar ~1.400, intentie en conversie veel hoger; flows profiteren daar ook van.
- Welcome-kanaal van Personable live op 26 nov, precies bij de start van de piek: groei van 129 naar 441 orders komt deels door een nieuw kanaal, niet alleen door "betere" recovery.
- Veel codes tegelijk (BF499, LUCKY499, SIR-7K2Q9, BF-CVX79, FLASH*), en agents delen mailcodes ook uit; dat maakt toewijzing per code onzuiver.
- Geen holdout, dus incrementaliteit blijft onbewezen. Het dashboard meldt zelf een lagere recovery rate (17,1%, min 9%) bij meer gesprekken.
- Verzendvertragingen (Slack, eind nov) kunnen de reply-volumes en opt-outs beïnvloeden.

## 8. Conclusie

Personable over-claimt niet in de zin dat de getallen verzonnen zijn: de gefactureerde $155,5k komt vrijwel exact overeen met orders die een ALEX/SAM-code gebruikten. Maar "attributed" betekent hier "gebruikte onze kortingscode", en dat is geen bewijs van extra omzet. 91% van die kopers had in de 3 dagen ervoor een mail van ons, 35% opende of klikte die (Klaviyo telt ze dus ook), en een kwart kocht binnen een uur na de eerste flowmail. De flows zelf houden stand per ontvanger, dus er is geen zichtbare schade aan de mail, maar Siraat betaalt dubbel: 15% fee plus gemiddeld 11% korting op een flink deel van orders die waarschijnlijk ook zonder SMS waren gekomen. Geschatte verspilling aan fee: $4,6k tot $8,8k per week, plus het grootste deel van de $18,6k korting op die orders. De dashboardclaim van $205,7k (inclusief "not billed") moet je niet als incrementele omzet lezen.

## 9. Aanbevelingen voor de afspraak met Personable

1. **Holdout van 15%** van alle in aanmerking komende shoppers (ACR, Cart, Welcome), willekeurig op profielniveau, 4 weken lang. Personable factureert niets op de holdout; vergelijk omzet per shopper (mail + SMS + direct) tussen beide groepen. Fee daarna alleen op het aantoonbare verschil, of de 15% verlagen naar het gemeten incrementele aandeel.
2. **Wachttijd na de eerste mail**: geen eerste SMS binnen 2 uur na de eerste abandoned-flowmail (checkout C1 op 10 min, cart K1 op 15 min), en geen SMS als de flowmail al geklikt is. Dat raakt de 105 orders ($39k) die binnen een uur kochten.
3. **Kortingscap**: maximaal 10% (ALEX10) voor ACR/Cart/Welcome, 5% voor Text Us (afspraak 19 nov), en geen stapeling op campagnecodes (BF499, LUCKY499, SPECIALSET, FLASH119). ALEX20/ALEX25/SAM15/SAM25 laten verlopen; upsellcode alleen na overleg en alleen na de eerste order. Eerst zonder code proberen (vraag beantwoorden), code pas als laatste stap.
4. **Attributieregel vastleggen** (schriftelijk, want die ontbreekt nu): een order telt alleen als (a) de shopper in het gesprek heeft geantwoord, (b) de order binnen 24 uur na het laatste agentbericht valt, en (c) er in die 24 uur geen klik op een Klaviyo-mail was. Orders die alleen een mailcode gebruiken tellen niet. Bij overlap met een geopende mail: 50/50 of niet factureren.
5. **Transparantie**: wekelijkse export per order (ordernummer, kanaal, tijd eerste tekst, tijd reply, code) zodat wij de overlap zelf kunnen nalopen; dat is al sinds 3 nov gevraagd.
6. **Opt-out-grens**: als de opt-out boven 3% blijft, volume per shopper verlagen (maximaal 2 teksten zonder antwoord).
