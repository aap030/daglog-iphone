# Trigger-kandidaten per hoofd titel (2026-04-25)

**Dubbele export:** lokaal `data/` en op de SD-kaart: map **gegenereerde-hoofdtitels** op de hoofdmap van de kaart: `/Volumes/sdKAARTJ/gegenereerde-hoofdtitels/`

**Voor bewerken in Excel/Numbers:** zie `trigger-kandidaten-review.csv` (puntkomma) — kolom `ok` = `j` als die trigger in de app mag. Daarna: kopieer goede regels naar `triggers-goedgekeurd.json` of vul die JSON direct, run `python3 data/verwerk-triggers-naar-bundle.py` en ververs de webapp (map + `triggers-bundle.js`).

**Bron:** CSV (kolom *Beschrijving*), `tijd tabellen v1 kopie.docx`, korte regels in `Placeholderlijst kopie.docx`, en clip-/bin-namen in `voorbeelden/het premier bestand/tijd kopie.prproj`.

**Matching (ruw):** niet hoofdlettergevoelig; gedeeltelijke overeenkomst, woord-dekking, `difflib`-verhouding. Dit is een **hulplijst om handmatig** te keuren, niet gegarandeerde triggers.

**Hoe jij kiest (volgende stap):** loop per `###` (hoofd titel) door de streepjes. Goed = later als trigger opnemen; weg = laten. Dubbele zinnen onder verschillende titels hoort handmatig te worden opgeschoond (ruis, samenstellingen, typfouten).

**Premiere:** in dit voorbeeldproject zitten vooral *bestands*namen (`1.mp4`, `scrollen.mp4`); fysiek **schalen/over elkaar in nests** in de tijdlijn is niet automatisch in deze run uitgelezen—dat vraagt per dag een aparte projectexport of scripter met sequence-structuur.

---

## Mogelijk samenstellingen (2+ titels in één zin, ruwe detectie)

- 1× `Gedouched en plaat schoongemaakt`
  - titels: douche, plaat
- 1× `Inpakken en aankleden`
  - titels: aankleden, inpakken
- 2× `Kletsen papa mama inpakken schoenen aan plassen`
  - titels: kletsen papa mama, inpakken
- 2× `Knuffelen sokken en aankleden`
  - titels: aankleden, sokken
- 1× `Lezen in de trein`
  - titels: lezen, trein
- 1× `Treinreis cr  en lezen`
  - titels: lezen, trein
- 1× `Visialisaties lezen en plaat`
  - titels: lezen, plaat

## Per hoofd titel — kandidaten (originele spelling uit je data)

### 6anneliesamenzijn
- `6anneliesamenzijn.mp4`
- `Anne doet bijdehand` *(zelfde lower-case zin ×2 in bron)*
- `Annelie` *(zelfde lower-case zin ×8 in bron)*
- `Annelie gebeld`
- `Annelie gekieteld`
- `anneliesamenzijn` *(zelfde lower-case zin ×2 in bron)*
- `banaanmythelfenittdat`
- `Bus annelie` *(zelfde lower-case zin ×3 in bron)*
- `Isa annelie` *(zelfde lower-case zin ×2 in bron)*

### 7koken
- `7koken.mp4`
- `Gekookt` *(zelfde lower-case zin ×2 in bron)*
- `Isa koken` *(zelfde lower-case zin ×2 in bron)*
- `Klaar met koken en de afwas`
- `koken` *(zelfde lower-case zin ×3 in bron)*
- `Soort van klaar met koken`

### aankleden
- `10 Aankleden`
- `aangekeled`
- `aangekleed` *(zelfde lower-case zin ×2 in bron)*
- `Aangekleed annelie` *(zelfde lower-case zin ×2 in bron)*
- `Aangekleed en gedanst`
- `Aangekleed en l;enzen in`
- `Aangekomen bij bushalte dus lopen maar ook opstaan dus aankleden tanden poetsen`
- `aankleden` *(zelfde lower-case zin ×4 in bron)*
- `Aankleden met filmen`
- `aankleden.mp4`
- `Anne doet bijdehand` *(zelfde lower-case zin ×2 in bron)*
- `Apa bronnen` *(zelfde lower-case zin ×3 in bron)*
- `Balance`
- `Bank afgehaald` *(zelfde lower-case zin ×2 in bron)*
- `editten` *(zelfde lower-case zin ×3 in bron)*
- `Half wakker worden`
- `Ineens yt`
- `Inpakken en aankleden`
- `Isa annelie` *(zelfde lower-case zin ×2 in bron)*
- `Klaar aanmelding`
- `Knuffelen sokken en aankleden` *(zelfde lower-case zin ×2 in bron)*
- `Ochtendseks aankleden yannick zijn ongeduld sussen mijn vader bellen`
- `Poep aankelden` *(zelfde lower-case zin ×2 in bron)*
- `Poepen aankleden` *(zelfde lower-case zin ×2 in bron)*
- `takenlijst` *(zelfde lower-case zin ×2 in bron)*

### Aankleden (10)
- `Aangekleed en gedanst`
- `Aangekleed en l;enzen in`
- `Ineens yt`
- `Nested Sequence 06`
- `Nested Sequence 10`
- `Nested Sequence 101`
- `Nested Sequence 102`
- `Nested Sequence 103`
- `Nested Sequence 104`
- `Nested Sequence 105`
- `Nested Sequence 107`
- `Nested Sequence 108`
- `Nested Sequence 109`
- `Nested Sequence 110`
- `Nested Sequence 120`
- `Nested Sequence 130`
- `Nested Sequence 140`
- `Nested Sequence 150`
- `Nested Sequence 190`
- `Nested Sequence 210`
- `Nested Sequence 310`
- `Nested Sequence 410`
- `Nested Sequence 50`
- `Nested Sequence 60`

### action
- `197 action`
- `Basic Correction`
- `Correction`
- `Creative`
- `Focus Position`
- `Position`
- `Rotation`
- `Saturation`
- `Terug rondje winkelcentrum: schoenmaker en action`
- `Tint`
- `Transition Timing`

### action (197)
- *(geen duidelijke match in deze ruwe data; kies of verzin 1–2 korte triggers om te goedkeuren)*

### afscheid Annelie (137)
- `("0:13", "Annelie gebeld"),`
- `("10:15", "Met annelie mee half door snoozen en annelie zieli vinden tot annelie vetrok"),`
- `("9:45", "Wakker annelie wekker"),`
- `137 afscheid Annelie`
- `2 uur lang wekker negeren en doorsnoozen en annelie bellen`
- `3 broodje gegeten en mees annelie gekletst`
- `Aangekleed annelie` *(zelfde lower-case zin ×2 in bron)*
- `Aangekomen bij annelie`
- `Al een tijd bij annelie thuixs en de tijd niet goed bijgehouden`
- `Annelie` *(zelfde lower-case zin ×8 in bron)*
- `Annelie bellen28.mp4`
- `Annelie die vertrekt`
- `Annelie gebeld`
- `Annelie gekieteld`
- `Annelie Tanden gepoetst video teruggeken geheel` *(zelfde lower-case zin ×2 in bron)*
- `Broodje gemaakt en ontbeten met annelie`
- `Bus annelie` *(zelfde lower-case zin ×3 in bron)*
- `Channel`
- `Doei kusjes annelie`
- `Filmpje kijken delerium dacht ik met annelie tot annelie het te eng vond` *(zelfde lower-case zin ×2 in bron)*
- `Gebeld over school en met annelie geknuffelt`
- `Gefietst en korte klets met Annelie`
- `Geschreven met annelie gebeld gepoept en tanden gepoetst`
- `Isa annelie` *(zelfde lower-case zin ×2 in bron)*
- `Met annelie liedjes gelusierd`
- `Met annelie mee half door snoozen en annelie zieli vinden tot annelie vetrok`
- `Naar bed tanden gepoetst gekletst met mees en annelie`
- `Naar huisgelopen en broodje gemaakt en annelie gebveld heel even met de vraag of broodje lekker was`
- `Nested Sequence 107`
- `Nested Sequence 177`
- `Nested Sequence 217`
- `Nested Sequence 237`
- `Nested Sequence 317`
- `Nested Sequence 327`
- `Nested Sequence 337`
- `Nested Sequence 347`
- `Nested Sequence 357`
- `Nested Sequence 367`
- `Nested Sequence 37`
- `Nested Sequence 370`
- `Nested Sequence 371`
- `Nested Sequence 372`
- `Nested Sequence 373`
- `Nested Sequence 374`
- `Nested Sequence 375`
- `Nested Sequence 376`
- `Nested Sequence 377`
- `Nested Sequence 387`
- `Nested Sequence 417`
- `Ontbijt maken liftmoment annelie` *(zelfde lower-case zin ×2 in bron)*
- `Spullen gepakt liedjes geluisterd met annelie`
- `Tandengepoetst gepoept gekletst met annelie en mees.`
- `Tosti gegegeten nog geprobeerd te ontsnappen annelie opgehaald met yannick ontsnapt aan de deep state`
- `Tourtje annelie zangschool`
- `Wakker annelie wekker`

### annelie en isa slapen kijken
- `2bananen en tomaat eetloopje`
- `Aangekleed en l;enzen in`
- `Anne doet bijdehand` *(zelfde lower-case zin ×2 in bron)*
- `Annelie` *(zelfde lower-case zin ×8 in bron)*
- `Annelie die vertrekt`
- `Annelie en isa` *(zelfde lower-case zin ×2 in bron)*
- `Annelie gekieteld`
- `Bankkussens weer er in gedaan` *(zelfde lower-case zin ×2 in bron)*
- `Filmpje kijken delerium dacht ik met annelie tot annelie het te eng vond` *(zelfde lower-case zin ×2 in bron)*
- `Ik ben thuis  dus  gefietst`
- `isa` *(zelfde lower-case zin ×8 in bron)*
- `Isa annelie` *(zelfde lower-case zin ×2 in bron)*
- `Tandjes poetsen lensjes en nu slaapje`
- `Weer ogen openen`

### Annelie knuffelen (90)
- `("0:13", "Annelie gebeld"),`
- `("10:15", "Met annelie mee half door snoozen en annelie zieli vinden tot annelie vetrok"),`
- `("9:45", "Wakker annelie wekker"),`
- `2 uur lang wekker negeren en doorsnoozen en annelie bellen`
- `3 broodje gegeten en mees annelie gekletst`
- `90 Annelie knuffelen`
- `Aangekleed annelie` *(zelfde lower-case zin ×2 in bron)*
- `Aangekomen bij annelie`
- `Ab (annelie bellen)`
- `Al een tijd bij annelie thuixs en de tijd niet goed bijgehouden`
- `Annelie` *(zelfde lower-case zin ×8 in bron)*
- `Annelie bellen` *(zelfde lower-case zin ×2 in bron)*
- `Annelie bellen28.mp4`
- `Annelie die vertrekt`
- `Annelie gebeld`
- `Annelie gekieteld`
- `Annelie gekieteld en yt`
- `Annelie kletsen en knuffelen` *(zelfde lower-case zin ×2 in bron)*
- `Annelie Tanden gepoetst video teruggeken geheel` *(zelfde lower-case zin ×2 in bron)*
- `Broodje gemaakt en ontbeten met annelie`
- `Bus annelie` *(zelfde lower-case zin ×3 in bron)*
- `Doei kusjes annelie`
- `Filmpje kijken delerium dacht ik met annelie tot annelie het te eng vond` *(zelfde lower-case zin ×2 in bron)*
- `Gebeld over school en met annelie geknuffelt`
- `Gefietst en korte klets met Annelie`
- `Geschreven met annelie gebeld gepoept en tanden gepoetst`
- `Isa annelie` *(zelfde lower-case zin ×2 in bron)*
- `Met annelie knuffelen`
- `Met annelie liedjes gelusierd`
- `Met annelie mee half door snoozen en annelie zieli vinden tot annelie vetrok`
- `Naar bed tanden gepoetst gekletst met mees en annelie`
- `Naar huisgelopen en broodje gemaakt en annelie gebveld heel even met de vraag of broodje lekker was`
- `Ontbijt maken liftmoment annelie` *(zelfde lower-case zin ×2 in bron)*
- `Samen met annelie in bed knuffelen en kletsen`
- `Spullen gepakt liedjes geluisterd met annelie`
- `Tandengepoetst gepoept gekletst met annelie en mees.`
- `Tosti gegegeten nog geprobeerd te ontsnappen annelie opgehaald met yannick ontsnapt aan de deep state`
- `Tourtje annelie zangschool`
- `Wakker annelie wekker`

### annelie Laten schrikken (169)
- `169 annelie Laten schrikken`
- `Annelie` *(zelfde lower-case zin ×8 in bron)*
- `Tanden gepoetst geplast uitgekleed en annelie laten schrikken`

### Annelies koelkast schimmelcheck (173)
- `173 Annelies koelkast schimmelcheck`
- `Annelie` *(zelfde lower-case zin ×8 in bron)*
- `Annelie koelkast schimmel check en aangekleed`

### apa bronvermelding maken (241)
- `241 apa bronvermelding maken`
- `Apa bronnen` *(zelfde lower-case zin ×3 in bron)*
- `Klaar aanmelding`
- `Praat en ontbijtbeeld gemaakt`

### Apotheekbezoek (153)
- `Nested Sequence 153`

### appel eten (183)
- `183 appel eten`
- `appel` *(zelfde lower-case zin ×2 in bron)*

### Appen (67)
- `67 Appen`
- `Annelie appen en poepen` *(zelfde lower-case zin ×2 in bron)*
- `appen` *(zelfde lower-case zin ×9 in bron)*
- `Appen tanden poetsen` *(zelfde lower-case zin ×2 in bron)*
- `Met annelie grappig appen`

### appotheekbezoek
- *(geen duidelijke match in deze ruwe data; kies of verzin 1–2 korte triggers om te goedkeuren)*

### atroid city
- `atroid city.mp4`
- `Film 2 verder gekeken astroid city`
- `Film af atsroid city`
- `Opacity`

### autorit (19)
- `"12:35\tNaald vervangen hout op school en autorit heen",`
- `"12:50\tAutorit terug",`
- `"14:25\tAutorit terug",`
- `19 autorit,`
- `autorit` *(zelfde lower-case zin ×3 in bron)*
- `Autorit filmend` *(zelfde lower-case zin ×2 in bron)*
- `Autorit muziek luisteren papa mama` *(zelfde lower-case zin ×2 in bron)*
- `Autorit terug`
- `Naald vervangen hout op school en autorit heen`
- `print(row)`

### bad ice cream
- `Add color`
- `Bad ice cream gespeeld en gefilmd`
- `Bad ice cream met isa`
- `Bad ice cream solo`
- `bad ice cream v2.mp4`
- `Basic Correction`
- `Blend With Original`
- `Hack react`
- `RGB Curves`

### bad ice cream v2
- `bad ice cream v2.mp4`
- `Basic Correction`

### Bakfiets (13)
- `13 Bakfiets`
- `Bakfiets plan en kijken hout`
- `Biekfiets`
- `Blacks`
- `Kletsen/eten en dit is startpunt bakfiets`

### bakfietsplan maken (102)
- `"13:10\tBakfiets plan en kijken hout",`
- `102 bakfietsplan maken`
- `Broodje maken filmend` *(zelfde lower-case zin ×2 in bron)*
- `Ontbijt maken liftmoment annelie` *(zelfde lower-case zin ×2 in bron)*

### balkon Makeover glow up moment (111)
- `111 balkon Makeover glow up moment`
- `BALKON make over met spiegel en gekookt`
- `Leren over short form content`

### Bami schijf (63)
- `63. Bami schijf`
- `Harde schijf zoeken en vinden`

### banaan chappen (229)
- `229 banaan chappen`
- `banaan` *(zelfde lower-case zin ×3 in bron)*
- `banaanmythelfenittdat`
- `Noodles chappen en filmen ervan`

### banaan pakken (216)
- `216 banaan pakken`
- `banaan` *(zelfde lower-case zin ×3 in bron)*
- `Pilbanaanwakker`

### banaanpil (35)
- `35 banaanpil`
- `banaan` *(zelfde lower-case zin ×3 in bron)*
- `banaanpil` *(zelfde lower-case zin ×5 in bron)*
- `Banaanpil plas` *(zelfde lower-case zin ×2 in bron)*
- `Banaanpil plassen kletsen annelie`
- `Bank afgehaald` *(zelfde lower-case zin ×2 in bron)*
- `pilbannaan`
- `Wakkeer banaanpil`
- `Wakker banaanpil`
- `wakkerbanaanpil`

### banden oppompen (167)
- `167 banden oppompen`
- `Omkleden en banden oppompen`

### bankbekleding terugdoen
- `2bananen en tomaat eetloopje`
- `bankbekleding terugdoen.mp4`
- `Nested Sequence 01`
- `Nested Sequence 06`
- `Nested Sequence 222`
- `Nested Sequence 228`
- `Nested Sequence 27`
- `Nested Sequence 271`
- `Nested Sequence 272`
- `Nested Sequence 277`
- `Nested Sequence 278`
- `Nested Sequence 28`
- `Nested Sequence 281`
- `Nested Sequence 282`
- `Nested Sequence 287`
- `Nested Sequence 41`
- `Nested Sequence 44`
- `Nested Sequence 441`
- `Nested Sequence 444`
- `Nested Sequence 445`
- `Nested Sequence 45`
- `Nested Sequence 48`
- `Nested Sequence 50`
- `Nested Sequence 51`
- `Nested Sequence 52`
- `Nested Sequence 56`
- `Nested Sequence 57`
- `Nested Sequence 60`
- `Nested Sequence 61`
- `Nested Sequence 62`
- `Nested Sequence 64`
- `Nested Sequence 65`
- `Nested Sequence 66`
- `Nested Sequence 67`
- `Nested Sequence 68`
- `Nested Sequence 71`
- `Nested Sequence 72`
- `Nested Sequence 77`
- `Nested Sequence 78`
- `Nested Sequence 80`
- `Nested Sequence 81`
- `Nested Sequence 82`
- `Nested Sequence 86`
- `Trui aan phön onder kleding en opruimen`

### bankdekenmodus
- `bankdekenmodus.mp4`
- `Blend Mode`
- `Embedded LUTs`
- `Ineens yt`

### batterijen meten en niks (104)
- `"17:29\tBatterijen gemeten en niks",`
- `104 batterijen meten en niks`
- `Batterijen gemeten` *(zelfde lower-case zin ×2 in bron)*
- `Batterijen gemeten en niks`
- `Batterijen meten` *(zelfde lower-case zin ×2 in bron)*
- `niks`

### Batterijendans (218)
- `218 Batterijendans`
- `Batterijendans` *(zelfde lower-case zin ×3 in bron)*
- `End` *(zelfde lower-case zin ×2 in bron)*

### bed opmaken (62)
- `62 bed opmaken`
- `Bed opgemaakt en genikst`
- `Bed opmaken netjes laatste plasje` *(zelfde lower-case zin ×2 in bron)*
- `Bed verschoont geplast tandenpoetst`
- `In bed. Dus naar bed gegaan`
- `Naar bed tanden gepoetst gekletst met mees en annelie`
- `Nested Sequence 262`
- `Nested Sequence 362`
- `Nested Sequence 62`

### bed routine (97)
- `97 bed routine`
- `Bed opgemaakt en genikst`
- `Bed routine`
- `Bed verschoont geplast tandenpoetst`
- `Fake morning routine video gemaakt`
- `In bed. Dus naar bed gegaan`
- `my mourning routine_1.mp4`
- `Naar bed tanden gepoetst gekletst met mees en annelie`
- `Nested Sequence 107`
- `Nested Sequence 109`
- `Nested Sequence 117`
- `Nested Sequence 119`
- `Nested Sequence 167`
- `Nested Sequence 169`
- `Nested Sequence 171`
- `Nested Sequence 173`
- `Nested Sequence 176`
- `Nested Sequence 177`
- `Nested Sequence 179`
- `Nested Sequence 196`
- `Nested Sequence 197`
- `Nested Sequence 207`
- `Nested Sequence 217`
- `Nested Sequence 229`
- `Nested Sequence 237`
- `Nested Sequence 249`
- `Nested Sequence 259`
- `Nested Sequence 267`
- `Nested Sequence 269`
- `Nested Sequence 27`
- `Nested Sequence 271`
- `Nested Sequence 272`
- `Nested Sequence 273`
- `Nested Sequence 274`
- `Nested Sequence 275`
- `Nested Sequence 276`
- `Nested Sequence 277`
- `Nested Sequence 278`
- `Nested Sequence 279`
- `Nested Sequence 287`
- `Nested Sequence 290`
- `Nested Sequence 291`
- `Nested Sequence 292`
- `Nested Sequence 293`
- `Nested Sequence 297`
- `Nested Sequence 298`
- `Nested Sequence 299`
- `Nested Sequence 317`
- `Nested Sequence 327`
- `Nested Sequence 337`
- `Nested Sequence 347`
- `Nested Sequence 357`
- `Nested Sequence 367`
- `Nested Sequence 37`
- `Nested Sequence 370`
- `Nested Sequence 371`
- `Nested Sequence 372`
- `Nested Sequence 373`
- `Nested Sequence 374`
- `Nested Sequence 375`
- `Nested Sequence 376`
- `Nested Sequence 377`
- `Nested Sequence 387`
- `Nested Sequence 397`
- `Nested Sequence 407`
- `Nested Sequence 409`
- `Nested Sequence 417`
- `Nested Sequence 419`
- `Nested Sequence 437`
- `Nested Sequence 49`
- `Nested Sequence 57`
- `Nested Sequence 59`
- `Nested Sequence 67`
- `Nested Sequence 69`
- `Nested Sequence 70`
- `Nested Sequence 71`
- `Nested Sequence 72`
- `Nested Sequence 77`
- `Nested Sequence 78`
- `Nested Sequence 79`
- `Nested Sequence 89`
- `Nested Sequence 90`
- `Nested Sequence 91`
- `Nested Sequence 93`
- `Nested Sequence 94`
- `Nested Sequence 96`
- `Nested Sequence 98`
- `Nested Sequence 99`

### bellen met annelie (28)
- `("10:15", "Met annelie mee half door snoozen en annelie zieli vinden tot annelie vetrok"),`
- `2 uur lang wekker negeren en doorsnoozen en annelie bellen`
- `28 bellen met annelie`
- `Aangekleed annelie` *(zelfde lower-case zin ×2 in bron)*
- `Aangekomen bij annelie`
- `Annelie` *(zelfde lower-case zin ×8 in bron)*
- `Annelie bellen28.mp4`
- `Blend With Original`
- `Broodje gemaakt en ontbeten met annelie`
- `Bus annelie` *(zelfde lower-case zin ×3 in bron)*
- `delen = regel.split(" ", 1)`
- `delen = regel.split("\t")`
- `Eten met annelie`
- `Filmpje kijken delerium dacht ik met annelie tot annelie het te eng vond` *(zelfde lower-case zin ×2 in bron)*
- `Gebeld over school en met annelie geknuffelt`
- `Gefietst en korte klets met Annelie`
- `Geschreven met annelie gebeld gepoept en tanden gepoetst`
- `Met annelie bellen verfilmen` *(zelfde lower-case zin ×2 in bron)*
- `Met annelie gebeld`
- `Met annelie liedjes gelusierd`
- `Met annelie mee half door snoozen en annelie zieli vinden tot annelie vetrok`
- `Naar bed tanden gepoetst gekletst met mees en annelie`
- `Naar huisgelopen en broodje gemaakt en annelie gebveld heel even met de vraag of broodje lekker was`
- `Ontbeten en aangekleed`
- `Ontbijt maken liftmoment annelie` *(zelfde lower-case zin ×2 in bron)*
- `Soep en bestanden`
- `Spullen gepakt liedjes geluisterd met annelie`
- `Tandengepoetst gepoept gekletst met annelie en mees.`
- `Tosti gegegeten nog geprobeerd te ontsnappen annelie opgehaald met yannick ontsnapt aan de deep state`

### bellen met ISA (163)
- `("21:58", "Gekletst met isa en mees"),`
- `163 bellen met ISA`
- `Bellen met isa`
- `Blend With Original`
- `delen = regel.split(" ", 1)`
- `isa` *(zelfde lower-case zin ×8 in bron)*
- `Met isa gekletst en gechiegelt`
- `Met isa gekletst over dag`
- `Met isa in park gechillt gerookt en naar huis gefietst boodschap`
- `Noodles gegeten en met isa gekletst`
- `Ontbijten en met isa en mees praten`
- `print("Tabel met tijdsblokken:")`
- `Vertrek met auto`
- `Vlooienmars onderzoekenen bespreken met isa` *(zelfde lower-case zin ×2 in bron)*

### Bellen rijinstructeur (234)
- `2 uur lang wekker negeren en doorsnoozen en annelie bellen`
- `234 Bellen rijinstructeur`
- `Annelie bellen28.mp4`
- `Bellen rijinstructeur` *(zelfde lower-case zin ×2 in bron)*

### bestandendans (105)
- `105 bestandendans`
- `bestanden` *(zelfde lower-case zin ×3 in bron)*
- `BESTANDMANAGEMENT`
- `End` *(zelfde lower-case zin ×2 in bron)*
- `Nested Sequence 06`
- `Nested Sequence 10`
- `Nested Sequence 101`
- `Nested Sequence 102`
- `Nested Sequence 103`
- `Nested Sequence 104`
- `Nested Sequence 105`
- `Nested Sequence 107`
- `Nested Sequence 108`
- `Nested Sequence 109`
- `Nested Sequence 110`
- `Nested Sequence 115`
- `Nested Sequence 120`
- `Nested Sequence 130`
- `Nested Sequence 135`
- `Nested Sequence 140`
- `Nested Sequence 145`
- `Nested Sequence 150`
- `Nested Sequence 151`
- `Nested Sequence 152`
- `Nested Sequence 153`
- `Nested Sequence 154`
- `Nested Sequence 155`
- `Nested Sequence 157`
- `Nested Sequence 165`
- `Nested Sequence 175`
- `Nested Sequence 190`
- `Nested Sequence 195`
- `Nested Sequence 205`
- `Nested Sequence 210`
- `Nested Sequence 215`
- `Nested Sequence 305`
- `Nested Sequence 310`
- `Nested Sequence 405`
- `Nested Sequence 410`
- `Nested Sequence 415`
- `Nested Sequence 50`
- `Nested Sequence 56`
- `Nested Sequence 57`
- `Nested Sequence 65`
- `Soep en bestanden`

### bijkabulboven
- `Bij kabul a gogo boven`
- `bijkabulboven.mp4`

### boekhouding (37)
- `37 boekhouding`
- `Bij met boekhouding`
- `Boekhouding` *(zelfde lower-case zin ×5 in bron)*
- `Boekhouding klaar van telefoondeel`
- `Boekhouding tijd`
- `Klaarzonwerksessie boekhouding`
- `Start boekhouding`
- `tijdboekhouding`

### boodschappen
- `boodschapapen`
- `Boodschappen` *(zelfde lower-case zin ×6 in bron)*
- `Boodschappen kletsen met isa` *(zelfde lower-case zin ×2 in bron)*
- `Boodschappen met annelie`
- `boodschappen.mp4`
- `boodschapppen` *(zelfde lower-case zin ×2 in bron)*
- `Boodshcappen en naar huis`
- `Gefiets en boodschappen gedaan`
- `Horizontal Scale`
- `Naar huis fiets en boodschappen`
- `Noodles chappen en filmen ervan`
- `Oranje boodschap met kapitien mees`
- `Pizza en boodschap plus`
- `Sharpen`

### Bouwmarkt (115)
- `115 Bouwmarkt`
- `Tripje bouwmarkt`

### brams enquête invullen (201)
- `201 brams enquête invullen`
- `Bram zijn enquête ingevuld`

### bril ophalen (93)
- `93 bril ophalen`
- `Bril opgehaald en naar huis gefietst`
- `Horizontal Scale`

### broodje chocopasta
- `"9:20\t2broodjechocoopastapil",`
- `2broodjechocoopastapil`
- `3 broodje gegeten en mees annelie gekletst`
- `98 broodjes Chocopasta Pil`
- `botoxhoofdconcept`
- `Broodje chocopasta` *(zelfde lower-case zin ×2 in bron)*
- `broodje chocopasta.mp4`
- `Broodje Gegeten in ieder geval spullen gepakt. En voor de rest ?`
- `Broodje gegeten melk gedronken`
- `Broodje gemaakt` *(zelfde lower-case zin ×3 in bron)*
- `Broodje gemaakt en ontbeten met annelie`
- `Broodje maken filmend` *(zelfde lower-case zin ×2 in bron)*
- `Broodje op` *(zelfde lower-case zin ×2 in bron)*
- `broodjechocopastapil`
- `chcocpastapilwakker`
- `Donky kong en 3 broodje chocopasta`
- `Gelunched met goed broodje`
- `Lekker broodje gemaakt`
- `Naar huisgelopen en broodje gemaakt en annelie gebveld heel even met de vraag of broodje lekker was`
- `Ontbitj met lekker broodje en fimpje`
- `Remove color`

### broodje gezond maken (47)
- `47 broodje gezond maken`
- `Broodje gegeten` *(zelfde lower-case zin ×3 in bron)*
- `Broodje gegeten melk gedronken`
- `Broodje gemaakt` *(zelfde lower-case zin ×3 in bron)*
- `Broodje gemaakt en ontbeten met annelie`
- `Broodje maken` *(zelfde lower-case zin ×3 in bron)*
- `Broodje maken filmend` *(zelfde lower-case zin ×2 in bron)*
- `broodje maken47.mp4`
- `Lekker 4 broodjes gezond gemaakt en gegeten`
- `Lekker broodje gemaakt`

### broodjes Chocopasta Pil (98)
- `"9:20\t2broodjechocoopastapil",`
- `2broodjechocoopastapil`
- `98 broodjes Chocopasta Pil`
- `broodjechocopastapil`
- `chcocpastapilwakker`

### burger bouwen en eten (34)
- `34 burger bouwen en eten`
- `Burger gebouwt en gegeten`
- `Weer ogen openen`

### Busrit (9)
- `9. Busrit`
- `Amsterdam zuid dus busrit`
- `bus`
- `busrit`
- `Lopen naar bus en busrit`
- `print(row)`

### caberet show
- `caberet show.mp4`
- `Naar dbs gefiets`
- `Parent Height`
- `Parent Width`
- `Scale Width`
- `Shadows`
- `Vertrek met auto`

### cadeau inpakken (252)
- `Nested Sequence 252`

### Chocola van mama ontvangst nemen (247)
- `247 Chocola  van mama ontvangst nemen`
- `Chocola  van mama ontvangst nemen` *(zelfde lower-case zin ×2 in bron)*

### clash royale.
- `"16:49\tYt reels en clash royale",`
- `Clash royale`
- `clash royale..mp4`
- `Overlays Enabled`

### cola drinken (244)
- `244 cola drinken`

### couscous eten (72)
- `72 couscous eten`
- `Couscous klaarmaken en eten`
- `Jammie couscous gegeten`

### croisant
- `Amount`
- `Anchor Point`
- `Contrast`
- `Controls`
- `Cr yt`
- `croiosant en koffie]`
- `croisant.mp4`
- `Croisants gemaakt en koffie gezet voor de mijzef en 5 andere`
- `Crop Bottom`
- `Crop Right`
- `Crop Top`
- `Curves`
- `Hack react`
- `Input`
- `isa` *(zelfde lower-case zin ×8 in bron)*
- `Midpoint`
- `Right`

### dag totaal Edit (132)
- `132 dag totaal Edit`
- `Dag  edit` *(zelfde lower-case zin ×2 in bron)*
- `Dag edit` *(zelfde lower-case zin ×12 in bron)*
- `Dag edit en rekenprobleem chstgpt` *(zelfde lower-case zin ×2 in bron)*
- `dagedit` *(zelfde lower-case zin ×3 in bron)*
- `Dagtotaal video edit`
- `Dier? edit tijd lijst ligt open dus ik denk dag edit` *(zelfde lower-case zin ×2 in bron)*
- `Edit`
- `Edit van de dag`
- `Klaar dag totaal edit` *(zelfde lower-case zin ×2 in bron)*
- `Totaal Duur (min)` *(zelfde lower-case zin ×9 in bron)*

### dansje
- `Balance`
- `Channel`
- `dagedit` *(zelfde lower-case zin ×3 in bron)*
- `dansje.mp4`
- `Denoise`
- `Ease Out`
- `HDR Range`
- `Vibrance`

### delerium kijken film (258)
- `258 delerium kijken film`
- `Film`
- `Film kijken avind getegetn en 4 min met anelie gebeld`
- `Filmpje kijken delerium dacht ik met annelie tot annelie het te eng vond` *(zelfde lower-case zin ×2 in bron)*

### djangoverjaardag
- `Bank afgehaald` *(zelfde lower-case zin ×2 in bron)*
- `djangoverjaardag.mp4`

### Doen alsof ik opruim om de pontificaal middel op de eettafel staande fles glijmijdel mijn kamer in te krijgen zonder er een statement van te maken voor (209)
- `209 Doen alsof ik opruim om de pontificaal middel op de eettafel staande fles glijmijdel mijn kamer in te krijgen zonder er een statement van te maken voor`
- `Doen alsof ik opruim om de pontificaal middel op de eettafel staande fles glijmijdel mijn kamer in te krijgen zonder er een statement van te maken voor de aanwezige huisgenoten` *(zelfde lower-case zin ×2 in bron)*
- `les` *(zelfde lower-case zin ×7 in bron)*

### Donky kong (112)
- `112 Donky kong`
- `Wii donkey kong`

### douche
- `Channel`
- `douche` *(zelfde lower-case zin ×3 in bron)*
- `Douche en tanden poetsen`
- `douche.mp4`
- `douchebeeld`
- `Douchen en chilen`
- `Douchen en tanden poetsen`
- `Douchen tanden poetsen`
- `Exposure`
- `Formule`
- `Gedouched en aangekleed`
- `Gedouched en afgedroogd tanden poetsen`
- `Gedouched en plaat schoongemaakt`
- `Gedouched gepoept 1 lens ingedaan en aangekleed`
- `Gedouched tanden gepoetst`
- `Gepoept gedouched en tanden gepoetst` *(zelfde lower-case zin ×2 in bron)*
- `Knufflen Seks douche broodje gemaakt`
- `Opgestaan en poepen douche met annrlir`
- `schets` *(zelfde lower-case zin ×2 in bron)*
- `Snel klaartmaken snelle pagga voor douche en snel snel aankelden`
- `Source Text`
- `Tandengepoetst en gedouched`
- `Volume`

### drinken (16)
- `16 drinken`
- `186 water drinken,`
- `244 cola drinken`
- `44 melk drinken`
- `Drinken onno papa mama` *(zelfde lower-case zin ×2 in bron)*
- `drinkenniverheid`
- `Duur in min`
- `Ineens yt`
- `Langs piemelmees poepen fietsen dansen drinken druppels kletsen yannick melle isa elena en meer mensen waarvan ik de naa niet meer weet`
- `Plassen water drinken`
- `print(row)`

### druiven eten dansend
- `Alles opgeruimt en weer aangekleed`
- `Dansend druiven eten filmend` *(zelfde lower-case zin ×2 in bron)*
- `Documenten der uitkering weer op orde`
- `druiven eten dansend.mp4`
- `dubbele_activiteiten_tabel.append({`
- `End` *(zelfde lower-case zin ×2 in bron)*
- `for row in resultaten_aangepast:`
- `Ontbeten en cr`
- `yannicksusen en ochtendseks`

### druppels (17)
- `17 druppels.`
- `Langs piemelmees poepen fietsen dansen drinken druppels kletsen yannick melle isa elena en meer mensen waarvan ik de naa niet meer weet`
- `regels = [`

### Edit sessie Setup (127)
- `127 Edit sessie Setup`
- `Edit`
- `Geinstaleerd voor de edit sessie`
- `Nested Sequence 127`
- `Nested Sequence 27`
- `Nested Sequence 271`
- `Nested Sequence 272`
- `Nested Sequence 277`
- `Nested Sequence 278`
- `Nested Sequence 287`

### eigen video’s terugkijken (212)
- `212 eigen video’s terugkijken`
- `Annelie Tanden gepoetst video teruggeken geheel` *(zelfde lower-case zin ×2 in bron)*
- `SHORT FORM LEREN video afkijken`
- `Video terugkijken` *(zelfde lower-case zin ×2 in bron)*

### essentials gepakt (221)
- `221  essentials gepakt`
- `Broodje Gegeten in ieder geval spullen gepakt. En voor de rest ?`
- `delen = regel.split(" ", 1)`
- `Geplast en chips gepakt`
- `Gepoept en tas ingepakt`
- `Gerookt gechillt pakketje aangenomen dingetje opgeschreven spulletjes gepakt`
- `Praat en ontbijtbeeld gemaakt`
- `Schoenen aan en essentials gepakt` *(zelfde lower-case zin ×2 in bron)*
- `Spullen gepakt liedjes geluisterd met annelie`

### eten (11)
- `("20:15", "Bij ouders eten en platen uitgesorteerd"),`
- `11eten`
- `178 Ijsje eten`
- `183 appel eten`
- `189 noodles eten`
- `34 burger bouwen en eten`
- `39 eten algemeen`
- `48 gezond broodje eten`
- `72 couscous eten`
- `73 eten opwarmen`
- `79. Eten opwarmen algemeen`
- `Bij ouders eten en platen uitgesorteerd`
- `Broodje eten` *(zelfde lower-case zin ×4 in bron)*
- `broodje gezond eten48.mp4`
- `Couscous klaarmaken en eten`
- `Dansend druiven eten filmend` *(zelfde lower-case zin ×2 in bron)*
- `editten` *(zelfde lower-case zin ×3 in bron)*
- `eten` *(zelfde lower-case zin ×13 in bron)*
- `Eten  New girl kijken` *(zelfde lower-case zin ×2 in bron)*
- `Eten algemeen verfilmd` *(zelfde lower-case zin ×2 in bron)*
- `eten algemeen39.mp4`
- `Eten en Informatieve video over filmmaken` *(zelfde lower-case zin ×2 in bron)*
- `Eten en lopen`
- `Eten gezond broodje`
- `Eten isa mees` *(zelfde lower-case zin ×2 in bron)*
- `Eten met annelie`
- `Eten op`
- `Eten opwarmen`
- `Gekletst en eten`
- `Gewiit en nu eten`
- `Heerlijk broodje maken en eten  en melk`
- `Ineens yt`
- `Klaar eten` *(zelfde lower-case zin ×2 in bron)*
- `Klaar met eten`
- `Klaar met eten en poepen`
- `Kletsen eline en eten` *(zelfde lower-case zin ×2 in bron)*
- `Kletsen/eten en dit is startpunt bakfiets`
- `mees expo lopen eten bestellen kletsen met isa en mees`
- `Narnia en noodles eten en maken` *(zelfde lower-case zin ×2 in bron)*
- `Nested Sequence 01`
- `Nested Sequence 101`
- `Nested Sequence 110`
- `Nested Sequence 111`
- `Nested Sequence 113`
- `Nested Sequence 114`
- `Nested Sequence 115`
- `Nested Sequence 117`
- `Nested Sequence 119`
- `Nested Sequence 121`
- `Nested Sequence 131`
- `Nested Sequence 141`
- `Nested Sequence 151`
- `Nested Sequence 161`
- `Nested Sequence 171`
- `Nested Sequence 211`
- `Nested Sequence 271`
- `Nested Sequence 281`
- `Nested Sequence 311`
- `Nested Sequence 41`
- `Nested Sequence 411`
- `Nested Sequence 441`
- `Nested Sequence 51`
- `Nested Sequence 61`
- `Nested Sequence 71`
- `Nested Sequence 81`
- `Om mij heen kijkend in het huis ijsje eten`
- `Pagga en ijsjes eten en dit filmen`
- `Plassen eten opwarmen` *(zelfde lower-case zin ×2 in bron)*
- `Rookworst gemaakt en dadels eten`
- `Soep  eten en balkon`
- `Uitkleden annelie eten opwarmen` *(zelfde lower-case zin ×2 in bron)*
- `Wachten op eten kletsen met isa`
- `Yogurt eten filmend`

### eten algemeen (39)
- `39 eten algemeen`
- `79. Eten opwarmen algemeen`
- `BESTANDMANAGEMENT`
- `eenwieler aanemen`
- `Eten algemeen verfilmd` *(zelfde lower-case zin ×2 in bron)*
- `eten algemeen39.mp4`
- `Gekookt en dat gefilmt`
- `Internet kopen algemeen` *(zelfde lower-case zin ×2 in bron)*
- `Nested Sequence 01`
- `Nested Sequence 06`
- `Nested Sequence 103`
- `Nested Sequence 109`
- `Nested Sequence 113`
- `Nested Sequence 119`
- `Nested Sequence 123`
- `Nested Sequence 129`
- `Nested Sequence 130`
- `Nested Sequence 131`
- `Nested Sequence 133`
- `Nested Sequence 134`
- `Nested Sequence 135`
- `Nested Sequence 138`
- `Nested Sequence 139`
- `Nested Sequence 149`
- `Nested Sequence 153`
- `Nested Sequence 163`
- `Nested Sequence 169`
- `Nested Sequence 173`
- `Nested Sequence 179`
- `Nested Sequence 183`
- `Nested Sequence 190`
- `Nested Sequence 193`
- `Nested Sequence 195`
- `Nested Sequence 196`
- `Nested Sequence 197`
- `Nested Sequence 203`
- `Nested Sequence 219`
- `Nested Sequence 222`
- `Nested Sequence 223`
- `Nested Sequence 228`
- `Nested Sequence 229`
- `Nested Sequence 23`
- `Nested Sequence 230`
- `Nested Sequence 232`
- `Nested Sequence 233`
- `Nested Sequence 234`
- `Nested Sequence 235`
- `Nested Sequence 236`
- `Nested Sequence 237`
- `Nested Sequence 238`
- `Nested Sequence 243`
- `Nested Sequence 249`
- `Nested Sequence 253`
- `Nested Sequence 259`
- `Nested Sequence 263`
- `Nested Sequence 269`
- `Nested Sequence 27`
- `Nested Sequence 271`
- `Nested Sequence 272`
- `Nested Sequence 273`
- `Nested Sequence 277`
- `Nested Sequence 278`
- `Nested Sequence 279`
- `Nested Sequence 28`
- `Nested Sequence 281`
- `Nested Sequence 282`
- `Nested Sequence 283`
- `Nested Sequence 287`
- `Nested Sequence 290`
- `Nested Sequence 291`
- `Nested Sequence 292`
- `Nested Sequence 293`
- `Nested Sequence 297`
- `Nested Sequence 298`
- `Nested Sequence 299`
- `Nested Sequence 30`
- `Nested Sequence 300`
- `Nested Sequence 301`
- `Nested Sequence 302`
- `Nested Sequence 304`
- `Nested Sequence 305`
- `Nested Sequence 306`
- `Nested Sequence 308`
- `Nested Sequence 309`
- `Nested Sequence 31`
- `Nested Sequence 310`
- `Nested Sequence 311`
- `Nested Sequence 312`
- `Nested Sequence 313`
- `Nested Sequence 316`
- `Nested Sequence 317`
- `Nested Sequence 318`
- `Nested Sequence 32`
- `Nested Sequence 320`
- `Nested Sequence 321`
- `Nested Sequence 322`
- `Nested Sequence 323`
- `Nested Sequence 324`
- `Nested Sequence 325`
- `Nested Sequence 326`
- `Nested Sequence 327`
- `Nested Sequence 328`
- `Nested Sequence 33`
- `Nested Sequence 330`
- `Nested Sequence 331`
- `Nested Sequence 332`
- `Nested Sequence 333`
- `Nested Sequence 334`
- `Nested Sequence 335`
- `Nested Sequence 336`
- `Nested Sequence 337`
- `Nested Sequence 338`
- `Nested Sequence 34`
- `Nested Sequence 340`
- `Nested Sequence 341`
- `Nested Sequence 342`
- `Nested Sequence 343`
- `Nested Sequence 344`
- `Nested Sequence 345`
- `Nested Sequence 346`
- `Nested Sequence 347`
- `Nested Sequence 349`
- `Nested Sequence 35`
- `Nested Sequence 350`
- `Nested Sequence 352`
- `Nested Sequence 353`
- `Nested Sequence 354`
- `Nested Sequence 355`
- `Nested Sequence 357`
- `Nested Sequence 358`
- `Nested Sequence 359`
- `Nested Sequence 36`
- `Nested Sequence 360`
- `Nested Sequence 361`
- `Nested Sequence 362`
- `Nested Sequence 363`
- `Nested Sequence 364`
- `Nested Sequence 365`
- `Nested Sequence 367`
- `Nested Sequence 368`
- `Nested Sequence 369`
- `Nested Sequence 37`
- `Nested Sequence 370`
- `Nested Sequence 371`
- `Nested Sequence 372`
- `Nested Sequence 373`
- `Nested Sequence 374`
- `Nested Sequence 375`
- `Nested Sequence 376`
- `Nested Sequence 377`
- `Nested Sequence 38`
- `Nested Sequence 380`
- `Nested Sequence 381`
- `Nested Sequence 382`
- `Nested Sequence 383`
- `Nested Sequence 384`
- `Nested Sequence 385`
- `Nested Sequence 386`
- `Nested Sequence 387`
- `Nested Sequence 388`
- `Nested Sequence 389`
- `Nested Sequence 39`
- `Nested Sequence 390`
- `Nested Sequence 392`
- `Nested Sequence 393`
- `Nested Sequence 394`
- `Nested Sequence 395`
- `Nested Sequence 396`
- `Nested Sequence 397`
- `Nested Sequence 398`
- `Nested Sequence 399`
- `Nested Sequence 403`
- `Nested Sequence 409`
- `Nested Sequence 41`
- `Nested Sequence 413`
- `Nested Sequence 419`
- `Nested Sequence 423`
- `Nested Sequence 429`
- `Nested Sequence 43`
- `Nested Sequence 430`
- `Nested Sequence 431`
- `Nested Sequence 432`
- `Nested Sequence 433`
- `Nested Sequence 434`
- `Nested Sequence 435`
- `Nested Sequence 436`
- `Nested Sequence 437`
- `Nested Sequence 438`
- `Nested Sequence 439`
- `Nested Sequence 44`
- `Nested Sequence 441`
- `Nested Sequence 443`
- `Nested Sequence 444`
- `Nested Sequence 445`
- `Nested Sequence 45`
- `Nested Sequence 48`
- `Nested Sequence 49`
- `Nested Sequence 50`
- `Nested Sequence 51`
- `Nested Sequence 52`
- `Nested Sequence 53`
- `Nested Sequence 56`
- `Nested Sequence 57`
- `Nested Sequence 59`
- `Nested Sequence 60`
- `Nested Sequence 61`
- `Nested Sequence 62`
- `Nested Sequence 63`
- `Nested Sequence 64`
- `Nested Sequence 65`
- `Nested Sequence 66`
- `Nested Sequence 67`
- `Nested Sequence 68`
- `Nested Sequence 69`
- `Nested Sequence 71`
- `Nested Sequence 72`
- `Nested Sequence 77`
- `Nested Sequence 78`
- `Nested Sequence 79`
- `Nested Sequence 80`
- `Nested Sequence 81`
- `Nested Sequence 82`
- `Nested Sequence 83`
- `Nested Sequence 86`
- `Nested Sequence 89`
- `Nested Sequence 90`
- `Nested Sequence 91`
- `Nested Sequence 93`
- `Nested Sequence 94`
- `Nested Sequence 96`
- `Nested Sequence 98`
- `Nested Sequence 99`
- `Ontbeten en cr`

### eten opwarmen (73)
- `# Premier waarde (1 decimaal)`
- `73 eten opwarmen`
- `79. Eten opwarmen algemeen`
- `Eten opwarmen`
- `Nested Sequence 173`
- `Nested Sequence 27`
- `Nested Sequence 271`
- `Nested Sequence 272`
- `Nested Sequence 273`
- `Nested Sequence 277`
- `Nested Sequence 278`
- `Nested Sequence 287`
- `Nested Sequence 373`
- `Nested Sequence 57`
- `Nested Sequence 67`
- `Nested Sequence 71`
- `Nested Sequence 72`
- `Nested Sequence 77`
- `Nested Sequence 78`
- `Ontbeten en cr`
- `Plassen eten opwarmen` *(zelfde lower-case zin ×2 in bron)*
- `Soep opgewarmt`
- `Uitkleden annelie eten opwarmen` *(zelfde lower-case zin ×2 in bron)*

### Eten opwarmen algemeen (79)
- `79. Eten opwarmen algemeen`
- `BESTANDMANAGEMENT`
- `En wat je in Premiere Pro invult is:`
- `Internet kopen algemeen` *(zelfde lower-case zin ×2 in bron)*
- `Ontbeten en aangekleed`
- `Procent voor in premiere`

### feedback verwerken
- `21 feb vr`
- `Feedback verwerken filmend` *(zelfde lower-case zin ×2 in bron)*
- `feedback verwerken.mp4`
- `Geen verdere input`
- `Half wakker worden`
- `Net vertrokken`
- `Net wakker door wekker`

### feestje mama
- `Eerste wakker`
- `Feest django`
- `Feest mama 30 seconden gefilmd dus kweeni over filmend` *(zelfde lower-case zin ×2 in bron)*
- `feestje mama.mp4`
- `Gefietst naar lidl`

### feestje onno hawah
- `Eerste wakker`

### fietsen4
- `("12:25", "Naar ouders fietsen"),`
- `Biekfiets`
- `Bij ouders thuis aangekomen fietsen`
- `Dus fietsen en even in aterlier zijn Start les`
- `editten` *(zelfde lower-case zin ×3 in bron)*
- `Eline dr spulle gepakt en stukje fietsen kletsen elien`
- `else:`
- `Feather`
- `Fiets naar park`
- `Fiets terug`
- `fietsen` *(zelfde lower-case zin ×11 in bron)*
- `Fietsen met annelie`
- `Fietsen naar park`
- `fietsen4.mp4`
- `Film gekenen`
- `gefietst`
- `Gefietst naar lidl`
- `Ineens yt`
- `Intensity`
- `kletsen` *(zelfde lower-case zin ×2 in bron)*
- `Langs piemelmees poepen fietsen dansen drinken druppels kletsen yannick melle isa elena en meer mensen waarvan ik de naa niet meer weet`
- `Naar huis fietssen`
- `Naar ouders fietsen`
- `Nested Sequence 204`
- `Nested Sequence 224`
- `Nested Sequence 234`
- `Nested Sequence 241`
- `Nested Sequence 248`
- `Nested Sequence 249`
- `Nested Sequence 274`
- `Nested Sequence 284`
- `Nested Sequence 304`
- `Nested Sequence 324`
- `Nested Sequence 334`
- `Nested Sequence 34`
- `Nested Sequence 340`
- `Nested Sequence 341`
- `Nested Sequence 344`
- `Nested Sequence 345`
- `Nested Sequence 346`
- `Nested Sequence 347`
- `Nested Sequence 354`
- `Nested Sequence 364`
- `Nested Sequence 374`
- `Nested Sequence 384`
- `Nested Sequence 40`
- `Nested Sequence 400`
- `Nested Sequence 401`
- `Nested Sequence 404`
- `Nested Sequence 405`
- `Nested Sequence 406`
- `Nested Sequence 407`
- `Nested Sequence 408`
- `Nested Sequence 409`
- `Nested Sequence 41`
- `Nested Sequence 410`
- `Nested Sequence 417`
- `Nested Sequence 43`
- `Nested Sequence 44`
- `Nested Sequence 440`
- `Nested Sequence 441`
- `Nested Sequence 444`
- `Nested Sequence 445`
- `Nested Sequence 45`
- `Nested Sequence 48`
- `Nested Sequence 49`
- `Nested Sequence 64`
- `Nested Sequence 94`
- `Park en fietsen naar bieb`
- `Pilletje?`
- `Thuis gekomen dus fietsen naar huis`
- `Vignette`
- `We fietsen weg bij mees`

### film setup (220)
- `144 Poep film Setup`
- `220 film setup`
- `7 minuten film en de rest cr`
- `Faded Film`
- `Film`
- `Film 2 verder gekeken astroid city`
- `Film gegekjen`
- `Film gekenen`
- `Film kijken avind getegetn en 4 min met anelie gebeld`
- `Jointje gemaakt tijdens film koakatski`
- `Kaart film setup bouwen`
- `Nested Sequence 220`
- `Poep setup bouwen`
- `Spiegels in de schelp terwijl ik dat film`
- `Typ setup` *(zelfde lower-case zin ×2 in bron)*
- `Werk plek setup`

### film uitkiezen (27)
- `27 film uitkiezen`
- `7 minuten film en de rest cr`
- `Faded Film`
- `Film`
- `Film 2 verder gekeken astroid city`
- `Film gegekjen`
- `Film gekenen`
- `Film kijken avind getegetn en 4 min met anelie gebeld`
- `Film uitgekozen`
- `Jointje gemaakt tijdens film koakatski`
- `Spiegels in de schelp terwijl ik dat film`

### film: 24 days later (225)
- `225 film: 24 days later`
- `Film`
- `Film gekeken 24 days later` *(zelfde lower-case zin ×2 in bron)*

### filmstatief setupppen
- `Film`
- `filmsetuppen` *(zelfde lower-case zin ×2 in bron)*
- `filmstatief setupppen.mp4`
- `Nested Sequence 01`
- `Nested Sequence 06`
- `Nested Sequence 10`
- `Nested Sequence 101`
- `Nested Sequence 103`
- `Nested Sequence 107`
- `Nested Sequence 109`
- `Nested Sequence 110`
- `Nested Sequence 111`
- `Nested Sequence 113`
- `Nested Sequence 117`
- `Nested Sequence 119`
- `Nested Sequence 130`
- `Nested Sequence 131`
- `Nested Sequence 133`
- `Nested Sequence 161`
- `Nested Sequence 163`
- `Nested Sequence 166`
- `Nested Sequence 167`
- `Nested Sequence 169`
- `Nested Sequence 171`
- `Nested Sequence 173`
- `Nested Sequence 176`
- `Nested Sequence 177`
- `Nested Sequence 179`
- `Nested Sequence 196`
- `Nested Sequence 200`
- `Nested Sequence 201`
- `Nested Sequence 202`
- `Nested Sequence 203`
- `Nested Sequence 204`
- `Nested Sequence 205`
- `Nested Sequence 206`
- `Nested Sequence 207`
- `Nested Sequence 208`
- `Nested Sequence 210`
- `Nested Sequence 211`
- `Nested Sequence 216`
- `Nested Sequence 217`
- `Nested Sequence 220`
- `Nested Sequence 222`
- `Nested Sequence 223`
- `Nested Sequence 224`
- `Nested Sequence 225`
- `Nested Sequence 226`
- `Nested Sequence 228`
- `Nested Sequence 229`
- `Nested Sequence 23`
- `Nested Sequence 230`
- `Nested Sequence 232`
- `Nested Sequence 233`
- `Nested Sequence 234`
- `Nested Sequence 235`
- `Nested Sequence 236`
- `Nested Sequence 237`
- `Nested Sequence 238`
- `Nested Sequence 241`
- `Nested Sequence 243`
- `Nested Sequence 246`
- `Nested Sequence 248`
- `Nested Sequence 249`
- `Nested Sequence 250`
- `Nested Sequence 252`
- `Nested Sequence 253`
- `Nested Sequence 254`
- `Nested Sequence 258`
- `Nested Sequence 259`
- `Nested Sequence 260`
- `Nested Sequence 262`
- `Nested Sequence 263`
- `Nested Sequence 264`
- `Nested Sequence 265`
- `Nested Sequence 266`
- `Nested Sequence 267`
- `Nested Sequence 268`
- `Nested Sequence 269`
- `Nested Sequence 27`
- `Nested Sequence 271`
- `Nested Sequence 272`
- `Nested Sequence 273`
- `Nested Sequence 274`
- `Nested Sequence 275`
- `Nested Sequence 276`
- `Nested Sequence 277`
- `Nested Sequence 278`
- `Nested Sequence 279`
- `Nested Sequence 28`
- `Nested Sequence 280`
- `Nested Sequence 281`
- `Nested Sequence 282`
- `Nested Sequence 283`
- `Nested Sequence 284`
- `Nested Sequence 286`
- `Nested Sequence 287`
- `Nested Sequence 290`
- `Nested Sequence 291`
- `Nested Sequence 292`
- `Nested Sequence 293`
- `Nested Sequence 298`
- `Nested Sequence 299`
- `Nested Sequence 30`
- `Nested Sequence 300`
- `Nested Sequence 301`
- `Nested Sequence 302`
- `Nested Sequence 304`
- `Nested Sequence 305`
- `Nested Sequence 306`
- `Nested Sequence 308`
- `Nested Sequence 31`
- `Nested Sequence 310`
- `Nested Sequence 311`
- `Nested Sequence 313`
- `Nested Sequence 316`
- `Nested Sequence 317`
- `Nested Sequence 32`
- `Nested Sequence 320`
- `Nested Sequence 321`
- `Nested Sequence 322`
- `Nested Sequence 323`
- `Nested Sequence 324`
- `Nested Sequence 325`
- `Nested Sequence 326`
- `Nested Sequence 327`
- `Nested Sequence 328`
- `Nested Sequence 33`
- `Nested Sequence 330`
- `Nested Sequence 331`
- `Nested Sequence 332`
- `Nested Sequence 333`
- `Nested Sequence 334`
- `Nested Sequence 335`
- `Nested Sequence 336`
- `Nested Sequence 337`
- `Nested Sequence 338`
- `Nested Sequence 34`
- `Nested Sequence 340`
- `Nested Sequence 341`
- `Nested Sequence 343`
- `Nested Sequence 344`
- `Nested Sequence 345`
- `Nested Sequence 346`
- `Nested Sequence 347`
- `Nested Sequence 35`
- `Nested Sequence 350`
- `Nested Sequence 352`
- `Nested Sequence 353`
- `Nested Sequence 354`
- `Nested Sequence 355`
- `Nested Sequence 357`
- `Nested Sequence 358`
- `Nested Sequence 36`
- `Nested Sequence 360`
- `Nested Sequence 361`
- `Nested Sequence 362`
- `Nested Sequence 363`
- `Nested Sequence 364`
- `Nested Sequence 365`
- `Nested Sequence 367`
- `Nested Sequence 368`
- `Nested Sequence 37`
- `Nested Sequence 370`
- `Nested Sequence 371`
- `Nested Sequence 372`
- `Nested Sequence 373`
- `Nested Sequence 374`
- `Nested Sequence 375`
- `Nested Sequence 376`
- `Nested Sequence 377`
- `Nested Sequence 38`
- `Nested Sequence 380`
- `Nested Sequence 381`
- `Nested Sequence 382`
- `Nested Sequence 383`
- `Nested Sequence 384`
- `Nested Sequence 386`
- `Nested Sequence 387`
- `Nested Sequence 40`
- `Nested Sequence 400`
- `Nested Sequence 401`
- `Nested Sequence 403`
- `Nested Sequence 404`
- `Nested Sequence 405`
- `Nested Sequence 406`
- `Nested Sequence 407`
- `Nested Sequence 408`
- `Nested Sequence 409`
- `Nested Sequence 41`
- `Nested Sequence 410`
- `Nested Sequence 411`
- `Nested Sequence 413`
- `Nested Sequence 416`
- `Nested Sequence 417`
- `Nested Sequence 419`
- `Nested Sequence 43`
- `Nested Sequence 430`
- `Nested Sequence 431`
- `Nested Sequence 433`
- `Nested Sequence 434`
- `Nested Sequence 435`
- `Nested Sequence 436`
- `Nested Sequence 437`
- `Nested Sequence 438`
- `Nested Sequence 44`
- `Nested Sequence 440`
- `Nested Sequence 441`
- `Nested Sequence 443`
- `Nested Sequence 444`
- `Nested Sequence 445`
- `Nested Sequence 45`
- `Nested Sequence 48`
- `Nested Sequence 49`
- `Nested Sequence 50`
- `Nested Sequence 51`
- `Nested Sequence 52`
- `Nested Sequence 53`
- `Nested Sequence 56`
- `Nested Sequence 57`
- `Nested Sequence 59`
- `Nested Sequence 60`
- `Nested Sequence 61`
- `Nested Sequence 62`
- `Nested Sequence 63`
- `Nested Sequence 64`
- `Nested Sequence 65`
- `Nested Sequence 66`
- `Nested Sequence 67`
- `Nested Sequence 68`
- `Nested Sequence 69`
- `Nested Sequence 70`
- `Nested Sequence 71`
- `Nested Sequence 72`
- `Nested Sequence 77`
- `Nested Sequence 78`
- `Nested Sequence 79`
- `Nested Sequence 80`
- `Nested Sequence 81`
- `Nested Sequence 82`
- `Nested Sequence 83`
- `Nested Sequence 86`
- `Nested Sequence 89`
- `Nested Sequence 90`
- `Nested Sequence 91`
- `Nested Sequence 93`
- `Nested Sequence 94`
- `Nested Sequence 96`
- `Nested Sequence 98`
- `Nested Sequence 99`

### flesjes vullen (185)
- `185 flesjes vullen`
- `les` *(zelfde lower-case zin ×7 in bron)*
- `Nested Sequence 01`
- `Nested Sequence 06`
- `Nested Sequence 10`
- `Nested Sequence 101`
- `Nested Sequence 103`
- `Nested Sequence 105`
- `Nested Sequence 107`
- `Nested Sequence 108`
- `Nested Sequence 109`
- `Nested Sequence 110`
- `Nested Sequence 111`
- `Nested Sequence 113`
- `Nested Sequence 115`
- `Nested Sequence 117`
- `Nested Sequence 119`
- `Nested Sequence 128`
- `Nested Sequence 130`
- `Nested Sequence 131`
- `Nested Sequence 133`
- `Nested Sequence 135`
- `Nested Sequence 138`
- `Nested Sequence 145`
- `Nested Sequence 148`
- `Nested Sequence 150`
- `Nested Sequence 151`
- `Nested Sequence 152`
- `Nested Sequence 153`
- `Nested Sequence 154`
- `Nested Sequence 155`
- `Nested Sequence 157`
- `Nested Sequence 158`
- `Nested Sequence 161`
- `Nested Sequence 163`
- `Nested Sequence 165`
- `Nested Sequence 166`
- `Nested Sequence 167`
- `Nested Sequence 169`
- `Nested Sequence 171`
- `Nested Sequence 173`
- `Nested Sequence 175`
- `Nested Sequence 176`
- `Nested Sequence 177`
- `Nested Sequence 178`
- `Nested Sequence 179`
- `Nested Sequence 182`
- `Nested Sequence 183`
- `Nested Sequence 184`
- `Nested Sequence 185`
- `Nested Sequence 186`
- `Nested Sequence 187`
- `Nested Sequence 190`
- `Nested Sequence 195`
- `Nested Sequence 196`
- `Nested Sequence 201`
- `Nested Sequence 205`
- `Nested Sequence 208`
- `Nested Sequence 210`
- `Nested Sequence 211`
- `Nested Sequence 215`
- `Nested Sequence 216`
- `Nested Sequence 217`
- `Nested Sequence 219`
- `Nested Sequence 225`
- `Nested Sequence 228`
- `Nested Sequence 235`
- `Nested Sequence 238`
- `Nested Sequence 241`
- `Nested Sequence 248`
- `Nested Sequence 250`
- `Nested Sequence 251`
- `Nested Sequence 252`
- `Nested Sequence 253`
- `Nested Sequence 254`
- `Nested Sequence 258`
- `Nested Sequence 259`
- `Nested Sequence 265`
- `Nested Sequence 268`
- `Nested Sequence 271`
- `Nested Sequence 275`
- `Nested Sequence 278`
- `Nested Sequence 28`
- `Nested Sequence 280`
- `Nested Sequence 281`
- `Nested Sequence 282`
- `Nested Sequence 283`
- `Nested Sequence 284`
- `Nested Sequence 285`
- `Nested Sequence 286`
- `Nested Sequence 287`
- `Nested Sequence 291`
- `Nested Sequence 298`
- `Nested Sequence 301`
- `Nested Sequence 305`
- `Nested Sequence 308`
- `Nested Sequence 31`
- `Nested Sequence 310`
- `Nested Sequence 311`
- `Nested Sequence 313`
- `Nested Sequence 316`
- `Nested Sequence 317`
- `Nested Sequence 318`
- `Nested Sequence 321`
- `Nested Sequence 325`
- `Nested Sequence 328`
- `Nested Sequence 331`
- `Nested Sequence 335`
- `Nested Sequence 338`
- `Nested Sequence 341`
- `Nested Sequence 345`
- `Nested Sequence 35`
- `Nested Sequence 350`
- `Nested Sequence 352`
- `Nested Sequence 353`
- `Nested Sequence 354`
- `Nested Sequence 355`
- `Nested Sequence 357`
- `Nested Sequence 358`
- `Nested Sequence 361`
- `Nested Sequence 365`
- `Nested Sequence 368`
- `Nested Sequence 371`
- `Nested Sequence 375`
- `Nested Sequence 38`
- `Nested Sequence 380`
- `Nested Sequence 381`
- `Nested Sequence 382`
- `Nested Sequence 383`
- `Nested Sequence 384`
- `Nested Sequence 385`
- `Nested Sequence 386`
- `Nested Sequence 387`
- `Nested Sequence 401`
- `Nested Sequence 405`
- `Nested Sequence 408`
- `Nested Sequence 41`
- `Nested Sequence 410`
- `Nested Sequence 411`
- `Nested Sequence 413`
- `Nested Sequence 415`
- `Nested Sequence 416`
- `Nested Sequence 417`
- `Nested Sequence 418`
- `Nested Sequence 419`
- `Nested Sequence 431`
- `Nested Sequence 435`
- `Nested Sequence 438`
- `Nested Sequence 441`
- `Nested Sequence 445`
- `Nested Sequence 45`
- `Nested Sequence 48`
- `Nested Sequence 50`
- `Nested Sequence 51`
- `Nested Sequence 52`
- `Nested Sequence 53`
- `Nested Sequence 56`
- `Nested Sequence 57`
- `Nested Sequence 58`
- `Nested Sequence 59`
- `Nested Sequence 61`
- `Nested Sequence 65`
- `Nested Sequence 66`
- `Nested Sequence 68`
- `Nested Sequence 71`
- `Nested Sequence 78`
- `Nested Sequence 80`
- `Nested Sequence 81`
- `Nested Sequence 82`
- `Nested Sequence 83`
- `Nested Sequence 85`
- `Nested Sequence 86`
- `Nested Sequence 89`
- `Nested Sequence 91`
- `Nested Sequence 98`

### fotograferen maken (211)
- `211 fotograferen maken`
- `Broodje maken filmend` *(zelfde lower-case zin ×2 in bron)*
- `Ontbeten en cr`
- `Ontbijt maken liftmoment annelie` *(zelfde lower-case zin ×2 in bron)*

### Föhn onder kleding (157)
- `157 Föhn onder kleding,`
- `Trui aan phön onder kleding en opruimen`

### gekletst met Anne en Jasmijn (152)
- `("21:58", "Gekletst met isa en mees"),`
- `152 gekletst met Anne en Jasmijn`
- `Beetje gekletst isa en annelei`
- `Geklets met mees en spullen ingepakt`
- `gekletst`
- `Gekletst met anne en jasmijn`
- `Gekletst met annelie en mees`
- `Gekletst met mees over hoe berlijn was`
- `Met isa gekletst en gechiegelt`
- `Met isa gekletst over dag`
- `Met yannick in park gekletst`
- `Naar bed tanden gepoetst gekletst met mees en annelie`
- `Noodles gegeten en met isa gekletst`
- `Tandengepoetst gepoept gekletst met annelie en mees.`

### geldzaken (68)
- `68 geldzaken`
- `Gegeten en geldzaken gedaan`
- `geldzaken` *(zelfde lower-case zin ×2 in bron)*

### gesnoozed (29)
- `29 gesnoozed`
- `gesnoozed`

### gesprek manne (193)
- `193 gesprek manne`
- `Gesprek manne` *(zelfde lower-case zin ×2 in bron)*
- `Les manne klaar`
- `Nested Sequence 103`
- `Nested Sequence 109`
- `Nested Sequence 113`
- `Nested Sequence 119`
- `Nested Sequence 123`
- `Nested Sequence 129`
- `Nested Sequence 130`
- `Nested Sequence 131`
- `Nested Sequence 133`
- `Nested Sequence 134`
- `Nested Sequence 135`
- `Nested Sequence 138`
- `Nested Sequence 149`
- `Nested Sequence 153`
- `Nested Sequence 163`
- `Nested Sequence 169`
- `Nested Sequence 173`
- `Nested Sequence 179`
- `Nested Sequence 183`
- `Nested Sequence 190`
- `Nested Sequence 193`
- `Nested Sequence 195`
- `Nested Sequence 196`
- `Nested Sequence 197`
- `Nested Sequence 219`
- `Nested Sequence 293`
- `Nested Sequence 313`
- `Nested Sequence 413`
- `Nested Sequence 419`
- `Nested Sequence 93`

### Gesprek tamar (235)
- `235 Gesprek tamar`
- `Gesprek tamar` *(zelfde lower-case zin ×2 in bron)*

### gesprek, milo (187)
- `187 gesprek, milo`
- `Gesprek milo`
- `Milo praatje lesopstart`

### Gezin kletsen (14)
- `14 Gezin kletsen`
- `Eind les 1`
- `Eind les 2`
- `Gefietst naar lidl`
- `Ineens yt`
- `kletsen` *(zelfde lower-case zin ×2 in bron)*

### gezond broodje eten (48)
- `48 gezond broodje eten`
- `Broodje gegeten` *(zelfde lower-case zin ×3 in bron)*
- `broodje gezond eten48.mp4`
- `Eten gezond broodje`
- `Gezond Broodje gebouwt`
- `Lekker broodje gemaakt`

### glas opruimen (242)
- `242 glas opruimen`
- `Alles opgeruimt en weer aangekleed`
- `Nested Sequence 242`
- `opgeruimd` *(zelfde lower-case zin ×2 in bron)*
- `opruimen` *(zelfde lower-case zin ×7 in bron)*
- `Scherven opruimen en net thuis van meer spiegels halen`
- `Trui aan phön onder kleding en opruimen`

### glijmiddel bijvullen (91)
- `91 glijmiddel bijvullen`

### green mile
- `Blend Mode`
- `Dbs optreden melle`
- `Duur in min`
- `Film klaar green mile`
- `Formule`
- `Gechillt`
- `Gekookt en dat gefilmt`
- `Gelegen en muziek`
- `green mile.mp4`
- `Pagga en filmen`
- `Parent Width`
- `premier = "-"`
- `Remove color`

### haar knippen (249)
- `249 haar knippen`
- `Annelie zalf haar knippen` *(zelfde lower-case zin ×2 in bron)*

### haar verven
- `aanrechtstraktrel` *(zelfde lower-case zin ×2 in bron)*
- `Half wakker worden`
- `Hue Saturation Curves`
- `Naar dbs gefiets`
- `RGB Curves`
- `Short story geschreven`

### haar verven
- `aanrechtstraktrel` *(zelfde lower-case zin ×2 in bron)*
- `Half wakker worden`
- `Hue Saturation Curves`
- `Naar dbs gefiets`
- `RGB Curves`
- `Short story geschreven`

### haarclipjes kopen (110)
- `110 haarclipjes kopen`

### half slaap (99)
- `"9:41\thalfslaap",`
- `("10:15", "Met annelie mee half door snoozen en annelie zieli vinden tot annelie vetrok"),`
- `99 half slaap`
- `Half wakker worden`
- `halfslaap`
- `Met annelie mee half door snoozen en annelie zieli vinden tot annelie vetrok`
- `Pauze half net niks`
- `slaap` *(zelfde lower-case zin ×2 in bron)*

### hout verzamelen (101)
- `"13:10\tBakfiets plan en kijken hout",`
- `101 hout verzamelen`
- `Naar buiten gaande spullen verzamelen`

### huilen
- `Formule`
- `Gechillt`
- `HSL Secondary`
- `Thuis komen` *(zelfde lower-case zin ×2 in bron)*
- `Whites`

### huisarts bellen (140)
- `140 huisarts bellen`
- `2 uur lang wekker negeren en doorsnoozen en annelie bellen`
- `Annelie bellen28.mp4`
- `Hue (vs Sat) Selector`
- `isa` *(zelfde lower-case zin ×8 in bron)*

### hut bouwen (50)
- `50 hut bouwen`
- `Poep setup bouwen`

### iets half meekijken 3
- `"13:10\tBakfiets plan en kijken hout",`
- `iets half meekijken 3.mp4`
- `Isa annelie half iets meekijken` *(zelfde lower-case zin ×2 in bron)*
- `Kletsen isa half iets meekijken`
- `poepen en iets half meekijken`

### iets zoeken (126)
- `126 iets zoeken`
- `Harde schijf zoeken en vinden`
- `Lader zoeken`
- `Nested Sequence 01`
- `Nested Sequence 06`
- `Nested Sequence 10`
- `Nested Sequence 102`
- `Nested Sequence 107`
- `Nested Sequence 120`
- `Nested Sequence 121`
- `Nested Sequence 122`
- `Nested Sequence 123`
- `Nested Sequence 124`
- `Nested Sequence 126`
- `Nested Sequence 127`
- `Nested Sequence 128`
- `Nested Sequence 129`
- `Nested Sequence 136`
- `Nested Sequence 152`
- `Nested Sequence 161`
- `Nested Sequence 162`
- `Nested Sequence 163`
- `Nested Sequence 164`
- `Nested Sequence 165`
- `Nested Sequence 166`
- `Nested Sequence 167`
- `Nested Sequence 169`
- `Nested Sequence 176`
- `Nested Sequence 177`
- `Nested Sequence 182`
- `Nested Sequence 186`
- `Nested Sequence 196`
- `Nested Sequence 200`
- `Nested Sequence 201`
- `Nested Sequence 202`
- `Nested Sequence 203`
- `Nested Sequence 204`
- `Nested Sequence 206`
- `Nested Sequence 207`
- `Nested Sequence 208`
- `Nested Sequence 210`
- `Nested Sequence 212`
- `Nested Sequence 216`
- `Nested Sequence 217`
- `Nested Sequence 220`
- `Nested Sequence 222`
- `Nested Sequence 224`
- `Nested Sequence 226`
- `Nested Sequence 228`
- `Nested Sequence 229`
- `Nested Sequence 23`
- `Nested Sequence 230`
- `Nested Sequence 232`
- `Nested Sequence 233`
- `Nested Sequence 234`
- `Nested Sequence 236`
- `Nested Sequence 237`
- `Nested Sequence 238`
- `Nested Sequence 241`
- `Nested Sequence 246`
- `Nested Sequence 248`
- `Nested Sequence 249`
- `Nested Sequence 26`
- `Nested Sequence 260`
- `Nested Sequence 262`
- `Nested Sequence 263`
- `Nested Sequence 264`
- `Nested Sequence 265`
- `Nested Sequence 266`
- `Nested Sequence 267`
- `Nested Sequence 268`
- `Nested Sequence 269`
- `Nested Sequence 27`
- `Nested Sequence 271`
- `Nested Sequence 272`
- `Nested Sequence 273`
- `Nested Sequence 274`
- `Nested Sequence 276`
- `Nested Sequence 277`
- `Nested Sequence 278`
- `Nested Sequence 279`
- `Nested Sequence 28`
- `Nested Sequence 280`
- `Nested Sequence 281`
- `Nested Sequence 282`
- `Nested Sequence 283`
- `Nested Sequence 284`
- `Nested Sequence 286`
- `Nested Sequence 287`
- `Nested Sequence 290`
- `Nested Sequence 291`
- `Nested Sequence 292`
- `Nested Sequence 293`
- `Nested Sequence 298`
- `Nested Sequence 299`
- `Nested Sequence 301`
- `Nested Sequence 302`
- `Nested Sequence 306`
- `Nested Sequence 31`
- `Nested Sequence 310`
- `Nested Sequence 312`
- `Nested Sequence 316`
- `Nested Sequence 317`
- `Nested Sequence 32`
- `Nested Sequence 320`
- `Nested Sequence 321`
- `Nested Sequence 322`
- `Nested Sequence 323`
- `Nested Sequence 324`
- `Nested Sequence 326`
- `Nested Sequence 327`
- `Nested Sequence 328`
- `Nested Sequence 331`
- `Nested Sequence 332`
- `Nested Sequence 336`
- `Nested Sequence 341`
- `Nested Sequence 346`
- `Nested Sequence 352`
- `Nested Sequence 36`
- `Nested Sequence 360`
- `Nested Sequence 361`
- `Nested Sequence 362`
- `Nested Sequence 363`
- `Nested Sequence 364`
- `Nested Sequence 365`
- `Nested Sequence 367`
- `Nested Sequence 368`
- `Nested Sequence 371`
- `Nested Sequence 372`
- `Nested Sequence 376`
- `Nested Sequence 381`
- `Nested Sequence 382`
- `Nested Sequence 386`
- `Nested Sequence 401`
- `Nested Sequence 406`
- `Nested Sequence 41`
- `Nested Sequence 410`
- `Nested Sequence 412`
- `Nested Sequence 416`
- `Nested Sequence 417`
- `Nested Sequence 426`
- `Nested Sequence 441`
- `Nested Sequence 51`
- `Nested Sequence 52`
- `Nested Sequence 56`
- `Nested Sequence 60`
- `Nested Sequence 61`
- `Nested Sequence 62`
- `Nested Sequence 63`
- `Nested Sequence 64`
- `Nested Sequence 65`
- `Nested Sequence 66`
- `Nested Sequence 67`
- `Nested Sequence 68`
- `Nested Sequence 69`
- `Nested Sequence 71`
- `Nested Sequence 72`
- `Nested Sequence 81`
- `Nested Sequence 82`
- `Nested Sequence 86`
- `Nested Sequence 91`
- `Nested Sequence 96`
- `Nog steeds vorm zoeken`
- `Video zoeken`
- `•	Nooit schatten: als iets niet berekenbaar → ERROR + uitleg`

### Ijsje eten (178)
- `178 Ijsje eten`
- `Om mij heen kijkend in het huis ijsje eten`

### informatieve video's (64)
- `192 informatieve video's luisteren`
- `64 informatieve video's`
- `Annelie Tanden gepoetst video teruggeken geheel` *(zelfde lower-case zin ×2 in bron)*
- `Dekenbankmode en de video`
- `Eten en Informatieve video over filmmaken` *(zelfde lower-case zin ×2 in bron)*
- `Fake morning routine video gemaakt`
- `Informatieve video` *(zelfde lower-case zin ×4 in bron)*
- `Informatieve video broodje maken` *(zelfde lower-case zin ×2 in bron)*
- `Informatieve video geluisterd`
- `Informatieve video over filmmaken` *(zelfde lower-case zin ×2 in bron)*
- `Informatieve videos`
- `Pagga en  Informatieve video` *(zelfde lower-case zin ×2 in bron)*
- `Pinet video?`
- `Poep video gemaakt`
- `SHORT FORM LEREN video afkijken`
- `Video over lego`

### informatieve video's luisteren (192)
- `192 informatieve video's luisteren`
- `Informatieve video geluisterd`
- `Systeem en formule grafiekvideo uitgewerkt`

### inpakken
- `252 cadeau inpakken`
- `Aangekleed inpakken` *(zelfde lower-case zin ×2 in bron)*
- `Eten cadeau inpakken` *(zelfde lower-case zin ×2 in bron)*
- `Ik ga inpakken`
- `Ineens yt`
- `inpakken` *(zelfde lower-case zin ×4 in bron)*
- `Inpakken en aankleden`
- `Inpakken schoenen aan` *(zelfde lower-case zin ×5 in bron)*
- `inpakken.mp4`
- `Input`
- `Intensity`
- `Kletsen papa mama inpakken schoenen aan plassen` *(zelfde lower-case zin ×2 in bron)*
- `Spullen inpakken en lopen` *(zelfde lower-case zin ×2 in bron)*
- `takenlijst` *(zelfde lower-case zin ×2 in bron)*
- `wakker` *(zelfde lower-case zin ×8 in bron)*
- `Wakker 2`
- `Wakker2`

### isa bellen (245)
- `("21:58", "Gekletst met isa en mees"),`
- `("22:12", "Toch nog even isa chillins"),`
- `163 bellen met ISA`
- `2 uur lang wekker negeren en doorsnoozen en annelie bellen`
- `245 isa bellen`
- `Annelie bellen28.mp4`
- `Beetje gekletst isa en annelei`
- `Bellen met isa`
- `Chiegelen  mees isa brecht anne`
- `Internetvideos doornemen mees isa brecht anne`
- `isa` *(zelfde lower-case zin ×8 in bron)*
- `Isa annelie` *(zelfde lower-case zin ×2 in bron)*
- `Isa bellen` *(zelfde lower-case zin ×2 in bron)*
- `Lader gezocht voor camera isa en gevonden`
- `Met isa gekletst en gechiegelt`
- `Met isa gekletst over dag`
- `Met isa in park gechillt gerookt en naar huis gefietst boodschap`
- `Nested Sequence 204`
- `Nested Sequence 205`
- `Nested Sequence 224`
- `Nested Sequence 225`
- `Nested Sequence 234`
- `Nested Sequence 235`
- `Nested Sequence 241`
- `Nested Sequence 243`
- `Nested Sequence 245`
- `Nested Sequence 246`
- `Nested Sequence 248`
- `Nested Sequence 249`
- `Nested Sequence 250`
- `Nested Sequence 252`
- `Nested Sequence 253`
- `Nested Sequence 254`
- `Nested Sequence 258`
- `Nested Sequence 259`
- `Nested Sequence 264`
- `Nested Sequence 265`
- `Nested Sequence 274`
- `Nested Sequence 275`
- `Nested Sequence 284`
- `Nested Sequence 324`
- `Nested Sequence 325`
- `Nested Sequence 345`
- `Nested Sequence 405`
- `Nested Sequence 435`
- `Nested Sequence 445`
- `Nested Sequence 45`
- `Noodles gegeten en met isa gekletst`
- `Ontbijten en met isa en mees praten`
- `Toch nog even isa chillins`
- `Vlooienmars onderzoekenen bespreken met isa` *(zelfde lower-case zin ×2 in bron)*

### isa geeft lijstjes catogorie tour
- `# Bereken P en S voor de totale duur`
- `isa` *(zelfde lower-case zin ×8 in bron)*

### isa leest inhoud lijstjes
- `isa` *(zelfde lower-case zin ×8 in bron)*
- `takenlijst` *(zelfde lower-case zin ×2 in bron)*

### jas aan (246)
- `246 jas aan`
- `Aan het ontbijten`
- `Poep jas aan` *(zelfde lower-case zin ×2 in bron)*
- `Tosti gegegeten nog geprobeerd te ontsnappen annelie opgehaald met yannick ontsnapt aan de deep state`
- `Trui aan phön onder kleding en opruimen`
- `Werken aan verslag` *(zelfde lower-case zin ×2 in bron)*

### jointje rollen (124)
- `124 jointje rollen`
- `Jointje gemaakt tijdens film koakatski`
- `Pagga en jointje`

### kaart maken (114)
- `114 kaart maken`
- `Broodje maken filmend` *(zelfde lower-case zin ×2 in bron)*
- `Kaart gemaakt`
- `Klaar aanmelding`
- `Ontbijt maken liftmoment annelie` *(zelfde lower-case zin ×2 in bron)*

### kaarten
- `1 maart` *(zelfde lower-case zin ×2 in bron)*
- `10 maart` *(zelfde lower-case zin ×2 in bron)*
- `11 maart` *(zelfde lower-case zin ×2 in bron)*
- `12 maart` *(zelfde lower-case zin ×2 in bron)*
- `13 maart` *(zelfde lower-case zin ×2 in bron)*
- `14 maart` *(zelfde lower-case zin ×2 in bron)*
- `15 maart` *(zelfde lower-case zin ×2 in bron)*
- `16 maart` *(zelfde lower-case zin ×2 in bron)*
- `17 maart` *(zelfde lower-case zin ×2 in bron)*
- `18 maart` *(zelfde lower-case zin ×2 in bron)*
- `19 maart` *(zelfde lower-case zin ×2 in bron)*
- `2 maart`
- `20 maart` *(zelfde lower-case zin ×2 in bron)*
- `21 maart` *(zelfde lower-case zin ×2 in bron)*
- `22 maart` *(zelfde lower-case zin ×2 in bron)*
- `23 maart` *(zelfde lower-case zin ×2 in bron)*
- `24 maart` *(zelfde lower-case zin ×2 in bron)*
- `25 maart` *(zelfde lower-case zin ×2 in bron)*
- `26 maart` *(zelfde lower-case zin ×2 in bron)*
- `27 maart` *(zelfde lower-case zin ×2 in bron)*
- `28 maart` *(zelfde lower-case zin ×2 in bron)*
- `29 maart` *(zelfde lower-case zin ×2 in bron)*
- `2maart`
- `3 maart` *(zelfde lower-case zin ×2 in bron)*
- `30maart\`
- `4m,aart`
- `4maart`
- `5 maart` *(zelfde lower-case zin ×2 in bron)*
- `6 maart` *(zelfde lower-case zin ×2 in bron)*
- `7 maart`
- `7maart`
- `8 maart` *(zelfde lower-case zin ×2 in bron)*
- `9 maart` *(zelfde lower-case zin ×2 in bron)*
- `Aanrecht`
- `Adjustments`
- `Apa bronnen` *(zelfde lower-case zin ×3 in bron)*
- `Geklaart door de kapsalon`
- `Kaart gemaakt`
- `kaarten`
- `kaarten.mp4`
- `Klaar aanmelding`
- `Klaar eten` *(zelfde lower-case zin ×2 in bron)*
- `Klaar met kopen` *(zelfde lower-case zin ×2 in bron)*
- `Klaargaan zitten typen`
- `Sharpen`

### Kamer opruimen (113)
- `113 Kamer opruimen`
- `Alles opgeruimt en weer aangekleed`
- `Gechillt en geblowt en gedrinken in nieuwe kamer`
- `Geluched met marco en isa op balkon kamer opruimen`
- `Kamer opruimen`
- `Kamer opruimen dansen druiven chappen` *(zelfde lower-case zin ×2 in bron)*
- `Kamer van yannick gedaan en dus ook daar heen met auto en ook gelunched`
- `Nested Sequence 113`
- `opruimen` *(zelfde lower-case zin ×7 in bron)*
- `Scherven opruimen en net thuis van meer spiegels halen`
- `Trui aan phön onder kleding en opruimen`

### Kamer yannick inrichten dus boren en bouwen (119)
- `119`
- `119 Kamer yannick inrichten dus boren en bouwen`
- `Kamer van yannick gedaan en dus ook daar heen met auto en ook gelunched`
- `Weg bij feest dus gedronken en geblowt beetje gekaart`
- `yannicksusen en ochtendseks`

### kapot, 6 seconden (20)
- `20 kapot, 6 seconden,`
- `Feest mama 30 seconden gefilmd dus kweeni over filmend` *(zelfde lower-case zin ×2 in bron)*

### kastje ophangen
- `Ease Out`
- `Kastje opgehangen filmend` *(zelfde lower-case zin ×2 in bron)*
- `kastje ophangen.mp4`
- `Soep opgewarmt`

### kastplank legen (85)
- `85 kastplank legen`
- `Kapsalon en pil`
- `Nested Sequence 285`
- `Nested Sequence 385`
- `Nested Sequence 85`

### kattenbakzak In de koker (103)
- `103 kattenbakzak In de koker,`
- `Dansen in de keuken filmen`

### kaulo hart winnen met regenwormen (60)
- `# Startpunt eerste regel onbekend`
- `60 kaulo hart winnen met regenwormen`
- `Kaulo hard winnen met regenwormem`

### Kermis rad plus de rij (222)
- `222 Kermis rad plus de rij`
- `Kermis rad plus de rij` *(zelfde lower-case zin ×2 in bron)*

### keukenblad
- `42 keukenblad afwas`
- `Keukenblad` *(zelfde lower-case zin ×2 in bron)*
- `Keukenblad filmend` *(zelfde lower-case zin ×2 in bron)*
- `Keukenblad koken isa` *(zelfde lower-case zin ×2 in bron)*
- `keukenblad.mp4`
- `Keukenbladstrak` *(zelfde lower-case zin ×2 in bron)*
- `Keukenbladstrak  kletsen met isa` *(zelfde lower-case zin ×2 in bron)*
- `keukenbladweerspiegelingbetovering.mp4`
- `keukenstraktrek`
- `Keuklensessie afleiding? Keukenblad?` *(zelfde lower-case zin ×2 in bron)*
- `Overlays Enabled`

### keukenblad afwas (42)
- *(geen duidelijke match in deze ruwe data; kies of verzin 1–2 korte triggers om te goedkeuren)*

### keukenbladweerspiegelingbetovering
- `# Startpunt eerste regel onbekend`
- `keukenbladweerspiegelingbetovering.mp4`

### kietelen (136)
- `136 kietelen`
- `if len(delen) < 2:`
- `Ineens yt`
- `Nested Sequence 06`
- `Nested Sequence 103`
- `Nested Sequence 113`
- `Nested Sequence 123`
- `Nested Sequence 130`
- `Nested Sequence 131`
- `Nested Sequence 133`
- `Nested Sequence 134`
- `Nested Sequence 135`
- `Nested Sequence 136`
- `Nested Sequence 138`
- `Nested Sequence 153`
- `Nested Sequence 161`
- `Nested Sequence 162`
- `Nested Sequence 163`
- `Nested Sequence 164`
- `Nested Sequence 165`
- `Nested Sequence 166`
- `Nested Sequence 167`
- `Nested Sequence 169`
- `Nested Sequence 173`
- `Nested Sequence 176`
- `Nested Sequence 183`
- `Nested Sequence 186`
- `Nested Sequence 193`
- `Nested Sequence 196`
- `Nested Sequence 216`
- `Nested Sequence 236`
- `Nested Sequence 306`
- `Nested Sequence 313`
- `Nested Sequence 316`
- `Nested Sequence 326`
- `Nested Sequence 336`
- `Nested Sequence 346`
- `Nested Sequence 36`
- `Nested Sequence 360`
- `Nested Sequence 361`
- `Nested Sequence 362`
- `Nested Sequence 363`
- `Nested Sequence 364`
- `Nested Sequence 365`
- `Nested Sequence 367`
- `Nested Sequence 368`
- `Nested Sequence 376`
- `Nested Sequence 386`
- `Nested Sequence 413`
- `Nested Sequence 416`
- `Nested Sequence 436`
- `Nested Sequence 56`
- `Nested Sequence 60`
- `Nested Sequence 65`
- `Nested Sequence 66`
- `Nested Sequence 67`

### kijken naar de wind
- `# premier waarde`
- `# Tijd omzetten naar minuten` *(zelfde lower-case zin ×2 in bron)*
- `150, kijkend naar de wind,`
- `Dekenbankmode en de video`
- `Fiets naar park`
- `Fitesemn naar huis`
- `Gefietst naar lidl`
- `Gefietst naar lidl en bvoodschap`
- `Gekookt en dat gefilmt`
- `Kijken hoe de wind binnenkomt`
- `Kijken naar de wind die voorbij gaat`
- `Loopjer naar fietrs`
- `Naar dbs gefiets`
- `Naar huis en thuiskomen`
- `Sequence Width`

### kijken naar hoe isa sorteerd
- `# Tijd omzetten naar minuten` *(zelfde lower-case zin ×2 in bron)*
- `Fitesemn naar huis`
- `isa` *(zelfde lower-case zin ×8 in bron)*
- `Met isa in park gechillt gerookt en naar huis gefietst boodschap`
- `Naar huis en thuiskomen`
- `Naar huis gefietst`
- `Net wakker door wekker`
- `Ontbijten en met isa en mees praten`
- `Wakker banaanmethylfenidaaat`
- `WAKKER maar ook al aangekleed`

### kijkend naar de wind (150)
- `150, kijkend naar de wind,`
- `End` *(zelfde lower-case zin ×2 in bron)*
- `if len(data["eindtijden"]) > 1:`
- `Kijken hoe de wind binnenkomt`

### kleding vouwen
- `Blend Mode`
- `Trui aan phön onder kleding en opruimen`

### kletsen annelie meesmiemoes isa (257)
- `116 kletsen, Annelie, Piemelmees en ISA.`
- `120 kletsen salem ISA, Melle Enque en Annelie.`
- `257 kletsen annelie meesmiemoes isa`
- `Annelie` *(zelfde lower-case zin ×8 in bron)*
- `Annelie mees` *(zelfde lower-case zin ×3 in bron)*
- `Annelie mees isa` *(zelfde lower-case zin ×2 in bron)*
- `isa` *(zelfde lower-case zin ×8 in bron)*
- `Isa annelie` *(zelfde lower-case zin ×2 in bron)*
- `kletsen` *(zelfde lower-case zin ×2 in bron)*
- `Mees` *(zelfde lower-case zin ×4 in bron)*

### kletsen ISA en mezen (146)
- `("21:58", "Gekletst met isa en mees"),`
- `146 kletsen ISA en mezen`
- `Beetje gekletst isa en annelei`
- `Gekletst met isa en mees`
- `isa` *(zelfde lower-case zin ×8 in bron)*
- `kletsen` *(zelfde lower-case zin ×2 in bron)*
- `Kletsen isa en opruimen`
- `kletsenisa en o brother`
- `Naar huis en thuiskomen`

### kletsen ISA en piemelmees (58)
- `("21:58", "Gekletst met isa en mees"),`
- `116 kletsen, Annelie, Piemelmees en ISA.`
- `148 kletsen met ISA Brecht, Anne piemelmees`
- `58 kletsen ISA en piemelmees`
- `Beetje gekletst isa en annelei`
- `isa` *(zelfde lower-case zin ×8 in bron)*
- `kletsen` *(zelfde lower-case zin ×2 in bron)*
- `Kletsen isa en opruimen`
- `Kletsen isa en piemelmees`
- `kletsen piemelmees isa brecht anne`
- `kletsen piemelmees isa mees brecht anne`
- `Langs piemelmees poepen fietsen dansen drinken druppels kletsen yannick melle isa elena en meer mensen waarvan ik de naa niet meer weet`
- `Mees` *(zelfde lower-case zin ×4 in bron)*

### kletsen isa piemelmees
- `("21:58", "Gekletst met isa en mees"),`
- `116 kletsen, Annelie, Piemelmees en ISA.`
- `148 kletsen met ISA Brecht, Anne piemelmees`
- `57 kletsen met piemelmees`
- `58 kletsen ISA en piemelmees`
- `Beetje gekletst isa en annelei`
- `Gegeten en gekookt kletsen isa piemelmees en annelie`
- `Gekletst met isa en mees`
- `Ijsjes isa mees` *(zelfde lower-case zin ×2 in bron)*
- `isa` *(zelfde lower-case zin ×8 in bron)*
- `kletsen` *(zelfde lower-case zin ×2 in bron)*
- `Kletsen isa en opruimen`
- `Kletsen isa en piemelmees`
- `kletsen piemelmees isa brecht anne`
- `kletsen piemelmees isa mees brecht anne`
- `kletsenisa en o brother`
- `Langs piemelmees poepen fietsen dansen drinken druppels kletsen yannick melle isa elena en meer mensen waarvan ik de naa niet meer weet`
- `Mees` *(zelfde lower-case zin ×4 in bron)*
- `Supermarkt en supermarkt beeld`
- `Videos tonen aan piemelmees en isa`

### kletsen mama
- `Feest mama 30 seconden gefilmd dus kweeni over filmend` *(zelfde lower-case zin ×2 in bron)*
- `kletsen` *(zelfde lower-case zin ×2 in bron)*
- `Kletsen mama verfilmd` *(zelfde lower-case zin ×2 in bron)*
- `kletsen mama.mp4`
- `Kletsen met isa` *(zelfde lower-case zin ×2 in bron)*
- `Kletsen met maud`
- `Les manne klaar`

### kletsen marco en isa
- `Bankkussens weer er in gedaan` *(zelfde lower-case zin ×2 in bron)*
- `Filmpje maken kletsen marco isa` *(zelfde lower-case zin ×2 in bron)*
- `Fitesemn naar huis`
- `Gefietst naar lidl en bvoodschap`
- `Geklaart door de kapsalon`
- `Gekookt  kletsen met isa` *(zelfde lower-case zin ×2 in bron)*
- `isa` *(zelfde lower-case zin ×8 in bron)*
- `kletsen` *(zelfde lower-case zin ×2 in bron)*
- `kletsen marco en isa.mp4`
- `Kletsen met isa` *(zelfde lower-case zin ×2 in bron)*
- `Kletsen salem en isa`
- `Luma vs Sat`
- `Ontbeten en cr`
- `Schrjven voor open call`

### kletsen mees
- `"19:37\tOranje boodschap met kapitien mees",`
- `("21:58", "Gekletst met isa en mees"),`
- `106 kletsen. Isa mees en Melle`
- `133 mees en Annelie kletsen`
- `3 broodje gegeten en mees annelie gekletst`
- `Bij de nijverheid maar daarvoor dus nmog even shotje bij warmoes hallo zeggen tegen mees met yannick`
- `Blend Mode`
- `Chiegelen  mees isa brecht anne`
- `Geklets met mees en spullen ingepakt`
- `Gekletst met mees over hoe berlijn was`
- `Gekookt  kletsen met isa` *(zelfde lower-case zin ×2 in bron)*
- `Internetvideos doornemen mees isa brecht anne`
- `kletsen` *(zelfde lower-case zin ×2 in bron)*
- `Kletsen eline` *(zelfde lower-case zin ×2 in bron)*
- `Kletsen isa mees`
- `Kletsen mees` *(zelfde lower-case zin ×4 in bron)*
- `Kletsen mees eten opwarmen`
- `kletsen mees.mp4`
- `Kletsen met isa` *(zelfde lower-case zin ×2 in bron)*
- `Kletsen met isa en mees`
- `Kletsen met mees`
- `Kletsen met norah isa en mees visualiseren Kletsen met norah en mees gevisualiseerd` *(zelfde lower-case zin ×2 in bron)*
- `kletsen piemelmees isa mees brecht anne`
- `kletsenisa en o brother`
- `Kubo les deel 1`
- `Langs schoenmaken gegaan nu onderweg naar mees huis`
- `Mees` *(zelfde lower-case zin ×4 in bron)*
- `mees expo lopen eten bestellen kletsen met isa en mees`
- `Naar bed tanden gepoetst gekletst met mees en annelie`
- `Nu weer bij mees thuis`
- `Ontbeten en cr`
- `Ontbijten en met isa en mees praten`
- `Oranje boodschap met kapitien mees`
- `Papiertje gezocht en pakketje opnieuw aangevraagt mees helpen met ske-`
- `Plas mees` *(zelfde lower-case zin ×2 in bron)*
- `Portfolio maken kletsen mees`
- `Presentatie maken  Kletsen  norah mees isa` *(zelfde lower-case zin ×2 in bron)*
- `Tandengepoetst gepoept gekletst met annelie en mees.`
- `Vertrekken bij mees en een spiegel vinden`

### kletsen melle
- `106 kletsen. Isa mees en Melle`
- `120 kletsen salem ISA, Melle Enque en Annelie.`
- `121 kletsen yannick Salem Melle en Annelie`
- `204 kletsen Yannick Melle ISA`
- `87 kletsen met Melle`
- `Beetje gekletst isa en annelei`
- `Blend Mode`
- `Dbs optreden melle`
- `Gefietst naar lidl`
- `kletsen` *(zelfde lower-case zin ×2 in bron)*
- `Kletsen eline` *(zelfde lower-case zin ×2 in bron)*
- `kletsen melle.mp4`
- `Kubo les deel 1`
- `Langs piemelmees poepen fietsen dansen drinken druppels kletsen yannick melle isa elena en meer mensen waarvan ik de naa niet meer weet`

### kletsen melle yannick
- `121 kletsen yannick Salem Melle en Annelie`
- `15 kletsen yannick`
- `204 kletsen Yannick Melle ISA`
- `Gewiit  en even Gesnacked`
- `kletsen` *(zelfde lower-case zin ×2 in bron)*
- `Langs piemelmees poepen fietsen dansen drinken druppels kletsen yannick melle isa elena en meer mensen waarvan ik de naa niet meer weet`
- `Les manne klaar`
- `Ontbeten en cr`
- `Sequence Pixel Ratio`

### kletsen met Eline (154)
- `154 kletsen met Eline.`
- `Bankkussens weer er in gedaan` *(zelfde lower-case zin ×2 in bron)*
- `delen = regel.split(" ", 1)`
- `eline` *(zelfde lower-case zin ×2 in bron)*
- `Gekletst en geknuffelt met annelie`
- `kletsen` *(zelfde lower-case zin ×2 in bron)*
- `Kletsen met annelie`
- `Nested Sequence 154`

### kletsen met ISA Brecht, Anne piemelmees (148)
- `148 kletsen met ISA Brecht, Anne piemelmees`
- `Chiegelen  mees isa brecht anne`
- `Internetvideos doornemen mees isa brecht anne`
- `isa` *(zelfde lower-case zin ×8 in bron)*
- `kletsen` *(zelfde lower-case zin ×2 in bron)*
- `kletsen piemelmees isa brecht anne`
- `kletsen piemelmees isa mees brecht anne`
- `Mees` *(zelfde lower-case zin ×4 in bron)*

### kletsen met maud (162)
- `162 kletsen met maud`
- `kletsen` *(zelfde lower-case zin ×2 in bron)*
- `Kletsen met maud`
- `Vertrek met auto`

### kletsen met Melle (87)
- `87 kletsen met Melle`
- `delen = regel.split("\t")`
- `Geklets met mees en spullen ingepakt`
- `kletsen` *(zelfde lower-case zin ×2 in bron)*
- `Kletsen met mees`
- `Nested Sequence 287`
- `Nested Sequence 387`

### kletsen met papa (12)
- `"14:05\tLuchen en kletsen met papa",`
- `12 kletsen met papa`
- `Gekookt  kletsen met isa` *(zelfde lower-case zin ×2 in bron)*
- `kletsen` *(zelfde lower-case zin ×2 in bron)*
- `Luchen en kletsen met papa`
- `papa` *(zelfde lower-case zin ×3 in bron)*

### kletsen met piemelmees (57)
- `148 kletsen met ISA Brecht, Anne piemelmees`
- `57 kletsen met piemelmees`
- `kletsen` *(zelfde lower-case zin ×2 in bron)*
- `Mees` *(zelfde lower-case zin ×4 in bron)*
- `Sequence Pixel Ratio`

### kletsen met yannick
- `15 kletsen yannick`
- `Bij de nijverheid maar daarvoor dus nmog even shotje bij warmoes hallo zeggen tegen mees met yannick`
- `Gefietst en korte klets met Annelie`
- `Gekletst en geknuffelt met annelie`
- `Gekookt  kletsen met isa` *(zelfde lower-case zin ×2 in bron)*
- `Gewiit  en even Gesnacked`
- `Kamer van yannick gedaan en dus ook daar heen met auto en ook gelunched`
- `kletsen` *(zelfde lower-case zin ×2 in bron)*
- `Kletsen met annelie`
- `Kletsen met isa` *(zelfde lower-case zin ×2 in bron)*
- `kletsen met yannick.mp4`
- `Les manne klaar`
- `Met yannick in park gekletst`
- `Ontbeten en cr`
- `Soep en bestanden`
- `Tint Balance`
- `Tosti gegegeten nog geprobeerd te ontsnappen annelie opgehaald met yannick ontsnapt aan de deep state`
- `Wakker bannanmythik`

### kletsen miesmoes annelie
- `3 broodje gegeten en mees annelie gekletst`
- `Aangekleed annelie` *(zelfde lower-case zin ×2 in bron)*
- `Aangekomen bij annelie`
- `Annelie` *(zelfde lower-case zin ×8 in bron)*
- `Beetje gekletst isa en annelei`
- `Broodje gemaakt en ontbeten met annelie`
- `Bus annelie` *(zelfde lower-case zin ×3 in bron)*
- `Doei kusjes annelie`
- `Gefietst en korte klets met Annelie`
- `Gekletst en geknuffelt met annelie`
- `Isa annelie` *(zelfde lower-case zin ×2 in bron)*
- `kletsen` *(zelfde lower-case zin ×2 in bron)*
- `Kletsen met annelie`
- `kletsen miesmoes annelie.mp4`
- `Ontbijt maken liftmoment annelie` *(zelfde lower-case zin ×2 in bron)*
- `praten miesmoes annelie.mp4`
- `Yogurt gegeten mees annelie` *(zelfde lower-case zin ×2 in bron)*

### kletsen norah mees
- `Gefietst  naar les`
- `kletsen` *(zelfde lower-case zin ×2 in bron)*
- `Kletsen met norah isa en mees visualiseren Kletsen met norah en mees gevisualiseerd` *(zelfde lower-case zin ×2 in bron)*
- `Kletsen norah mees` *(zelfde lower-case zin ×3 in bron)*
- `kletsen norah mees isa.mp4`
- `kletsen norah mees.mp4`
- `kletsenisa en o brother`
- `Mees` *(zelfde lower-case zin ×4 in bron)*
- `Net wakker door wekker`
- `Presentatie maken  Kletsen  norah mees isa` *(zelfde lower-case zin ×2 in bron)*
- `Procent voor in premiere`
- `yannicksusen en ochtendseks`

### kletsen norah mees isa
- `("21:58", "Gekletst met isa en mees"),`
- `106 kletsen. Isa mees en Melle`
- `Chiegelen  mees isa brecht anne`
- `Gekookt  kletsen met isa` *(zelfde lower-case zin ×2 in bron)*
- `Internetvideos doornemen mees isa brecht anne`
- `isa` *(zelfde lower-case zin ×8 in bron)*
- `kletsen` *(zelfde lower-case zin ×2 in bron)*
- `Kletsen  norah mees isa` *(zelfde lower-case zin ×3 in bron)*
- `Kletsen isa mees`
- `Kletsen met isa` *(zelfde lower-case zin ×2 in bron)*
- `Kletsen met isa en mees`
- `Kletsen met norah isa en mees visualiseren Kletsen met norah en mees gevisualiseerd` *(zelfde lower-case zin ×2 in bron)*
- `kletsen norah mees isa.mp4`
- `kletsen piemelmees isa mees brecht anne`
- `Mees` *(zelfde lower-case zin ×4 in bron)*
- `mees expo lopen eten bestellen kletsen met isa en mees`
- `Nu weer bij mees thuis`
- `Ontbijten en met isa en mees praten`
- `Presentatie maken  Kletsen  norah mees isa` *(zelfde lower-case zin ×2 in bron)*
- `yannicksusen en ochtendseks`

### kletsen papa
- `"14:05\tLuchen en kletsen met papa",`
- `12 kletsen met papa`
- `81 kletsen papa en Mama`
- `eten Kletsen papa mama` *(zelfde lower-case zin ×4 in bron)*
- `Fiets naar park`
- `Gegeten in park`
- `kletsen` *(zelfde lower-case zin ×2 in bron)*
- `kletsen papa en mama.mp4`
- `Kletsen papa mama` *(zelfde lower-case zin ×4 in bron)*
- `Kletsen papa mama inpakken schoenen aan plassen` *(zelfde lower-case zin ×2 in bron)*
- `kletsen papa mama onno.mp4`
- `Kletsen papa mama verfilmd` *(zelfde lower-case zin ×2 in bron)*
- `kletsen papa mama.mp4`
- `Kletsen papa verfilmd` *(zelfde lower-case zin ×2 in bron)*
- `kletsen papa.mp4`
- `kletsenpapaeneten`
- `Luchen en kletsen met papa`
- `papa` *(zelfde lower-case zin ×3 in bron)*

### kletsen papa en mama
- `81 kletsen papa en Mama`
- `Bankkussens weer er in gedaan` *(zelfde lower-case zin ×2 in bron)*
- `kletsen` *(zelfde lower-case zin ×2 in bron)*
- `kletsen papa en mama.mp4`
- `Kletsen papa mama` *(zelfde lower-case zin ×4 in bron)*
- `kletsenpapaeneten`
- `Ontbeten en cr`
- `papa` *(zelfde lower-case zin ×3 in bron)*

### kletsen papa en Mama (81)
- `Ik denk dat ik hier om 8:28`
- `kletsen` *(zelfde lower-case zin ×2 in bron)*
- `papa` *(zelfde lower-case zin ×3 in bron)*

### kletsen papa mama
- `eten Kletsen papa mama` *(zelfde lower-case zin ×4 in bron)*
- `kletsen` *(zelfde lower-case zin ×2 in bron)*
- `Kletsen papa mama` *(zelfde lower-case zin ×4 in bron)*
- `Kletsen papa mama inpakken schoenen aan plassen` *(zelfde lower-case zin ×2 in bron)*
- `kletsen papa mama onno.mp4`
- `Kletsen papa mama verfilmd` *(zelfde lower-case zin ×2 in bron)*
- `kletsen papa mama.mp4`
- `Lopen papa mama` *(zelfde lower-case zin ×3 in bron)*
- `papa` *(zelfde lower-case zin ×3 in bron)*

### kletsen papa mama onno
- `Drinken onno papa mama` *(zelfde lower-case zin ×2 in bron)*
- `kletsen` *(zelfde lower-case zin ×2 in bron)*
- `kletsen papa mama onno.mp4`
- `Leren over short form content`
- `onno papa mama` *(zelfde lower-case zin ×3 in bron)*
- `onno papa mama filmend` *(zelfde lower-case zin ×2 in bron)*
- `papa` *(zelfde lower-case zin ×3 in bron)*
- `Plassen onno papa mama` *(zelfde lower-case zin ×2 in bron)*

### kletsen salem ISA, Melle Enque en Annelie (120)
- `120`
- `120 kletsen salem ISA, Melle Enque en Annelie.`
- `Annelie` *(zelfde lower-case zin ×8 in bron)*
- `isa` *(zelfde lower-case zin ×8 in bron)*
- `kletsen` *(zelfde lower-case zin ×2 in bron)*

### kletsen yannick (15)
- `121 kletsen yannick Salem Melle en Annelie`
- `15 kletsen yannick`
- `204 kletsen Yannick Melle ISA`
- `Bij de nijverheid maar daarvoor dus nmog even shotje bij warmoes hallo zeggen tegen mees met yannick`
- `Kamer van yannick gedaan en dus ook daar heen met auto en ook gelunched`
- `kletsen` *(zelfde lower-case zin ×2 in bron)*
- `kringkloop[yannick`
- `Langs piemelmees poepen fietsen dansen drinken druppels kletsen yannick melle isa elena en meer mensen waarvan ik de naa niet meer weet`
- `Met yannick in park gekletst`
- `Spullen bij yannick weggebracht en yannick doei gezegt en nu weer thuis`
- `Tosti gegegeten nog geprobeerd te ontsnappen annelie opgehaald met yannick ontsnapt aan de deep state`

### kletsen Yannick Melle ISA (204)
- `106 kletsen. Isa mees en Melle`
- `120 kletsen salem ISA, Melle Enque en Annelie.`
- `121 kletsen yannick Salem Melle en Annelie`
- `204 kletsen Yannick Melle ISA`
- `isa` *(zelfde lower-case zin ×8 in bron)*
- `kletsen` *(zelfde lower-case zin ×2 in bron)*
- `Langs piemelmees poepen fietsen dansen drinken druppels kletsen yannick melle isa elena en meer mensen waarvan ik de naa niet meer weet`
- `Met yannick in park gekletst`

### kletsen yannick Salem Melle en Annelie (121)
- `120 kletsen salem ISA, Melle Enque en Annelie.`
- `121 kletsen yannick Salem Melle en Annelie`
- `Annelie` *(zelfde lower-case zin ×8 in bron)*
- `Beetje gekletst isa en annelei`
- `kletsen` *(zelfde lower-case zin ×2 in bron)*
- `Tosti gegegeten nog geprobeerd te ontsnappen annelie opgehaald met yannick ontsnapt aan de deep state`

### kletsen, Annelie, Piemelmees en ISA (116)
- `116 kletsen, Annelie, Piemelmees en ISA.`
- `120 kletsen salem ISA, Melle Enque en Annelie.`
- `148 kletsen met ISA Brecht, Anne piemelmees`
- `257 kletsen annelie meesmiemoes isa`
- `58 kletsen ISA en piemelmees`
- `Annelie` *(zelfde lower-case zin ×8 in bron)*
- `Dadels gegeten en geklets en chipjes annelie peimelmees en isa`
- `isa` *(zelfde lower-case zin ×8 in bron)*
- `Isa annelie` *(zelfde lower-case zin ×2 in bron)*
- `kletsen` *(zelfde lower-case zin ×2 in bron)*
- `Kletsen isa en piemelmees`
- `kletsen piemelmees isa brecht anne`
- `kletsen piemelmees isa mees brecht anne`
- `Langs piemelmees poepen fietsen dansen drinken druppels kletsen yannick melle isa elena en meer mensen waarvan ik de naa niet meer weet`
- `Mees` *(zelfde lower-case zin ×4 in bron)*
- `Videos tonen aan piemelmees en isa`

### kletsen. Isa mees en Melle (106)
- `"20:54\tVideos gekeken met melle ne isa en mees",`
- `("21:58", "Gekletst met isa en mees"),`
- `106 kletsen. Isa mees en Melle`
- `120 kletsen salem ISA, Melle Enque en Annelie.`
- `204 kletsen Yannick Melle ISA`
- `Beetje gekletst isa en annelei`
- `Bestanden gegeten en gelachen isa en mees en melle`
- `Chiegelen  mees isa brecht anne`
- `Geklets met mees en spullen ingepakt`
- `Gekletst met isa mees mees`
- `Internetvideos doornemen mees isa brecht anne`
- `isa` *(zelfde lower-case zin ×8 in bron)*
- `isa mees` *(zelfde lower-case zin ×6 in bron)*
- `kletsen` *(zelfde lower-case zin ×2 in bron)*
- `Kletsen isa mees`
- `Kletsen met isa en mees`
- `Kletsen met norah isa en mees visualiseren Kletsen met norah en mees gevisualiseerd` *(zelfde lower-case zin ×2 in bron)*
- `kletsen piemelmees isa mees brecht anne`
- `Langs piemelmees poepen fietsen dansen drinken druppels kletsen yannick melle isa elena en meer mensen waarvan ik de naa niet meer weet`
- `Mees` *(zelfde lower-case zin ×4 in bron)*
- `mees expo lopen eten bestellen kletsen met isa en mees`
- `Ontbijten en met isa en mees praten`
- `Presentatie maken  Kletsen  norah mees isa` *(zelfde lower-case zin ×2 in bron)*
- `Videos gekeken met melle ne isa en mees`

### kletsten algemeen (142)
- `142 kletsten algemeen`
- `188 kletsten algemeen`
- `BESTANDMANAGEMENT`
- `Nested Sequence 01`
- `Nested Sequence 06`
- `Nested Sequence 10`
- `Nested Sequence 101`
- `Nested Sequence 102`
- `Nested Sequence 103`
- `Nested Sequence 104`
- `Nested Sequence 105`
- `Nested Sequence 107`
- `Nested Sequence 108`
- `Nested Sequence 109`
- `Nested Sequence 110`
- `Nested Sequence 111`
- `Nested Sequence 113`
- `Nested Sequence 114`
- `Nested Sequence 115`
- `Nested Sequence 117`
- `Nested Sequence 119`
- `Nested Sequence 120`
- `Nested Sequence 121`
- `Nested Sequence 122`
- `Nested Sequence 123`
- `Nested Sequence 124`
- `Nested Sequence 126`
- `Nested Sequence 127`
- `Nested Sequence 128`
- `Nested Sequence 129`
- `Nested Sequence 130`
- `Nested Sequence 131`
- `Nested Sequence 133`
- `Nested Sequence 134`
- `Nested Sequence 135`
- `Nested Sequence 138`
- `Nested Sequence 140`
- `Nested Sequence 141`
- `Nested Sequence 142`
- `Nested Sequence 144`
- `Nested Sequence 145`
- `Nested Sequence 148`
- `Nested Sequence 149`
- `Nested Sequence 150`
- `Nested Sequence 151`
- `Nested Sequence 152`
- `Nested Sequence 153`
- `Nested Sequence 154`
- `Nested Sequence 155`
- `Nested Sequence 157`
- `Nested Sequence 161`
- `Nested Sequence 162`
- `Nested Sequence 163`
- `Nested Sequence 164`
- `Nested Sequence 165`
- `Nested Sequence 166`
- `Nested Sequence 167`
- `Nested Sequence 169`
- `Nested Sequence 171`
- `Nested Sequence 173`
- `Nested Sequence 174`
- `Nested Sequence 175`
- `Nested Sequence 176`
- `Nested Sequence 177`
- `Nested Sequence 178`
- `Nested Sequence 179`
- `Nested Sequence 182`
- `Nested Sequence 183`
- `Nested Sequence 184`
- `Nested Sequence 186`
- `Nested Sequence 187`
- `Nested Sequence 190`
- `Nested Sequence 193`
- `Nested Sequence 194`
- `Nested Sequence 195`
- `Nested Sequence 196`
- `Nested Sequence 197`
- `Nested Sequence 200`
- `Nested Sequence 201`
- `Nested Sequence 202`
- `Nested Sequence 203`
- `Nested Sequence 204`
- `Nested Sequence 205`
- `Nested Sequence 206`
- `Nested Sequence 207`
- `Nested Sequence 208`
- `Nested Sequence 210`
- `Nested Sequence 211`
- `Nested Sequence 212`
- `Nested Sequence 214`
- `Nested Sequence 215`
- `Nested Sequence 216`
- `Nested Sequence 217`
- `Nested Sequence 219`
- `Nested Sequence 220`
- `Nested Sequence 222`
- `Nested Sequence 223`
- `Nested Sequence 224`
- `Nested Sequence 225`
- `Nested Sequence 226`
- `Nested Sequence 227`
- `Nested Sequence 228`
- `Nested Sequence 229`
- `Nested Sequence 23`
- `Nested Sequence 230`
- `Nested Sequence 232`
- `Nested Sequence 233`
- `Nested Sequence 234`
- `Nested Sequence 235`
- `Nested Sequence 236`
- `Nested Sequence 237`
- `Nested Sequence 238`
- `Nested Sequence 241`
- `Nested Sequence 242`
- `Nested Sequence 243`
- `Nested Sequence 245`
- `Nested Sequence 246`
- `Nested Sequence 248`
- `Nested Sequence 249`
- `Nested Sequence 250`
- `Nested Sequence 251`
- `Nested Sequence 252`
- `Nested Sequence 253`
- `Nested Sequence 254`
- `Nested Sequence 258`
- `Nested Sequence 259`
- `Nested Sequence 26`
- `Nested Sequence 260`
- `Nested Sequence 262`
- `Nested Sequence 263`
- `Nested Sequence 264`
- `Nested Sequence 265`
- `Nested Sequence 266`
- `Nested Sequence 267`
- `Nested Sequence 268`
- `Nested Sequence 269`
- `Nested Sequence 27`
- `Nested Sequence 271`
- `Nested Sequence 272`
- `Nested Sequence 273`
- `Nested Sequence 274`
- `Nested Sequence 275`
- `Nested Sequence 276`
- `Nested Sequence 277`
- `Nested Sequence 278`
- `Nested Sequence 279`
- `Nested Sequence 28`
- `Nested Sequence 280`
- `Nested Sequence 281`
- `Nested Sequence 282`
- `Nested Sequence 283`
- `Nested Sequence 284`
- `Nested Sequence 285`
- `Nested Sequence 286`
- `Nested Sequence 287`
- `Nested Sequence 288`
- `Nested Sequence 290`
- `Nested Sequence 291`
- `Nested Sequence 292`
- `Nested Sequence 293`
- `Nested Sequence 297`
- `Nested Sequence 298`
- `Nested Sequence 299`
- `Nested Sequence 301`
- `Nested Sequence 302`
- `Nested Sequence 304`
- `Nested Sequence 31`
- `Nested Sequence 310`
- `Nested Sequence 311`
- `Nested Sequence 312`
- `Nested Sequence 313`
- `Nested Sequence 316`
- `Nested Sequence 317`
- `Nested Sequence 318`
- `Nested Sequence 32`
- `Nested Sequence 320`
- `Nested Sequence 321`
- `Nested Sequence 322`
- `Nested Sequence 323`
- `Nested Sequence 324`
- `Nested Sequence 325`
- `Nested Sequence 326`
- `Nested Sequence 327`
- `Nested Sequence 328`
- `Nested Sequence 331`
- `Nested Sequence 332`
- `Nested Sequence 334`
- `Nested Sequence 34`
- `Nested Sequence 340`
- `Nested Sequence 341`
- `Nested Sequence 342`
- `Nested Sequence 343`
- `Nested Sequence 344`
- `Nested Sequence 345`
- `Nested Sequence 346`
- `Nested Sequence 347`
- `Nested Sequence 352`
- `Nested Sequence 354`
- `Nested Sequence 361`
- `Nested Sequence 362`
- `Nested Sequence 364`
- `Nested Sequence 371`
- `Nested Sequence 372`
- `Nested Sequence 374`
- `Nested Sequence 381`
- `Nested Sequence 382`
- `Nested Sequence 384`
- `Nested Sequence 40`
- `Nested Sequence 400`
- `Nested Sequence 401`
- `Nested Sequence 402`
- `Nested Sequence 403`
- `Nested Sequence 404`
- `Nested Sequence 405`
- `Nested Sequence 406`
- `Nested Sequence 407`
- `Nested Sequence 408`
- `Nested Sequence 409`
- `Nested Sequence 41`
- `Nested Sequence 410`
- `Nested Sequence 411`
- `Nested Sequence 412`
- `Nested Sequence 413`
- `Nested Sequence 415`
- `Nested Sequence 416`
- `Nested Sequence 417`
- `Nested Sequence 418`
- `Nested Sequence 419`
- `Nested Sequence 42`
- `Nested Sequence 420`
- `Nested Sequence 421`
- `Nested Sequence 422`
- `Nested Sequence 423`
- `Nested Sequence 424`
- `Nested Sequence 425`
- `Nested Sequence 426`
- `Nested Sequence 427`
- `Nested Sequence 429`
- `Nested Sequence 43`
- `Nested Sequence 430`
- `Nested Sequence 431`
- `Nested Sequence 432`
- `Nested Sequence 433`
- `Nested Sequence 434`
- `Nested Sequence 435`
- `Nested Sequence 436`
- `Nested Sequence 437`
- `Nested Sequence 438`
- `Nested Sequence 44`
- `Nested Sequence 440`
- `Nested Sequence 441`
- `Nested Sequence 442`
- `Nested Sequence 443`
- `Nested Sequence 444`
- `Nested Sequence 445`
- `Nested Sequence 45`
- `Nested Sequence 48`
- `Nested Sequence 49`
- `Nested Sequence 50`
- `Nested Sequence 51`
- `Nested Sequence 52`
- `Nested Sequence 56`
- `Nested Sequence 57`
- `Nested Sequence 60`
- `Nested Sequence 61`
- `Nested Sequence 62`
- `Nested Sequence 64`
- `Nested Sequence 65`
- `Nested Sequence 66`
- `Nested Sequence 67`
- `Nested Sequence 68`
- `Nested Sequence 71`
- `Nested Sequence 72`
- `Nested Sequence 77`
- `Nested Sequence 78`
- `Nested Sequence 80`
- `Nested Sequence 81`
- `Nested Sequence 82`
- `Nested Sequence 86`
- `Nested Sequence 91`
- `Nested Sequence 94`
- `Pauze Gekletst en salade gegeten`

### kletsten algemeen (188)
- `142 kletsten algemeen`
- `188 kletsten algemeen`
- `BESTANDMANAGEMENT`
- `Nested Sequence 01`
- `Nested Sequence 06`
- `Nested Sequence 10`
- `Nested Sequence 101`
- `Nested Sequence 102`
- `Nested Sequence 103`
- `Nested Sequence 104`
- `Nested Sequence 105`
- `Nested Sequence 107`
- `Nested Sequence 108`
- `Nested Sequence 109`
- `Nested Sequence 110`
- `Nested Sequence 111`
- `Nested Sequence 113`
- `Nested Sequence 114`
- `Nested Sequence 115`
- `Nested Sequence 117`
- `Nested Sequence 119`
- `Nested Sequence 120`
- `Nested Sequence 121`
- `Nested Sequence 122`
- `Nested Sequence 123`
- `Nested Sequence 124`
- `Nested Sequence 127`
- `Nested Sequence 128`
- `Nested Sequence 129`
- `Nested Sequence 130`
- `Nested Sequence 131`
- `Nested Sequence 133`
- `Nested Sequence 134`
- `Nested Sequence 135`
- `Nested Sequence 138`
- `Nested Sequence 140`
- `Nested Sequence 141`
- `Nested Sequence 144`
- `Nested Sequence 145`
- `Nested Sequence 148`
- `Nested Sequence 149`
- `Nested Sequence 150`
- `Nested Sequence 151`
- `Nested Sequence 152`
- `Nested Sequence 153`
- `Nested Sequence 154`
- `Nested Sequence 155`
- `Nested Sequence 157`
- `Nested Sequence 158`
- `Nested Sequence 161`
- `Nested Sequence 162`
- `Nested Sequence 163`
- `Nested Sequence 164`
- `Nested Sequence 165`
- `Nested Sequence 166`
- `Nested Sequence 167`
- `Nested Sequence 169`
- `Nested Sequence 171`
- `Nested Sequence 173`
- `Nested Sequence 174`
- `Nested Sequence 175`
- `Nested Sequence 176`
- `Nested Sequence 177`
- `Nested Sequence 178`
- `Nested Sequence 179`
- `Nested Sequence 182`
- `Nested Sequence 183`
- `Nested Sequence 184`
- `Nested Sequence 185`
- `Nested Sequence 186`
- `Nested Sequence 187`
- `Nested Sequence 188`
- `Nested Sequence 190`
- `Nested Sequence 193`
- `Nested Sequence 195`
- `Nested Sequence 196`
- `Nested Sequence 197`
- `Nested Sequence 201`
- `Nested Sequence 208`
- `Nested Sequence 210`
- `Nested Sequence 211`
- `Nested Sequence 212`
- `Nested Sequence 214`
- `Nested Sequence 215`
- `Nested Sequence 216`
- `Nested Sequence 217`
- `Nested Sequence 219`
- `Nested Sequence 222`
- `Nested Sequence 228`
- `Nested Sequence 238`
- `Nested Sequence 241`
- `Nested Sequence 248`
- `Nested Sequence 251`
- `Nested Sequence 258`
- `Nested Sequence 268`
- `Nested Sequence 27`
- `Nested Sequence 271`
- `Nested Sequence 272`
- `Nested Sequence 277`
- `Nested Sequence 278`
- `Nested Sequence 28`
- `Nested Sequence 280`
- `Nested Sequence 281`
- `Nested Sequence 282`
- `Nested Sequence 283`
- `Nested Sequence 284`
- `Nested Sequence 285`
- `Nested Sequence 286`
- `Nested Sequence 287`
- `Nested Sequence 288`
- `Nested Sequence 291`
- `Nested Sequence 298`
- `Nested Sequence 301`
- `Nested Sequence 308`
- `Nested Sequence 31`
- `Nested Sequence 310`
- `Nested Sequence 311`
- `Nested Sequence 312`
- `Nested Sequence 313`
- `Nested Sequence 316`
- `Nested Sequence 317`
- `Nested Sequence 318`
- `Nested Sequence 321`
- `Nested Sequence 328`
- `Nested Sequence 331`
- `Nested Sequence 338`
- `Nested Sequence 341`
- `Nested Sequence 358`
- `Nested Sequence 361`
- `Nested Sequence 368`
- `Nested Sequence 371`
- `Nested Sequence 38`
- `Nested Sequence 380`
- `Nested Sequence 381`
- `Nested Sequence 382`
- `Nested Sequence 383`
- `Nested Sequence 384`
- `Nested Sequence 385`
- `Nested Sequence 386`
- `Nested Sequence 387`
- `Nested Sequence 388`
- `Nested Sequence 401`
- `Nested Sequence 408`
- `Nested Sequence 41`
- `Nested Sequence 410`
- `Nested Sequence 411`
- `Nested Sequence 412`
- `Nested Sequence 413`
- `Nested Sequence 415`
- `Nested Sequence 416`
- `Nested Sequence 417`
- `Nested Sequence 418`
- `Nested Sequence 419`
- `Nested Sequence 421`
- `Nested Sequence 431`
- `Nested Sequence 438`
- `Nested Sequence 44`
- `Nested Sequence 441`
- `Nested Sequence 444`
- `Nested Sequence 445`
- `Nested Sequence 45`
- `Nested Sequence 48`
- `Nested Sequence 50`
- `Nested Sequence 51`
- `Nested Sequence 52`
- `Nested Sequence 56`
- `Nested Sequence 57`
- `Nested Sequence 58`
- `Nested Sequence 60`
- `Nested Sequence 61`
- `Nested Sequence 62`
- `Nested Sequence 64`
- `Nested Sequence 65`
- `Nested Sequence 66`
- `Nested Sequence 67`
- `Nested Sequence 68`
- `Nested Sequence 71`
- `Nested Sequence 72`
- `Nested Sequence 77`
- `Nested Sequence 78`
- `Nested Sequence 80`
- `Nested Sequence 81`
- `Nested Sequence 82`
- `Nested Sequence 83`
- `Nested Sequence 85`
- `Nested Sequence 86`
- `Nested Sequence 88`
- `Nested Sequence 89`
- `Nested Sequence 91`
- `Nested Sequence 98`
- `Pauze Gekletst en salade gegeten`

### kletsten isa
- `("21:58", "Gekletst met isa en mees"),`
- `("22:12", "Toch nog even isa chillins"),`
- `Adjustment Layer`
- `Beetje gekletst isa en annelei`
- `Chiegelen  mees isa brecht anne`
- `editten` *(zelfde lower-case zin ×3 in bron)*
- `Editten dag`
- `Eigenlijk al even thuis`
- `Gefietst naar lidl`
- `Gegeten in park`
- `Gekookt  kletsen met isa` *(zelfde lower-case zin ×2 in bron)*
- `Geplast en chips gepakt`
- `Hue vs Sat`
- `Internetvideos doornemen mees isa brecht anne`
- `isa` *(zelfde lower-case zin ×8 in bron)*
- `Isa annelie` *(zelfde lower-case zin ×2 in bron)*
- `kletsen` *(zelfde lower-case zin ×2 in bron)*
- `Kletsen isa` *(zelfde lower-case zin ×3 in bron)*
- `Kletsen met isa` *(zelfde lower-case zin ×2 in bron)*
- `kletsten isa.mp4`
- `kletsten isamees.mp4`
- `Lader gezocht voor camera isa en gevonden`
- `Met isa gekletst en gechiegelt`
- `Met isa gekletst over dag`
- `Met isa in park gechillt gerookt en naar huis gefietst boodschap`
- `Noodles gegeten en met isa gekletst`
- `Ontbijten en met isa en mees praten`
- `Toch nog even isa chillins`
- `Vlooienmars onderzoekenen bespreken met isa` *(zelfde lower-case zin ×2 in bron)*

### kletsten isamees
- `("21:58", "Gekletst met isa en mees"),`
- `Adjustment Layer`
- `Beetje gekletst isa en annelei`
- `Editten  visualisatievideos`
- `Eten isa mees` *(zelfde lower-case zin ×2 in bron)*
- `Gekletst met isa en mees`
- `Gekletst met isa mees mees`
- `Ijsjes isa mees` *(zelfde lower-case zin ×2 in bron)*
- `isa` *(zelfde lower-case zin ×8 in bron)*
- `Kletsen isa en opruimen`
- `Kletsen isa mees`
- `Kletsen met isa en mees`
- `kletsten isamees.mp4`
- `Mees` *(zelfde lower-case zin ×4 in bron)*
- `Met isa gekletst en gechiegelt`
- `Pauze Gekletst en salade gegeten`
- `Transition Timing`

### klientje kunst bezoek
- `Liedjes luisteren`

### knippende klas
- `eindeel`
- `Embedded LUTs`
- `End` *(zelfde lower-case zin ×2 in bron)*
- `Lopende naar bus`
- `Niks?`

### knofje kijken (232)
- `"13:10\tBakfiets plan en kijken hout",`
- `("23:03", "Batterijlaadspecificaties kijken"),`
- `232 knofje kijken`
- `Batterijlaadspecificaties kijken`
- `Film kijken avind getegetn en 4 min met anelie gebeld`
- `Filmpje kijken delerium dacht ik met annelie tot annelie het te eng vond` *(zelfde lower-case zin ×2 in bron)*
- `Knfoje gekeken` *(zelfde lower-case zin ×2 in bron)*

### knuffelen (118)
- `118 knuffelen`
- `90 Annelie knuffelen`
- `Annelie kletsen en knuffelen` *(zelfde lower-case zin ×2 in bron)*
- `Knuffelen` *(zelfde lower-case zin ×7 in bron)*
- `Knuffelen in bed` *(zelfde lower-case zin ×4 in bron)*
- `Met annelie knuffelen`
- `Samen met annelie in bed knuffelen en kletsen`
- `Zalf knuffelen` *(zelfde lower-case zin ×2 in bron)*

### koffie drinken
- `54 koffie drinken`
- `croiosant en koffie]`
- `Dag edit isa koffie drinken` *(zelfde lower-case zin ×2 in bron)*
- `Dag edit koffie drinken` *(zelfde lower-case zin ×2 in bron)*
- `drinkenniverheid`
- `Isa koffie drinken` *(zelfde lower-case zin ×3 in bron)*
- `Isa mees koffie drinken` *(zelfde lower-case zin ×2 in bron)*
- `Koffie drinken` *(zelfde lower-case zin ×2 in bron)*
- `Koffie drinken isa` *(zelfde lower-case zin ×4 in bron)*
- `koffie drinken.mp4`
- `Koffie gedronken edit setup` *(zelfde lower-case zin ×2 in bron)*
- `Koffie gezet nu koffie drinken` *(zelfde lower-case zin ×2 in bron)*
- `Koffie maken` *(zelfde lower-case zin ×4 in bron)*

### koffie drinken (54)
- `croiosant en koffie]`
- `Koffie gedronken edit setup` *(zelfde lower-case zin ×2 in bron)*

### koffie maken (18)
- `18 koffie maken`
- `Broodje maken filmend` *(zelfde lower-case zin ×2 in bron)*
- `croiosant en koffie]`
- `Koffie maken` *(zelfde lower-case zin ×4 in bron)*
- `Koffietijd net aangekleed`
- `Ontbijt maken liftmoment annelie` *(zelfde lower-case zin ×2 in bron)*

### koffie zetten
- `# Toon de resultaten`
- `croiosant en koffie]`
- `editten` *(zelfde lower-case zin ×3 in bron)*
- `Koffie gezet filmend` *(zelfde lower-case zin ×2 in bron)*
- `Koffie zetten en drinken met annelie`
- `koffie zetten.mp4`
- `Koffietijd net aangekleed`
- `Vignette`

### konijnspel bij mees
- `Annelie mees` *(zelfde lower-case zin ×3 in bron)*
- `Bij de nijverheid maar daarvoor dus nmog even shotje bij warmoes hallo zeggen tegen mees met yannick`
- `for regel in regels:`
- `Ijsjes isa mees` *(zelfde lower-case zin ×2 in bron)*
- `Mees` *(zelfde lower-case zin ×4 in bron)*
- `Nu weer bij mees thuis`
- `Ontbijt en kkoffie`
- `Vertrekken bij mees en een spiegel vinden`

### koop online algemeen kopen (71)
- `71 koop online algemeen kopen`

### koyakatski
- `Gekookt` *(zelfde lower-case zin ×2 in bron)*
- `koyakatski.mp4`

### kringloop (21)
- `21 kringloop`
- `Klaar met Kringloop met yannick voor zijn nieuwe kamer`
- `kringkloop[yannick`
- `Kringloop en lidl`

### Kuboverslag Meeting (89)
- `89 Kuboverslag Meeting`
- `Kubo les deel 1`
- `Overlays Enabled`

### lampjes uit (147)
- `147 lampjes uit`
- `Deur uit  gaande. Nog kofie gemaakt`
- `Klaarmaken om de deur uit te gaan en de deur uit`
- `Spiegel uit het frame gehaald en was opgehangen twee keer kant a djiggy dje geluoisyterd`
- `Spulletjes gep[akt en lampjes uit gedaan`

### laptop afsluiten (182)
- `182 laptop afsluiten,`
- `Laptop afgesloten`

### laptopzaken ongedefinieerd (196)
- `196 laptopzaken ongedefinieerd`
- `Laptop zaken ongedifineerd?`

### lenzen in
- `("11:26", "Nu lenzen in en opstaan"),`
- `Aangekleed en l;enzen in`
- `bezigheid`
- `Blend With Original`
- `Cr en lenzen in`
- `Ease In`
- `Gegeten in park`
- `Half meekijken en lenzen gevisaliseert`
- `if len(delen) < 2:`
- `Kapsalon en pil`
- `Klaargaan zitten typen`
- `Lenzen in`
- `Lenzen in spulle pakken en glijmiddel bijgvuld`
- `lenzen in.mp4`
- `Lopende naar bus`
- `Nu lenzen in en opstaan`
- `Peopen en cr`
- `Sequence Width`
- `Tandjes poetsen en lenzen en kleertjes uit gewoon bedje ritueel`

### les installeren (194)
- `194 les installeren`
- `Eind les 2`
- `Gefietst  naar les`
- `Instaleren les 2`
- `Kubo les deel 1`
- `les` *(zelfde lower-case zin ×7 in bron)*
- `Les manne klaar`
- `Lesuitles klaar inslaapgevallen tijdens de les`
- `Liedjes luisteren`
- `Nested Sequence 01`
- `Nested Sequence 10`
- `Nested Sequence 101`
- `Nested Sequence 103`
- `Nested Sequence 104`
- `Nested Sequence 107`
- `Nested Sequence 109`
- `Nested Sequence 110`
- `Nested Sequence 111`
- `Nested Sequence 113`
- `Nested Sequence 114`
- `Nested Sequence 117`
- `Nested Sequence 119`
- `Nested Sequence 124`
- `Nested Sequence 129`
- `Nested Sequence 130`
- `Nested Sequence 131`
- `Nested Sequence 133`
- `Nested Sequence 134`
- `Nested Sequence 139`
- `Nested Sequence 140`
- `Nested Sequence 141`
- `Nested Sequence 144`
- `Nested Sequence 145`
- `Nested Sequence 148`
- `Nested Sequence 149`
- `Nested Sequence 154`
- `Nested Sequence 161`
- `Nested Sequence 163`
- `Nested Sequence 164`
- `Nested Sequence 166`
- `Nested Sequence 167`
- `Nested Sequence 169`
- `Nested Sequence 171`
- `Nested Sequence 173`
- `Nested Sequence 174`
- `Nested Sequence 176`
- `Nested Sequence 177`
- `Nested Sequence 179`
- `Nested Sequence 184`
- `Nested Sequence 190`
- `Nested Sequence 193`
- `Nested Sequence 194`
- `Nested Sequence 195`
- `Nested Sequence 196`
- `Nested Sequence 197`
- `Nested Sequence 201`
- `Nested Sequence 204`
- `Nested Sequence 210`
- `Nested Sequence 211`
- `Nested Sequence 214`
- `Nested Sequence 216`
- `Nested Sequence 217`
- `Nested Sequence 219`
- `Nested Sequence 224`
- `Nested Sequence 229`
- `Nested Sequence 234`
- `Nested Sequence 241`
- `Nested Sequence 243`
- `Nested Sequence 246`
- `Nested Sequence 248`
- `Nested Sequence 249`
- `Nested Sequence 254`
- `Nested Sequence 259`
- `Nested Sequence 264`
- `Nested Sequence 269`
- `Nested Sequence 271`
- `Nested Sequence 274`
- `Nested Sequence 279`
- `Nested Sequence 281`
- `Nested Sequence 284`
- `Nested Sequence 290`
- `Nested Sequence 291`
- `Nested Sequence 292`
- `Nested Sequence 293`
- `Nested Sequence 298`
- `Nested Sequence 299`
- `Nested Sequence 301`
- `Nested Sequence 304`
- `Nested Sequence 31`
- `Nested Sequence 310`
- `Nested Sequence 311`
- `Nested Sequence 313`
- `Nested Sequence 316`
- `Nested Sequence 317`
- `Nested Sequence 321`
- `Nested Sequence 324`
- `Nested Sequence 331`
- `Nested Sequence 334`
- `Nested Sequence 34`
- `Nested Sequence 340`
- `Nested Sequence 341`
- `Nested Sequence 343`
- `Nested Sequence 344`
- `Nested Sequence 345`
- `Nested Sequence 346`
- `Nested Sequence 347`
- `Nested Sequence 354`
- `Nested Sequence 361`
- `Nested Sequence 364`
- `Nested Sequence 371`
- `Nested Sequence 374`
- `Nested Sequence 381`
- `Nested Sequence 384`
- `Nested Sequence 394`
- `Nested Sequence 40`
- `Nested Sequence 400`
- `Nested Sequence 401`
- `Nested Sequence 403`
- `Nested Sequence 404`
- `Nested Sequence 405`
- `Nested Sequence 406`
- `Nested Sequence 407`
- `Nested Sequence 408`
- `Nested Sequence 409`
- `Nested Sequence 41`
- `Nested Sequence 410`
- `Nested Sequence 411`
- `Nested Sequence 413`
- `Nested Sequence 416`
- `Nested Sequence 417`
- `Nested Sequence 419`
- `Nested Sequence 43`
- `Nested Sequence 430`
- `Nested Sequence 431`
- `Nested Sequence 433`
- `Nested Sequence 434`
- `Nested Sequence 435`
- `Nested Sequence 436`
- `Nested Sequence 437`
- `Nested Sequence 438`
- `Nested Sequence 44`
- `Nested Sequence 440`
- `Nested Sequence 441`
- `Nested Sequence 443`
- `Nested Sequence 444`
- `Nested Sequence 445`
- `Nested Sequence 45`
- `Nested Sequence 48`
- `Nested Sequence 49`
- `Nested Sequence 51`
- `Nested Sequence 59`
- `Nested Sequence 61`
- `Nested Sequence 64`
- `Nested Sequence 69`
- `Nested Sequence 71`
- `Nested Sequence 79`
- `Nested Sequence 81`
- `Nested Sequence 89`
- `Nested Sequence 90`
- `Nested Sequence 91`
- `Nested Sequence 93`
- `Nested Sequence 94`
- `Nested Sequence 96`
- `Nested Sequence 98`
- `Nested Sequence 99`

### les volgen (41)
- `41 les volgen`
- `Eind les 2`
- `Gefietst  naar les`
- `Instaleren les 2`
- `Kubo les deel 1`
- `les` *(zelfde lower-case zin ×7 in bron)*
- `Les manne klaar`
- `Lesuitles klaar inslaapgevallen tijdens de les`
- `Nested Sequence 241`
- `Nested Sequence 341`
- `Nested Sequence 401`
- `Nested Sequence 41`
- `Nested Sequence 410`
- `Nested Sequence 411`
- `Nested Sequence 413`
- `Nested Sequence 415`
- `Nested Sequence 416`
- `Nested Sequence 417`
- `Nested Sequence 419`
- `Nested Sequence 431`
- `Nested Sequence 441`

### lesinhoud bekijken (181)
- `181 lesinhoud bekijken`
- `les` *(zelfde lower-case zin ×7 in bron)*
- `Lesinhoud bekijken en mail sturen`
- `Nested Sequence 101`
- `Nested Sequence 110`
- `Nested Sequence 111`
- `Nested Sequence 113`
- `Nested Sequence 115`
- `Nested Sequence 117`
- `Nested Sequence 119`
- `Nested Sequence 131`
- `Nested Sequence 151`
- `Nested Sequence 161`
- `Nested Sequence 171`
- `Nested Sequence 211`
- `Nested Sequence 281`
- `Nested Sequence 311`
- `Nested Sequence 381`
- `Nested Sequence 411`
- `Nested Sequence 81`

### letterplaksculptuur
- *(geen duidelijke match in deze ruwe data; kies of verzin 1–2 korte triggers om te goedkeuren)*

### lezen
- `("13:24", "Autorit lezen"),`
- `Appjes lezen`
- `Autorit lezen`
- `bezigheid`
- `Boekje gelezen`
- `editten` *(zelfde lower-case zin ×3 in bron)*
- `Gedichten teruggelezen`
- `gelezen` *(zelfde lower-case zin ×3 in bron)*
- `Ineens yt`
- `kletsen` *(zelfde lower-case zin ×2 in bron)*
- `Lader zoeken`
- `Left`
- `Level`
- `lezen` *(zelfde lower-case zin ×2 in bron)*
- `Lezen in de trein`
- `Lezen in gepoept gegeten heel veel muziek geluisterd plantjes water gegeven`
- `lezen.mp4`
- `Pilletje?`
- `Tekst gelezen en beeld gemaakt emt ogen oogopenhoud workout`
- `Tekst van yannick gelezen`
- `Treinreis cr  en lezen`
- `Visialisaties lezen en plaat`

### liggen in bed (109)
- `109 liggen in bed`
- `135 Naar bed gaan in bed gaan liggen met uitkleden`
- `Bed liggen`
- `Bed opgemaakt en genikst`
- `Bed verschoont geplast tandenpoetst`
- `eind_min += 1440`
- `In bed gaan liggen` *(zelfde lower-case zin ×2 in bron)*
- `In bed gaan liggen weer` *(zelfde lower-case zin ×2 in bron)*
- `In bed net wakker liggen`
- `In bed. Dus naar bed gegaan`
- `liggen`
- `Liggen op bed` *(zelfde lower-case zin ×2 in bron)*
- `Naar bed tanden gepoetst gekletst met mees en annelie`
- `Tanden gepoetst pil gegeven gaan liggen in bed water gevuld banaan gepakt` *(zelfde lower-case zin ×2 in bron)*

### lijstjes zoeken met isa
- `("21:58", "Gekletst met isa en mees"),`
- `Harde schijf zoeken en vinden`
- `isa` *(zelfde lower-case zin ×8 in bron)*
- `Loopjer naar fietrs`
- `Met isa gekletst en gechiegelt`
- `Met isa gekletst over dag`
- `Met isa in park gechillt gerookt en naar huis gefietst boodschap`
- `Noodles gegeten en met isa gekletst`
- `Ontbijten en met isa en mees praten`
- `Slakinformatieleermoment met sara`
- `Soep en bestanden`
- `Tandjes poetsen lensjes en nu slaapje`
- `Vertrek met auto`
- `Vlooienmars onderzoekenen bespreken met isa` *(zelfde lower-case zin ×2 in bron)*

### Limopauze (213)
- `213 Limopauze`
- `Limopauze  kletsen met isa` *(zelfde lower-case zin ×2 in bron)*
- `pauze` *(zelfde lower-case zin ×2 in bron)*

### lopen5
- `77 thuis heen en weer lopen`
- `eenwieler aanemen en boor naar auto lopen en Op het moment onderweg in de auto al even`
- `Eten en lopen`
- `Geplast en lopen`
- `lopen` *(zelfde lower-case zin ×9 in bron)*
- `Lopen  kletsen met isa` *(zelfde lower-case zin ×3 in bron)*
- `Lopen en kletsen sara` *(zelfde lower-case zin ×2 in bron)*
- `Lopen naar bus en busrit`
- `Lopen naar bushokje`
- `Lopen naar feest`
- `Lopen papa mama` *(zelfde lower-case zin ×3 in bron)*
- `Lopen verfilmen`
- `Lopen wachten annelie` *(zelfde lower-case zin ×2 in bron)*
- `lopen5.mp4`
- `mees expo lopen eten bestellen kletsen met isa en mees`
- `Rondjes lopen in het huis en magazine moment`
- `Typen?` *(zelfde lower-case zin ×2 in bron)*

### lover in a dangherous space time
- `for row in resultaten_aangepast:`

### luisterboek luisteren (260)
- `260 luisterboek luisteren`
- `Liedjes luisteren`
- `Narnia luisteren` *(zelfde lower-case zin ×2 in bron)*
- `Nested Sequence 260`
- `Nested Sequence 60`

### luisterboek uitzoeken (259)
- `259 luisterboek uitzoeken`
- `Luisterboek uitzoeken` *(zelfde lower-case zin ×2 in bron)*
- `Nested Sequence 259`

### luisteren naar pluk (123)
- `Fiets naar park`
- `Fitesemn naar huis`
- `Gefietst naar lidl`
- `Lopende naar bus`

### lul schoonmaken (24)
- `24 lul schoonmaken`
- `HSL Secondary`
- `Lul schoon` *(zelfde lower-case zin ×6 in bron)*
- `Lul schoongemaakt` *(zelfde lower-case zin ×2 in bron)*
- `Lul schoonmaken` *(zelfde lower-case zin ×2 in bron)*
- `lulschoon en pannane`
- `Pagga en lul schoon` *(zelfde lower-case zin ×2 in bron)*
- `Pagga lul schoon` *(zelfde lower-case zin ×2 in bron)*

### mailen (165)
- `165 mailen`
- `Mail` *(zelfde lower-case zin ×7 in bron)*
- `Mailen gestuurd en de mail bekeken`
- `Mailtje`

### mama bellen (253)
- `2 uur lang wekker negeren en doorsnoozen en annelie bellen`
- `253 mama bellen`
- `Annelie bellen28.mp4`
- `Feest mama 30 seconden gefilmd dus kweeni over filmend` *(zelfde lower-case zin ×2 in bron)*
- `Mama bellen` *(zelfde lower-case zin ×2 in bron)*

### Marco lunch met ISA (139)
- `("21:58", "Gekletst met isa en mees"),`
- `139 Marco lunch met ISA`
- `Geluched met marco en isa op balkon kamer opruimen`
- `isa` *(zelfde lower-case zin ×8 in bron)*
- `Marco isa lunch`
- `Marco isa ontbijt met koffie` *(zelfde lower-case zin ×2 in bron)*
- `Met isa gekletst en gechiegelt`
- `Met isa gekletst over dag`
- `Met isa in park gechillt gerookt en naar huis gefietst boodschap`
- `Noodles gegeten en met isa gekletst`
- `Ontbijten en met isa en mees praten`
- `Vlooienmars onderzoekenen bespreken met isa` *(zelfde lower-case zin ×2 in bron)*

### Mario sessie (53)
- `53 Mario sessie`
- `Eind mario sessie`
- `Geinstaleerd voor de edit sessie`
- `Naar dbs gefiets`

### mark codeer sessie
- `Bankkussens weer er in gedaan` *(zelfde lower-case zin ×2 in bron)*
- `RGB Curves`
- `Roundness`

### Marktplaats (70)
- *(geen duidelijke match in deze ruwe data; kies of verzin 1–2 korte triggers om te goedkeuren)*

### masturberen
- `aanrechtstraktrel` *(zelfde lower-case zin ×2 in bron)*
- `Adjustments`
- `Exposure`
- `Gemastrubeert`
- `Mastrubeer`
- `masturbazi`
- `masturbeer`
- `masturberen.mp4`
- `Meesthuis weer`
- `Source B Layer`
- `Temperature`

### matty supreme
- `MARTY supreme gekeken en even geplast`
- `matty supreme.mp4`
- `SemanticAutoTone Progress`
- `Short story geschreven`
- `Supermarkt en supermarkt beeld`
- `Temperature`
- `Typ setup` *(zelfde lower-case zin ×2 in bron)*
- `Type`

### medicatie aanvragen (254)
- `254 medicatie aanvragen`
- `Medicatie aangevraagt en telefoon weer aangezet`

### medicatieaanvraag (129)
- `129 medicatieaanvraag`
- `Medicatie aangevraagt en telefoon weer aangezet`

### mees en Annelie kletsen (133)
- `133 mees en Annelie kletsen`
- `3 broodje gegeten en mees annelie gekletst`
- `Annelie` *(zelfde lower-case zin ×8 in bron)*
- `Annelie gekieteld`
- `kletsen` *(zelfde lower-case zin ×2 in bron)*
- `Mees` *(zelfde lower-case zin ×4 in bron)*
- `Mees en annelie` *(zelfde lower-case zin ×2 in bron)*
- `Met annelie gekletst`
- `Naar bed tanden gepoetst gekletst met mees en annelie`
- `Ontbeten en aangekleed`
- `Tandengepoetst gepoept gekletst met annelie en mees.`

### Mees Expo (203)
- `"19:37\tOranje boodschap met kapitien mees",`
- `("21:58", "Gekletst met isa en mees"),`
- `203. Mees Expo`
- `3 broodje gegeten en mees annelie gekletst`
- `Bij de nijverheid maar daarvoor dus nmog even shotje bij warmoes hallo zeggen tegen mees met yannick`
- `Chiegelen  mees isa brecht anne`
- `Geklets met mees en spullen ingepakt`
- `Gekletst met mees over hoe berlijn was`
- `Internetvideos doornemen mees isa brecht anne`
- `Langs schoenmaken gegaan nu onderweg naar mees huis`
- `Mees` *(zelfde lower-case zin ×4 in bron)*
- `mees expo lopen eten bestellen kletsen met isa en mees`
- `Naar bed tanden gepoetst gekletst met mees en annelie`
- `Nested Sequence 203`
- `Nu weer bij mees thuis`
- `Ontbijten en met isa en mees praten`
- `Oranje boodschap met kapitien mees`
- `Papiertje gezocht en pakketje opnieuw aangevraagt mees helpen met ske-`
- `Tandengepoetst gepoept gekletst met annelie en mees.`
- `Vertrekken bij mees en een spiegel vinden`

### mees fiets losmaken (75)
- `75 mees fiets losmaken`
- `Aangekleed mees fiets los maken`
- `Mees` *(zelfde lower-case zin ×4 in bron)*

### meeting (95)
- `89 Kuboverslag Meeting`
- `95 meeting`
- `Einde meeting`
- `Kubo meeting`
- `Meeting kubo` *(zelfde lower-case zin ×2 in bron)*

### melk drinken (44)
- `44 melk drinken`
- `Broodje gegeten melk gedronken`
- `eind_min += 1440`

### met Annelie en ISA (51)
- `("10:15", "Met annelie mee half door snoozen en annelie zieli vinden tot annelie vetrok"),`
- `("21:58", "Gekletst met isa en mees"),`
- `51 met Annelie en ISA`
- `Ab (annelie bellen)`
- `Annelie` *(zelfde lower-case zin ×8 in bron)*
- `Annelie en isa` *(zelfde lower-case zin ×2 in bron)*
- `Annelie mees isa` *(zelfde lower-case zin ×2 in bron)*
- `Broodje gemaakt en ontbeten met annelie`
- `Filmpje kijken delerium dacht ik met annelie tot annelie het te eng vond` *(zelfde lower-case zin ×2 in bron)*
- `Gebeld over school en met annelie geknuffelt`
- `Gefietst en korte klets met Annelie`
- `Gefietst naar lidl en bvoodschap`
- `Geschreven met annelie gebeld gepoept en tanden gepoetst`
- `isa` *(zelfde lower-case zin ×8 in bron)*
- `Isa annelie` *(zelfde lower-case zin ×2 in bron)*
- `Jointje met annelie en isa daarna hut gebouwt`
- `Met annelie gebeld`
- `Met annelie gekletst`
- `Met annelie liedjes gelusierd`
- `Met annelie mee half door snoozen en annelie zieli vinden tot annelie vetrok`
- `Met isa gekletst en gechiegelt`
- `Met isa gekletst over dag`
- `Met isa in park gechillt gerookt en naar huis gefietst boodschap`
- `Naar bed tanden gepoetst gekletst met mees en annelie`
- `Naar huisgelopen en broodje gemaakt en annelie gebveld heel even met de vraag of broodje lekker was`
- `Noodles gegeten en met isa gekletst`
- `Ontbijten en met isa en mees praten`
- `Riggel bar plezier met salem yannick isa en annelie`
- `Spullen gepakt liedjes geluisterd met annelie`
- `Tandengepoetst gepoept gekletst met annelie en mees.`
- `Tosti gegegeten nog geprobeerd te ontsnappen annelie opgehaald met yannick ontsnapt aan de deep state`
- `Vlooienmars onderzoekenen bespreken met isa` *(zelfde lower-case zin ×2 in bron)*
- `Wakker annelie wekker`
- `Wiien maar welk spel? Sowieso isa maar ook Met annelie?` *(zelfde lower-case zin ×2 in bron)*

### met isa en salem
- `("21:58", "Gekletst met isa en mees"),`
- `159 richel bingo bar pret met Annelies Salem, Yannick ISA.`
- `Beetje gekletst isa en annelei`
- `Epstein files en rechtssysteem mevrouw`
- `Gekookt en dat gefilmt`
- `Gewiit  en even Gesnacked`
- `Horizontal Scale`
- `Hue (vs Hue) Selector`
- `Hue (vs Sat) Selector`
- `Hue vs Sat`
- `isa` *(zelfde lower-case zin ×8 in bron)*
- `Isa annelie` *(zelfde lower-case zin ×2 in bron)*
- `Luma (vs Sat) Selector`
- `Media Embedded LUT type`
- `Mees en annelie` *(zelfde lower-case zin ×2 in bron)*
- `Meesthuis weer`
- `met isa en salem.mp4`
- `Met isa gekletst en gechiegelt`
- `Met isa gekletst over dag`
- `Met isa in park gechillt gerookt en naar huis gefietst boodschap`
- `Met yannick in park gekletst`
- `Naar huis en thuiskomen`
- `Noodles gegeten en met isa gekletst`
- `Ontbijten en met isa en mees praten`
- `Overlays Enabled`
- `Pagga visalisatie`
- `Riggel bar plezier met salem yannick isa en annelie`
- `Sat (vs Sat) Selector`
- `Sat vs Sat`
- `Soep en bestanden`
- `Vlooienmars onderzoekenen bespreken met isa` *(zelfde lower-case zin ×2 in bron)*

### met Sarah kletsen (141)
- `141met Sarah kletsen,`
- `kletsen` *(zelfde lower-case zin ×2 in bron)*
- `Met isa gekletst en gechiegelt`
- `Met isa gekletst over dag`
- `Nested Sequence 01`
- `Nested Sequence 101`
- `Nested Sequence 104`
- `Nested Sequence 110`
- `Nested Sequence 111`
- `Nested Sequence 113`
- `Nested Sequence 114`
- `Nested Sequence 115`
- `Nested Sequence 117`
- `Nested Sequence 119`
- `Nested Sequence 121`
- `Nested Sequence 124`
- `Nested Sequence 131`
- `Nested Sequence 134`
- `Nested Sequence 140`
- `Nested Sequence 141`
- `Nested Sequence 144`
- `Nested Sequence 145`
- `Nested Sequence 148`
- `Nested Sequence 149`
- `Nested Sequence 151`
- `Nested Sequence 154`
- `Nested Sequence 161`
- `Nested Sequence 164`
- `Nested Sequence 171`
- `Nested Sequence 174`
- `Nested Sequence 184`
- `Nested Sequence 211`
- `Nested Sequence 214`
- `Nested Sequence 241`
- `Nested Sequence 271`
- `Nested Sequence 281`
- `Nested Sequence 311`
- `Nested Sequence 341`
- `Nested Sequence 41`
- `Nested Sequence 410`
- `Nested Sequence 411`
- `Nested Sequence 412`
- `Nested Sequence 413`
- `Nested Sequence 415`
- `Nested Sequence 416`
- `Nested Sequence 417`
- `Nested Sequence 418`
- `Nested Sequence 419`
- `Nested Sequence 44`
- `Nested Sequence 441`
- `Nested Sequence 444`
- `Nested Sequence 445`
- `Nested Sequence 45`
- `Nested Sequence 48`
- `Nested Sequence 51`
- `Nested Sequence 61`
- `Nested Sequence 64`
- `Nested Sequence 71`
- `Nested Sequence 81`

### metro
- `Controls`
- `Left`
- `metro`
- `metro.mp4`
- `Naar yannicks huis spullen pakken en weer naar metro`
- `Samen met annelie in metro`
- `Set color`
- `Temperature`

### mezelf buitengesloten (69)
- `69 mezelf buitengesloten`
- `def bereken_dubbele_activiteiten(resultaten):`
- `Gepoept en buiten plek gevonden`
- `Mijzelf buitengesloten`

### minipool annelie (226)
- `("0:13", "Annelie gebeld"),`
- `("10:15", "Met annelie mee half door snoozen en annelie zieli vinden tot annelie vetrok"),`
- `("9:45", "Wakker annelie wekker"),`
- `2 uur lang wekker negeren en doorsnoozen en annelie bellen`
- `226 minipool annelie`
- `3 broodje gegeten en mees annelie gekletst`
- `Aangekleed annelie` *(zelfde lower-case zin ×2 in bron)*
- `Aangekomen bij annelie`
- `Al een tijd bij annelie thuixs en de tijd niet goed bijgehouden`
- `Annelie` *(zelfde lower-case zin ×8 in bron)*
- `Annelie bellen28.mp4`
- `Annelie die vertrekt`
- `Annelie gebeld`
- `Annelie gekieteld`
- `Annelie Tanden gepoetst video teruggeken geheel` *(zelfde lower-case zin ×2 in bron)*
- `Broodje gemaakt en ontbeten met annelie`
- `Bus annelie` *(zelfde lower-case zin ×3 in bron)*
- `Doei kusjes annelie`
- `Filmpje kijken delerium dacht ik met annelie tot annelie het te eng vond` *(zelfde lower-case zin ×2 in bron)*
- `Gebeld over school en met annelie geknuffelt`
- `Gefietst en korte klets met Annelie`
- `Geschreven met annelie gebeld gepoept en tanden gepoetst`
- `Isa annelie` *(zelfde lower-case zin ×2 in bron)*
- `Met annelie liedjes gelusierd`
- `Met annelie mee half door snoozen en annelie zieli vinden tot annelie vetrok`
- `Naar bed tanden gepoetst gekletst met mees en annelie`
- `Naar huisgelopen en broodje gemaakt en annelie gebveld heel even met de vraag of broodje lekker was`
- `Ontbijt maken liftmoment annelie` *(zelfde lower-case zin ×2 in bron)*
- `Spullen gepakt liedjes geluisterd met annelie`
- `Tandengepoetst gepoept gekletst met annelie en mees.`
- `Tosti gegegeten nog geprobeerd te ontsnappen annelie opgehaald met yannick ontsnapt aan de deep state`
- `Tourtje annelie zangschool`
- `Wakker annelie wekker`

### minipool isa
- `("21:58", "Gekletst met isa en mees"),`
- `("22:12", "Toch nog even isa chillins"),`
- `Beetje gekletst isa en annelei`
- `Chiegelen  mees isa brecht anne`
- `Horizontal Scale`
- `Internetvideos doornemen mees isa brecht anne`
- `isa` *(zelfde lower-case zin ×8 in bron)*
- `Isa annelie` *(zelfde lower-case zin ×2 in bron)*
- `Lader gezocht voor camera isa en gevonden`
- `Met isa gekletst en gechiegelt`
- `Met isa gekletst over dag`
- `Met isa in park gechillt gerookt en naar huis gefietst boodschap`
- `Midpoint`
- `minipool isa.mp4`
- `Noodles gegeten en met isa gekletst`
- `Ontbijten en met isa en mees praten`
- `Toch nog even isa chillins`
- `Vlooienmars onderzoekenen bespreken met isa` *(zelfde lower-case zin ×2 in bron)*
- `Winnen mini pool` *(zelfde lower-case zin ×3 in bron)*

### mooi doen (78)
- `78 mooi doen`
- `Rondlopen mooi doen spullen verzamelen huis uit`

### museum stedelijk fotomanna
- `# Output tabel kolommen`

### Museum voorLinden (82)
- `("11:55", "Klaargemaakt vetrek naar museum"),`
- `("15:53", "Museum voorlinden bekeken."),`
- `82 Museum voorLinden`
- `Klaargemaakt vetrek naar museum`
- `Museum voorlinden bekeken.`

### muziek luisteren (26)
- `26 muziek luisteren`
- `Autorit muziek luisteren papa mama` *(zelfde lower-case zin ×2 in bron)*
- `Doelozer opgeruimd tot verveling aan toe en dan vooral muziek luisteren`
- `Gelegen en muziek`
- `Liedjes luisteren`
- `Narnia luisteren` *(zelfde lower-case zin ×2 in bron)*
- `Nested Sequence 206`
- `Nested Sequence 216`
- `Nested Sequence 226`
- `Nested Sequence 236`
- `Nested Sequence 246`
- `Nested Sequence 260`
- `Nested Sequence 262`
- `Nested Sequence 263`
- `Nested Sequence 264`
- `Nested Sequence 265`
- `Nested Sequence 266`
- `Nested Sequence 267`
- `Nested Sequence 268`
- `Nested Sequence 269`
- `Nested Sequence 276`
- `Nested Sequence 286`
- `Nested Sequence 326`

### naald vervangen (100)
- `100 naald vervangen`
- `Naald en element vervanging uitgezocht`
- `Naald vervangen hout op school en autorit heen`
- `Naar bus gegeaan gelopen`
- `Nested Sequence 10`
- `Nested Sequence 101`
- `Nested Sequence 103`
- `Nested Sequence 107`
- `Nested Sequence 109`
- `Nested Sequence 110`
- `Nested Sequence 130`
- `Nested Sequence 200`
- `Nested Sequence 210`
- `Nested Sequence 300`
- `Nested Sequence 310`
- `Nested Sequence 400`
- `Nested Sequence 410`

### Naaldvervanging poging (96)
- `96 Naaldvervanging poging`
- `Naald en element vervanging uitgezocht`
- `Naald vervang poging`

### Naar bed gaan in bed gaan liggen met uitkleden (135)
- `135 Naar bed gaan in bed gaan liggen met uitkleden`
- `Laat S de schaal zijn die je in Premiere moet invullen`
- `liggen`
- `Naar bed tanden gepoetst gekletst met mees en annelie`
- `Naar bus gegeaan gelopen`

### nagels knippen
- `219 nagels knippen`
- `else:`
- `Nagelknippen` *(zelfde lower-case zin ×2 in bron)*
- `Nagels knippen filmend` *(zelfde lower-case zin ×2 in bron)*

### nagels knippen (219)
- `Nested Sequence 109`
- `Nested Sequence 119`
- `Nested Sequence 169`
- `Nested Sequence 179`
- `Nested Sequence 190`
- `Nested Sequence 195`
- `Nested Sequence 196`
- `Nested Sequence 201`
- `Nested Sequence 210`
- `Nested Sequence 211`
- `Nested Sequence 215`
- `Nested Sequence 216`
- `Nested Sequence 217`
- `Nested Sequence 219`
- `Nested Sequence 229`
- `Nested Sequence 241`
- `Nested Sequence 249`
- `Nested Sequence 251`
- `Nested Sequence 259`
- `Nested Sequence 269`
- `Nested Sequence 271`
- `Nested Sequence 279`
- `Nested Sequence 281`
- `Nested Sequence 290`
- `Nested Sequence 291`
- `Nested Sequence 292`
- `Nested Sequence 293`
- `Nested Sequence 298`
- `Nested Sequence 299`
- `Nested Sequence 321`
- `Nested Sequence 419`

### new girl kijken (256)
- `256 new girl kijken`
- `Eten  New girl kijken` *(zelfde lower-case zin ×2 in bron)*
- `New girl kijken` *(zelfde lower-case zin ×2 in bron)*

### noodles eten (189)
- `189 noodles eten`
- `Kubo les deel 1`
- `les` *(zelfde lower-case zin ×7 in bron)*
- `Narnia en noodles eten en maken` *(zelfde lower-case zin ×2 in bron)*
- `Nested Sequence 01`
- `Nested Sequence 108`
- `Nested Sequence 109`
- `Nested Sequence 119`
- `Nested Sequence 128`
- `Nested Sequence 129`
- `Nested Sequence 138`
- `Nested Sequence 139`
- `Nested Sequence 148`
- `Nested Sequence 149`
- `Nested Sequence 169`
- `Nested Sequence 178`
- `Nested Sequence 179`
- `Nested Sequence 182`
- `Nested Sequence 183`
- `Nested Sequence 184`
- `Nested Sequence 186`
- `Nested Sequence 187`
- `Nested Sequence 190`
- `Nested Sequence 193`
- `Nested Sequence 195`
- `Nested Sequence 196`
- `Nested Sequence 197`
- `Nested Sequence 219`
- `Nested Sequence 228`
- `Nested Sequence 271`
- `Nested Sequence 278`
- `Nested Sequence 28`
- `Nested Sequence 281`
- `Nested Sequence 282`
- `Nested Sequence 287`
- `Nested Sequence 318`
- `Nested Sequence 389`
- `Nested Sequence 41`
- `Nested Sequence 418`
- `Nested Sequence 419`
- `Nested Sequence 441`
- `Nested Sequence 48`
- `Nested Sequence 51`
- `Nested Sequence 61`
- `Nested Sequence 68`
- `Nested Sequence 71`
- `Nested Sequence 78`
- `Nested Sequence 80`
- `Nested Sequence 81`
- `Nested Sequence 82`
- `Nested Sequence 86`
- `Nested Sequence 89`
- `Noodles chappen en filmen ervan`
- `Noodles gegeten en met isa gekletst`

### o brother where art thou
- `Color Wheels &amp; Match`
- `O brother were art thou gekeken en met isa gechiegelt`
- `o brother where art thou.mp4`

### office space
- `Color Space`
- `Horizontal Scale`
- `Office space uitgekeken`
- `office space.mp4`
- `Source B Layer`

### om mij heen kijken (179)
- `179 om mij heen kijken`
- `Ontbijt en kkoffie`

### omkleden (155)
- `155 omkleden`
- `Nested Sequence 155`
- `Omkleden als in trui aan` *(zelfde lower-case zin ×2 in bron)*
- `Omkleden en banden oppompen`
- `Omkleden en Nog een poging scheer apparaat`
- `Spullen pakken omkleden`

### Onderzoek (125)
- `125 Onderzoek`
- `49 onderzoek batterij leeg gaan`
- `Nog meer onderzoek naar de juiste film camera` *(zelfde lower-case zin ×2 in bron)*
- `Onderzoek batterij leeggaan`
- `Onderzoek kinetische kunstenaars` *(zelfde lower-case zin ×2 in bron)*
- `Onderzoek warschijnlijk ook jointje`
- `Presentatie gemaakt en onderzoek gedaan dingen gelezxen`

### onderzoek batterij leeg gaan (49)
- `49 onderzoek batterij leeg gaan`
- `Onderzoek batterij leeggaan`
- `Voorboring gedaan?` *(zelfde lower-case zin ×2 in bron)*

### onno bellen (236)
- `2 uur lang wekker negeren en doorsnoozen en annelie bellen`
- `236 onno bellen`
- `Annelie bellen28.mp4`
- `Bellen met onno` *(zelfde lower-case zin ×2 in bron)*
- `Nested Sequence 203`
- `Nested Sequence 23`
- `Nested Sequence 230`
- `Nested Sequence 232`
- `Nested Sequence 233`
- `Nested Sequence 234`
- `Nested Sequence 236`
- `Nested Sequence 237`
- `Nested Sequence 238`
- `Nested Sequence 273`
- `Nested Sequence 283`
- `Nested Sequence 293`
- `Nested Sequence 306`
- `Nested Sequence 323`
- `Nested Sequence 336`
- `Nested Sequence 346`
- `Nested Sequence 36`
- `Nested Sequence 360`
- `Nested Sequence 361`
- `Nested Sequence 362`
- `Nested Sequence 363`
- `Nested Sequence 364`
- `Nested Sequence 365`
- `Nested Sequence 367`
- `Nested Sequence 368`
- `Nested Sequence 376`
- `Nested Sequence 386`
- `Onno bellen` *(zelfde lower-case zin ×2 in bron)*
- `Ontbeten en cr`

### oortjes shuffle (171)
- `171 oortjes shuffle`
- `Nested Sequence 101`
- `Nested Sequence 107`
- `Nested Sequence 110`
- `Nested Sequence 111`
- `Nested Sequence 113`
- `Nested Sequence 117`
- `Nested Sequence 119`
- `Nested Sequence 131`
- `Nested Sequence 161`
- `Nested Sequence 167`
- `Nested Sequence 171`
- `Nested Sequence 173`
- `Nested Sequence 176`
- `Nested Sequence 177`
- `Nested Sequence 179`
- `Nested Sequence 211`
- `Nested Sequence 217`
- `Nested Sequence 271`
- `Nested Sequence 311`
- `Nested Sequence 317`
- `Nested Sequence 371`
- `Nested Sequence 411`
- `Nested Sequence 417`
- `Nested Sequence 71`
- `Oortjes gesniffeld? Geshuffeld`

### Opleidingen bekeken (224)
- `224 Opleidingen bekeken`
- `Opleidingen bekeken` *(zelfde lower-case zin ×2 in bron)*

### opruim algemeen (156)
- `156 opruim algemeen`

### opruimen algemeen (207)
- `207 opruimen algemeen`
- `Alles opgeruimt en weer aangekleed`
- `opruimen` *(zelfde lower-case zin ×7 in bron)*
- `Scherven opruimen en net thuis van meer spiegels halen`
- `Trui aan phön onder kleding en opruimen`

### opruimen yannick kamer
- `# procent van 24 uur`
- `Adjustment Layer`
- `Alles opgeruimt en weer aangekleed`
- `Kamer van yannick gedaan en dus ook daar heen met auto en ook gelunched`
- `Met yannick in park gekletst`
- `opruimen` *(zelfde lower-case zin ×7 in bron)*

### opstaan (80)
- `"10:37\tOpstaan?",`
- `80 opstaan`
- `Opstaan aannkleden tanden poetsen`
- `Opstaan om banaan en mythylfenidaat en dan weer slapen`
- `Opstaan?`

### optredens ervaren als publiek (117)
- `117 optredens ervaren als publiek`

### over the garden wall
- `Behind the garden wall`
- `Blend With Original`
- `over the garden wall.mp4`
- `Overlays Enabled`

### overgeslagen (149)
- `# Toon de resultaten`
- `149 overgeslagen`
- `88 overgeslagen`
- `Overlays Enabled`
- `resultaten = []`
- `return resultaten`

### overgeslagen (88)
- `# Toon de resultaten`
- `149 overgeslagen`
- `88 overgeslagen`
- `Geslapen dutje`
- `Overlays Enabled`
- `resultaten = []`
- `return resultaten`

### Pakketje aannemen (86)
- `86.Pakketje aannemen`
- `eenwieler aanemen`
- `Gerookt gechillt pakketje aangenomen dingetje opgeschreven spulletjes gepakt`
- `Papiertje gezocht en pakketje opnieuw aangevraagt mees helpen met ske-`
- `Park aangekomen`
- `Wakker annelie wekker`
- `Wakker banaanmethylfenidaaat`
- `Wakker bannanmythik`

### pannen schoon (23)
- `23 pannen schoon`
- `Lul schoon opgeruimd en pannen afgewassen`
- `Pagga en lul schoon` *(zelfde lower-case zin ×2 in bron)*
- `Pagga lul schoon` *(zelfde lower-case zin ×2 in bron)*

### parel maken (237)
- `237 parel maken`
- `Broodje maken filmend` *(zelfde lower-case zin ×2 in bron)*
- `Nested Sequence 237`
- `Ontbijt maken liftmoment annelie` *(zelfde lower-case zin ×2 in bron)*
- `Parel van de week maken` *(zelfde lower-case zin ×2 in bron)*

### parel opgehangen (239)
- `239 parel opgehangen`
- `Parel opgehangen` *(zelfde lower-case zin ×2 in bron)*
- `Spiegel uit het frame gehaald en was opgehangen twee keer kant a djiggy dje geluoisyterd`

### Performances bekeken op school met sara (231)
- `231 Performances bekeken op school met sara`
- `Gebeld over school en met annelie geknuffelt`
- `Performances bekeken op school met sara` *(zelfde lower-case zin ×2 in bron)*
- `Slakinformatieleermoment met sara`

### pil geven (217)
- `217 pil geven`
- `Film gegekjen`
- `Film gekenen`
- `Kapsalon en pil`
- `Nested Sequence 217`
- `Pil genomen`
- `Wakker pil methylfenidaat` *(zelfde lower-case zin ×2 in bron)*

### pillen (128)
- `128 pillen`
- `Opruimomentje en pillen`
- `pillen` *(zelfde lower-case zin ×3 in bron)*
- `Pillen aan mees want mees au`
- `Pillen besteld en pillen` *(zelfde lower-case zin ×2 in bron)*
- `Pilletje?`
- `print(row)`
- `Voortgang posten pillen en cola` *(zelfde lower-case zin ×2 in bron)*

### pizza Chappen (59)
- `59 pizza Chappen`
- `Goed pizza gechaport`
- `Noodles chappen en filmen ervan`
- `Pizza en boodschap plus`

### plaat
- `"15:16\tPagga plaat en opnieuw naald",`
- `"15:43\tKattenbakzak plantenwater en katwater en plaat",`
- `# kommas in plaats van punten` *(zelfde lower-case zin ×2 in bron)*
- `22 spullen verplaatsen`
- `70 Marktplaats`
- `84 plaat kopen`
- `Dingen gezocht op marktplaats voor wij`
- `Gedouched en plaat schoongemaakt`
- `geplast` *(zelfde lower-case zin ×2 in bron)*
- `Gerookt en plaat geluisterd`
- `Geschoren en een plaatje aangezet`
- `Input LUT`
- `Kattenbakzak plantenwater en katwater en plaat`
- `Left`
- `LookAsset`
- `Luma vs Sat`
- `LUTAsset`
- `marktplaats`
- `nu wil ik graag dat je het in een tabel zet met de eindtijd dan de tekstuele beschrijving die ik erbij heb geplaatst, dan de duratie die je net hebt uitgerekend en dan het procent van 24 uur dat het is en dan de premier waarde met 100*√((((duratie in minuten)/1440)*100)/25)=premier waarde. je gebruikt komma's geen punten om decimalen te tonen.`
- `Opacity`
- `pagga` *(zelfde lower-case zin ×10 in bron)*
- `Pagga plaat en opnieuw naald`
- `papa` *(zelfde lower-case zin ×3 in bron)*
- `Peopen en marktplaatst`
- `peopenmarktplaats`
- `pilbannaan`
- `Pilletje?`
- `Plaat geluisterd dans en beschermhoezen gezocht`
- `Plaat luisteren en platenplek in de kast leeg gemaakt`
- `plaat.mp4`
- `Plaatje uitkiezen en kopen plato met piemelmes`
- `Plaatjes lusiteren en dansen`
- `slaaptijd`
- `Visialisaties lezen en plaat`

### plaat kopen (84)
- `Klaar met kopen` *(zelfde lower-case zin ×2 in bron)*

### placeholders maken (255)
- `255 placeholders maken`
- `Broodje maken filmend` *(zelfde lower-case zin ×2 in bron)*
- `Ontbijt maken liftmoment annelie` *(zelfde lower-case zin ×2 in bron)*
- `placeholders` *(zelfde lower-case zin ×2 in bron)*

### plank ophalen (33)
- `33 plank ophalen`
- `Bank afgehaald` *(zelfde lower-case zin ×2 in bron)*
- `Kast ophalen die niet bestond en grote plank strijdend meegenomen en handen gewassen`

### plank schoonmaken
- `Apa bronnen` *(zelfde lower-case zin ×3 in bron)*
- `HSL Secondary`
- `Leren over short form content`
- `Lul schoongemaakt` *(zelfde lower-case zin ×2 in bron)*
- `Lul schoonmaken` *(zelfde lower-case zin ×2 in bron)*
- `Pagga lul schoon` *(zelfde lower-case zin ×2 in bron)*
- `pilbannaan`
- `Plank schoonmaken terwijl ik dt film` *(zelfde lower-case zin ×2 in bron)*
- `plank schoonmaken.mp4`

### plantje redden (250)
- `250 plantje redden`
- `Plantje redden` *(zelfde lower-case zin ×2 in bron)*

### plantje verpotten
- `Anne doet bijdehand` *(zelfde lower-case zin ×2 in bron)*
- `Applied Version`
- `Leren over short form content`
- `Net vertrokken`
- `nijverheid tot bovenkabul`
- `Parent Rotation`
- `plantje verpotten.mp4`
- `Plantjes stekken`
- `Plantjes verpotten` *(zelfde lower-case zin ×2 in bron)*
- `Plantjes verpotten filmend` *(zelfde lower-case zin ×2 in bron)*

### plantjes wateren (25)
- `Bankkussens weer er in gedaan` *(zelfde lower-case zin ×2 in bron)*
- `Nested Sequence 200`
- `Nested Sequence 201`
- `Nested Sequence 202`
- `Nested Sequence 203`
- `Nested Sequence 204`
- `Nested Sequence 205`
- `Nested Sequence 206`
- `Nested Sequence 207`
- `Nested Sequence 208`
- `Nested Sequence 210`
- `Nested Sequence 211`
- `Nested Sequence 215`
- `Nested Sequence 216`
- `Nested Sequence 217`
- `Nested Sequence 220`
- `Nested Sequence 222`
- `Nested Sequence 223`
- `Nested Sequence 224`
- `Nested Sequence 225`
- `Nested Sequence 226`
- `Nested Sequence 228`
- `Nested Sequence 229`
- `Nested Sequence 23`
- `Nested Sequence 230`
- `Nested Sequence 232`
- `Nested Sequence 233`
- `Nested Sequence 234`
- `Nested Sequence 235`
- `Nested Sequence 236`
- `Nested Sequence 237`
- `Nested Sequence 238`
- `Nested Sequence 241`
- `Nested Sequence 243`
- `Nested Sequence 245`
- `Nested Sequence 246`
- `Nested Sequence 248`
- `Nested Sequence 249`
- `Nested Sequence 250`
- `Nested Sequence 251`
- `Nested Sequence 252`
- `Nested Sequence 253`
- `Nested Sequence 254`
- `Nested Sequence 258`
- `Nested Sequence 259`
- `Nested Sequence 260`
- `Nested Sequence 262`
- `Nested Sequence 263`
- `Nested Sequence 264`
- `Nested Sequence 265`
- `Nested Sequence 266`
- `Nested Sequence 267`
- `Nested Sequence 268`
- `Nested Sequence 269`
- `Nested Sequence 27`
- `Nested Sequence 271`
- `Nested Sequence 272`
- `Nested Sequence 273`
- `Nested Sequence 274`
- `Nested Sequence 275`
- `Nested Sequence 276`
- `Nested Sequence 277`
- `Nested Sequence 278`
- `Nested Sequence 279`
- `Nested Sequence 28`
- `Nested Sequence 280`
- `Nested Sequence 281`
- `Nested Sequence 282`
- `Nested Sequence 283`
- `Nested Sequence 284`
- `Nested Sequence 285`
- `Nested Sequence 286`
- `Nested Sequence 287`
- `Nested Sequence 290`
- `Nested Sequence 291`
- `Nested Sequence 292`
- `Nested Sequence 293`
- `Nested Sequence 298`
- `Nested Sequence 299`
- `Nested Sequence 302`
- `Nested Sequence 305`
- `Nested Sequence 32`
- `Nested Sequence 320`
- `Nested Sequence 321`
- `Nested Sequence 322`
- `Nested Sequence 323`
- `Nested Sequence 324`
- `Nested Sequence 325`
- `Nested Sequence 326`
- `Nested Sequence 327`
- `Nested Sequence 328`
- `Nested Sequence 332`
- `Nested Sequence 335`
- `Nested Sequence 345`
- `Nested Sequence 35`
- `Nested Sequence 350`
- `Nested Sequence 352`
- `Nested Sequence 353`
- `Nested Sequence 354`
- `Nested Sequence 355`
- `Nested Sequence 357`
- `Nested Sequence 358`
- `Nested Sequence 362`
- `Nested Sequence 365`
- `Nested Sequence 372`
- `Nested Sequence 375`
- `Nested Sequence 382`
- `Nested Sequence 405`
- `Nested Sequence 425`
- `Nested Sequence 435`
- `Nested Sequence 445`
- `Nested Sequence 45`
- `Nested Sequence 50`
- `Nested Sequence 51`
- `Nested Sequence 52`
- `Nested Sequence 53`
- `Nested Sequence 56`
- `Nested Sequence 57`
- `Nested Sequence 59`
- `Nested Sequence 62`
- `Nested Sequence 65`
- `Nested Sequence 72`
- `Nested Sequence 82`
- `Plantjes stekken`
- `•	Premier waarde = 100 × √(procent ÷ 25)`

### plassen (166)
- `166 plassen`
- `61 plassen,`
- `Banaanpil plassen kletsen annelie`
- `Bypass`
- `Cr en plassen`
- `LookAsset`
- `LUTAsset`
- `Nested Sequence 166`
- `Nested Sequence 66`
- `Plassen` *(zelfde lower-case zin ×7 in bron)*
- `Plassen cr`
- `Plassen en banaan` *(zelfde lower-case zin ×2 in bron)*
- `Plassen eten opwarmen` *(zelfde lower-case zin ×2 in bron)*
- `Plassen muzidk lsuieren`
- `Plassen onno papa mama` *(zelfde lower-case zin ×2 in bron)*
- `Plassen schoenen uit`
- `Plassen water drinken`
- `Rondlopen thuis en plassen` *(zelfde lower-case zin ×2 in bron)*

### plassen (61)
- `166 plassen`
- `61 plassen,`
- `Banaanpil plassen kletsen annelie`
- `Bypass`
- `Cr en plassen`
- `LookAsset`
- `LUTAsset`
- `Nested Sequence 161`
- `Nested Sequence 361`
- `Nested Sequence 61`
- `Plassen` *(zelfde lower-case zin ×7 in bron)*
- `Plassen cr`
- `Plassen en banaan` *(zelfde lower-case zin ×2 in bron)*
- `Plassen eten opwarmen` *(zelfde lower-case zin ×2 in bron)*
- `Plassen muzidk lsuieren`
- `Plassen onno papa mama` *(zelfde lower-case zin ×2 in bron)*
- `Plassen schoenen uit`
- `Plassen water drinken`
- `Rondlopen thuis en plassen` *(zelfde lower-case zin ×2 in bron)*

### platen Uitsorteren (83)
- `83 platen Uitsorteren`
- `Blend With Original`
- `Naar huis en thuiskomen`

### pluk
- `"16:41\tplukportaal",`
- `123 luisteren naar pluk`
- `Banaanpil pluk`
- `Blur`
- `Einde pluk chillsessie`
- `Heen en weer gelopen thuis port open en pluk vermaakt`
- `Input`
- `Input LUT`
- `Klaar met protaaalpluk`
- `Kletsen met annelie pluk`
- `Liggen en lusiteren naar pluk`
- `Look`
- `Nogsteeds pplukn aai protaal`
- `Ontbijt maken pluk iets zoeken` *(zelfde lower-case zin ×2 in bron)*
- `Plantjes water geven en pluk water geven`
- `Pluk` *(zelfde lower-case zin ×2 in bron)*
- `Pluk aai portaal`
- `Pluk chillen filmend` *(zelfde lower-case zin ×2 in bron)*
- `Pluk chillings`
- `Pluk en isa op balkon`
- `Pluk en thc opzoeksessie en kletsen`
- `Pluk vermaakt op balkon en bed`
- `Pluk wateren`
- `pluk.mp4`
- `Plukpil` *(zelfde lower-case zin ×5 in bron)*
- `PLUKPLASPRAAT`
- `plukportaal` *(zelfde lower-case zin ×2 in bron)*
- `Snapchats kijken met pluk`
- `Spiegel ophangen pluk`

### plukpil
- `Plukpil` *(zelfde lower-case zin ×5 in bron)*

### Poep film Setup (144)
- `144 Poep film Setup`
- `Film`
- `poep` *(zelfde lower-case zin ×2 in bron)*
- `Poep setup bouwen`

### poepen2
- `Annelie appen en poepen` *(zelfde lower-case zin ×2 in bron)*
- `Avondeten en poepen`
- `Cr poepen` *(zelfde lower-case zin ×2 in bron)*
- `gepoept` *(zelfde lower-case zin ×2 in bron)*
- `Klaar met eten en poepen`
- `Langs piemelmees poepen fietsen dansen drinken druppels kletsen yannick melle isa elena en meer mensen waarvan ik de naa niet meer weet`
- `Peopen en cr`
- `poep` *(zelfde lower-case zin ×2 in bron)*
- `Poep cr` *(zelfde lower-case zin ×2 in bron)*
- `poepen` *(zelfde lower-case zin ×7 in bron)*
- `Poepen cr` *(zelfde lower-case zin ×3 in bron)*
- `Poepen cr video zoeken`
- `poepen en iets half meekijken`
- `Poepen en leren over videos` *(zelfde lower-case zin ×2 in bron)*
- `poepen2.mp4`
- `Serie half meekijken en poepen`

### poppenkast opgehangen (38)
- `38 poppenkast opgehangen`
- `Peopen en cr`
- `Poppenkast opgehangen`
- `Spiegel uit het frame gehaald en was opgehangen twee keer kant a djiggy dje geluoisyterd`

### portfolio (198)
- `198 portfolio`
- `Portfolio` *(zelfde lower-case zin ×3 in bron)*

### presentatie maken (233)
- `# Procent van 24 uur (4 decimalen)`
- `233 presentatie maken`
- `Brakkeline en een presentatie kubo maken`
- `Broodje maken filmend` *(zelfde lower-case zin ×2 in bron)*
- `Klaar presentatie voor morgen` *(zelfde lower-case zin ×2 in bron)*
- `Ontbijt maken liftmoment annelie` *(zelfde lower-case zin ×2 in bron)*
- `P=(duratie min/1440 )*100`
- `Presentatie maken` *(zelfde lower-case zin ×2 in bron)*
- `Presentatie maken  Kletsen  norah mees isa` *(zelfde lower-case zin ×2 in bron)*
- `resultaten = []`

### rails ophangen
- `Balance`
- `HDR Range`

### regenwormen winnen
- `60 kaulo hart winnen met regenwormen`
- `Aangekomen bij annelie`
- `Sequence Width`
- `Weer ogen openen`
- `Winnen mini pool` *(zelfde lower-case zin ×3 in bron)*

### Rekensysteem ontwikkeling (248)
- `248 Rekensysteem ontwikkeling`
- `Rekensysteem ontwikkeling` *(zelfde lower-case zin ×4 in bron)*
- `Transition Timing`

### rennenindegang
- `drinkenniverheid`
- `eindeel`
- `Parent Height`
- `Soep en bestanden`
- `Tourtje annelie zangschool`

### retourtje lift want iets vergeten (230)
- `230 retourtje lift want iets vergeten`
- `Naar beneden en boven want telefoon vergeten` *(zelfde lower-case zin ×2 in bron)*

### richel bingo bar pret met Annelies Salem, Yannick ISA (159)
- `159 richel bingo bar pret met Annelies Salem, Yannick ISA.`
- `Annelie` *(zelfde lower-case zin ×8 in bron)*
- `Bin`
- `isa` *(zelfde lower-case zin ×8 in bron)*

### roken
- `Apa bronnen` *(zelfde lower-case zin ×3 in bron)*
- `Dak roken`
- `gedronken` *(zelfde lower-case zin ×2 in bron)*
- `Key`
- `Lader zoeken`
- `LookAsset`
- `Met isa eetplan besproken`
- `Net vertrokken`
- `procent`
- `procent = "-"`
- `Rekenen` *(zelfde lower-case zin ×3 in bron)*
- `roken` *(zelfde lower-case zin ×2 in bron)*
- `Roken annelie isa` *(zelfde lower-case zin ×2 in bron)*
- `Roken en filmen ervan isa pmees`
- `Roken isa pmees`
- `roken.mp4`
- `Roundness`
- `Spullen verzamelen omkelden roken`

### romeo and juliet
- `# procent van 24 uur`
- `Formule`
- `from collections import defaultdict`
- `romeo and juliet en eten eten`
- `romeo and juliet.mp4`
- `romeo juliet`
- `Rommeo en juliet afgekeken`
- `Vertrek met auto`

### route bekijken (251)
- `251 route bekijken`
- `Nested Sequence 151`
- `Nested Sequence 201`
- `Nested Sequence 205`
- `Nested Sequence 210`
- `Nested Sequence 211`
- `Nested Sequence 215`
- `Nested Sequence 216`
- `Nested Sequence 217`
- `Nested Sequence 219`
- `Nested Sequence 225`
- `Nested Sequence 235`
- `Nested Sequence 241`
- `Nested Sequence 250`
- `Nested Sequence 251`
- `Nested Sequence 252`
- `Nested Sequence 253`
- `Nested Sequence 254`
- `Nested Sequence 258`
- `Nested Sequence 259`
- `Nested Sequence 265`
- `Nested Sequence 271`
- `Nested Sequence 275`
- `Nested Sequence 281`
- `Nested Sequence 285`
- `Nested Sequence 291`
- `Nested Sequence 321`
- `Nested Sequence 325`
- `Nested Sequence 51`
- `Route bekeken` *(zelfde lower-case zin ×2 in bron)*

### ruigoord
- `Color`
- `opgeruimd` *(zelfde lower-case zin ×2 in bron)*
- `Richting de voordeur`
- `Right`

### sara bellen (223)
- `2 uur lang wekker negeren en doorsnoozen en annelie bellen`
- `223 sara bellen`
- `Annelie bellen28.mp4`
- `Nested Sequence 202`
- `Nested Sequence 203`
- `Nested Sequence 220`
- `Nested Sequence 222`
- `Nested Sequence 223`
- `Nested Sequence 224`
- `Nested Sequence 228`
- `Nested Sequence 229`
- `Nested Sequence 23`
- `Nested Sequence 230`
- `Nested Sequence 232`
- `Nested Sequence 233`
- `Nested Sequence 234`
- `Nested Sequence 237`
- `Nested Sequence 238`
- `Nested Sequence 272`
- `Nested Sequence 273`
- `Nested Sequence 282`
- `Nested Sequence 283`
- `Nested Sequence 292`
- `Nested Sequence 293`
- `Nested Sequence 322`
- `Nested Sequence 323`
- `Sara bellen` *(zelfde lower-case zin ×2 in bron)*
- `Slakinformatieleermoment met sara`

### scheerapparaat poging aan de praat krijgen (202)
- `202 scheerapparaat poging aan de praat krijgen`
- `Tevergeefs proberen scheer apparaat te laten werken daarna pagga`

### scheren (205)
- `205 scheren`
- `94 scheren`
- `feb 25`
- `Nested Sequence 205`
- `scheren`

### scheren (94)
- `205 scheren`
- `94 scheren`
- `Nested Sequence 94`
- `scheren`

### schoenen aan (76)
- `76 schoenen aan`
- `Aan het ontbijten`
- `Appel gegeten schoenen aan`
- `Cr en schoenen aan`
- `Gepeopt en soep cr op wc schoenen aan`
- `Isa schoenen aan` *(zelfde lower-case zin ×2 in bron)*
- `Lopende naar bus`
- `lulschoon en pannane`
- `Mees schoenen aan tas pakken maar was al ingepakt` *(zelfde lower-case zin ×2 in bron)*
- `Ontbeten en cr`
- `Schoenen aan` *(zelfde lower-case zin ×2 in bron)*
- `Schoenen aan en essentials gepakt` *(zelfde lower-case zin ×2 in bron)*
- `Schoenen aan klaar voor boodschap`
- `Soep en bestanden`
- `Tosti gegegeten nog geprobeerd te ontsnappen annelie opgehaald met yannick ontsnapt aan de deep state`
- `Trui aan phön onder kleding en opruimen`
- `Werken aan verslag` *(zelfde lower-case zin ×2 in bron)*

### schoenen uit (200)
- `200 schoenen uit`
- `Deur uit  gaande. Nog kofie gemaakt`
- `Klaarmaken om de deur uit te gaan en de deur uit`
- `Plassen schoenen uit`
- `Schoenen uit tijd?` *(zelfde lower-case zin ×2 in bron)*
- `Sequence Height`
- `Sequence Width`
- `Spiegel uit het frame gehaald en was opgehangen twee keer kant a djiggy dje geluoisyterd`

### schoenmaker bezoek (56)
- `56 schoenmaker bezoek`

### Schoonmaken algemeen (145)
- `145 Schoonmaken algemeen`
- `BESTANDMANAGEMENT`

### schrijven (65)
- `65 schrijven`
- `Creative`
- `schrijven` *(zelfde lower-case zin ×4 in bron)*
- `Schrijven en les` *(zelfde lower-case zin ×2 in bron)*
- `Schrjven voor open call`
- `scrhijven` *(zelfde lower-case zin ×2 in bron)*

### scrollen
- `"14:46\tPoepen en scrollen",`
- `"4:13\tLego videos gekeken maar eigelijk gwn scrollen en chocola"`
- `Bamischijf en scrollen`
- `Bestanden en scrollen`
- `Color`
- `Controls`
- `Crop Left`
- `gescrollt` *(zelfde lower-case zin ×2 in bron)*
- `gescrolt`
- `Illustratie van beel en daarvpor scrollen`
- `Meer scrollen`
- `Nogf steeds scrollen`
- `Poep scrollen` *(zelfde lower-case zin ×2 in bron)*
- `Poepen en scrollen`
- `Scale`
- `Scale Width`
- `scrollen` *(zelfde lower-case zin ×3 in bron)*
- `Scrollen en komen op serie en Serie begonnen`
- `Scrollen tot telefoon uitvalt`
- `scrollen.mp4`
- `scroollen`
- `Set color`
- `Tanden gepoetst scrollen` *(zelfde lower-case zin ×2 in bron)*

### Seks (8)
- `8. Seks`
- `Klaar met seks`
- `seks` *(zelfde lower-case zin ×2 in bron)*

### slaapfeestje bij yannick
- `Aangekomen bij annelie`
- `Anne doet bijdehand` *(zelfde lower-case zin ×2 in bron)*
- `Bij de nijverheid maar daarvoor dus nmog even shotje bij warmoes hallo zeggen tegen mees met yannick`
- `slaap` *(zelfde lower-case zin ×2 in bron)*
- `Slaapje tijd`
- `Spullen bij yannick weggebracht en yannick doei gezegt en nu weer thuis`

### slapen (36)
- `36 slapen`
- `Geslapen dutje`
- `Met annelie gebeld nu slapen`
- `Opstaan om banaan en mythylfenidaat en dan weer slapen`
- `resultaten = []`
- `Slaapje tijd`
- `slapen` *(zelfde lower-case zin ×6 in bron)*
- `Weer half slapen`

### snaps kijken (45)
- `"13:10\tBakfiets plan en kijken hout",`
- `("23:03", "Batterijlaadspecificaties kijken"),`
- `45 snaps kijken`
- `Batterijlaadspecificaties kijken`
- `Film kijken avind getegetn en 4 min met anelie gebeld`
- `Filmpje kijken delerium dacht ik met annelie tot annelie het te eng vond` *(zelfde lower-case zin ×2 in bron)*

### snoertje aangesloten (40)
- `# Startpunt eerste regel onbekend`
- `40 snoertje aangesloten`
- `Alles opgeruimt en weer aangekleed`
- `Bestandgekloot en stukje gescrheven`
- `Hapje gegeten en snoertje aangesloten`
- `Naar bus gegeaan gelopen`
- `Ontbeten en aangekleed`

### sokken
- `Knuffelen sokken en aankleden` *(zelfde lower-case zin ×2 in bron)*
- `Sokken` *(zelfde lower-case zin ×2 in bron)*
- `Sokken aan` *(zelfde lower-case zin ×2 in bron)*
- `Sokken aan en dat filmen`
- `Sokken en trui aan` *(zelfde lower-case zin ×2 in bron)*
- `sokken.mp4`

### spellen spelen (108)
- `"23:22\tSpellen spelen",`
- `108 spellen spelen`
- `if len(delen) < 2:`
- `Peopen en cr`
- `Spellen spelen`

### spiegel ophangen
- `# Startpunt eerste regel onbekend`
- `30 spiegels ophalen`
- `4 spiegels`
- `BALKON make over met spiegel en gekookt`
- `eenwieler aanemen`
- `for regel in regels:`
- `Grotere Spiegel ophangen filmend` *(zelfde lower-case zin ×2 in bron)*
- `Naar bus gegeaan gelopen`
- `Schoenenwegbrenegn fiets gehaald spiegel meegenomen haarklipjes gekocht`
- `Soep en bestanden`
- `Soep opgewarmt`
- `Spiegel ophangen pluk`
- `spiegel ophangen.mp4`
- `Spiegel uit het frame gehaald en was opgehangen twee keer kant a djiggy dje geluoisyterd`
- `Spiegels opgehangen` *(zelfde lower-case zin ×2 in bron)*
- `Vertrekken bij mees en een spiegel vinden`
- `Weer ogen openen`

### spiegelplakken
- `4 spiegels`
- `chcocpastapilwakker`
- `Film gegekjen`
- `spiegelplakken.mp4`
- `Spiegels plakken`
- `Spiegels plakken filmend`
- `Spullen gepakt`
- `Weer wakker` *(zelfde lower-case zin ×2 in bron)*

### spiegels ophalen (30)
- `30 spiegels ophalen`
- `4 spiegels`
- `Eigenlijk al even thuis`
- `Naar andere spiegels gefietst vinger opengehaald en plijster gevraagt en geplakt`
- `regels = [`
- `Scherven opruimen en net thuis van meer spiegels halen`
- `Spiegels in de schelp terwijl ik dat film`

### spiegels uit frame (31)
- `31 spiegels uit frame`
- `delen = regel.split(" ", 1)`
- `regels = [`
- `Spiegel uit het frame gehaald en was opgehangen twee keer kant a djiggy dje geluoisyterd`

### spiegelscherven opruimen (32)
- `32 spiegelscherven opruimen`
- `opruimen` *(zelfde lower-case zin ×7 in bron)*
- `Scherven opruimen en net thuis van meer spiegels halen`
- `Schrjven voor open call`
- `Spiegelscherven opgeruimd` *(zelfde lower-case zin ×2 in bron)*
- `Trui aan phön onder kleding en opruimen`

### spiegelstukjes van schuim
- `Bestandgekloot en stukje gescrheven`
- `Eigenlijk al even thuis`
- `spiegelstukjes van schuim.mp4`

### spin van het plafond halen (180)
- `180 spin van het plafond halen`
- `Ai zijn onkunnen nog eens ontmoet en de kern van het probleem doorgrond ivm de vrom beeld`
- `Scherven opruimen en net thuis van meer spiegels halen`
- `Spin van het plafond halen`

### spraakberichten luisteren (206)
- `206 spraakberichten luisteren`
- `Naar huis en thuiskomen`
- `Narnia luisteren` *(zelfde lower-case zin ×2 in bron)*
- `Spraakberichtjes luisteren` *(zelfde lower-case zin ×2 in bron)*

### spraakopname maken (175)
- `175 spraakopname maken`
- `Broodje maken filmend` *(zelfde lower-case zin ×2 in bron)*
- `Ontbijt maken liftmoment annelie` *(zelfde lower-case zin ×2 in bron)*
- `Spraakopname maken`
- `Spraakopname maken en terugluisteren`

### Spraakopname terugluisteren (176)
- `176 Spraakopname terugluisteren`
- `Spraakopname maken en terugluisteren`

### sprayen (214)
- `# procent van 24 uur`
- `214 sprayen`
- `P=(duratie min/1440 )*100`
- `sprayen` *(zelfde lower-case zin ×2 in bron)*

### spullen verplaatsen (22)
- `Broodje Gegeten in ieder geval spullen gepakt. En voor de rest ?`
- `Geklets met mees en spullen ingepakt`
- `if len(delen) < 2:`
- `Naar buiten gaande spullen verzamelen`
- `Spullen bij yannick weggebracht en yannick doei gezegt en nu weer thuis`
- `Spullen gepakt`
- `Spullen gepakt liedjes geluisterd met annelie`
- `Spullen ingepakt`
- `Tanden poetsen spullen afluiten`

### stemmen met ISA (195)
- `("21:58", "Gekletst met isa en mees"),`
- `195 stemmen met ISA.`
- `Adjustment Layer`
- `Adjustments`
- `isa` *(zelfde lower-case zin ×8 in bron)*
- `Met isa gekletst en gechiegelt`
- `Met isa gekletst over dag`
- `Met isa in park gechillt gerookt en naar huis gefietst boodschap`
- `Noodles gegeten en met isa gekletst`
- `Ontbijten en met isa en mees praten`
- `Slakinformatieleermoment met sara`
- `Stemmen met isa`
- `Vertrek met auto`
- `Vlooienmars onderzoekenen bespreken met isa` *(zelfde lower-case zin ×2 in bron)*

### stigmata
- `1 uur en 36 minuten film gekenen stigmata en gematsrubeerd`
- `Adjustments`
- `Light`
- `Right`
- `Sat vs Sat`
- `Start` *(zelfde lower-case zin ×2 in bron)*
- `stigmata en pagag`
- `stigmata.mp4`

### stofzuigen (227)
- `227 stofzuigen`
- `Nested Sequence 202`
- `Nested Sequence 207`
- `Nested Sequence 217`
- `Nested Sequence 220`
- `Nested Sequence 222`
- `Nested Sequence 223`
- `Nested Sequence 224`
- `Nested Sequence 225`
- `Nested Sequence 226`
- `Nested Sequence 227`
- `Nested Sequence 228`
- `Nested Sequence 229`
- `Nested Sequence 232`
- `Nested Sequence 237`
- `Nested Sequence 252`
- `Nested Sequence 262`
- `Nested Sequence 267`
- `Nested Sequence 27`
- `Nested Sequence 271`
- `Nested Sequence 272`
- `Nested Sequence 273`
- `Nested Sequence 274`
- `Nested Sequence 275`
- `Nested Sequence 276`
- `Nested Sequence 277`
- `Nested Sequence 278`
- `Nested Sequence 279`
- `Nested Sequence 282`
- `Nested Sequence 287`
- `Nested Sequence 292`
- `Nested Sequence 322`
- `Nested Sequence 327`
- `stofzuig` *(zelfde lower-case zin ×3 in bron)*

### tabbladen sluiten
- `Blend With Original`
- `Embedded LUTs`
- `Geslapen dutje`
- `Horizontal Scale`
- `Liedjes luisteren`
- `Media Embedded LUT type`
- `Naar huis en thuiskomen`
- `Narnia luisteren` *(zelfde lower-case zin ×2 in bron)*
- `Ontbeten en cr`
- `Tabladen gesloten en dat gefilmd`
- `takenlijst` *(zelfde lower-case zin ×2 in bron)*
- `Tanden poetsen spullen afluiten`

### tandenpoetsen
- `Appen tanden poetsen` *(zelfde lower-case zin ×2 in bron)*
- `avondetenenpeope`
- `BESTANDMANAGEMENT`
- `Cr tabnden poetsen en bedje opgemaakt`
- `Denoise`
- `Lader zoeken`
- `takenlijst` *(zelfde lower-case zin ×2 in bron)*
- `Tanden gepoetst` *(zelfde lower-case zin ×2 in bron)*
- `Tanden gepoetst en youtube guy`
- `Tanden gepoetst en yt gekeken`
- `Tanden gepoetts`
- `Tanden poetsen` *(zelfde lower-case zin ×5 in bron)*
- `Tanden poetsen plas` *(zelfde lower-case zin ×2 in bron)*
- `Tanden poetsen spullen afluiten`
- `Tandenpoetsbeeld`
- `tandenpoetsen` *(zelfde lower-case zin ×3 in bron)*
- `Tandenpoetsen poep`
- `tandenpoetsen.mp4`
- `Tandjes gepoetst` *(zelfde lower-case zin ×2 in bron)*
- `Tandjes poetsen lensjes en nu slaapje`

### tekenen (158)
- `158 tekenen`
- `Kletsen salem en isa tekenen`
- `Nested Sequence 01`
- `Nested Sequence 10`
- `Nested Sequence 105`
- `Nested Sequence 108`
- `Nested Sequence 115`
- `Nested Sequence 128`
- `Nested Sequence 135`
- `Nested Sequence 138`
- `Nested Sequence 145`
- `Nested Sequence 148`
- `Nested Sequence 150`
- `Nested Sequence 151`
- `Nested Sequence 152`
- `Nested Sequence 153`
- `Nested Sequence 154`
- `Nested Sequence 155`
- `Nested Sequence 157`
- `Nested Sequence 158`
- `Nested Sequence 165`
- `Nested Sequence 175`
- `Nested Sequence 178`
- `Nested Sequence 182`
- `Nested Sequence 183`
- `Nested Sequence 184`
- `Nested Sequence 186`
- `Nested Sequence 187`
- `Nested Sequence 195`
- `Nested Sequence 215`
- `Nested Sequence 228`
- `Nested Sequence 258`
- `Nested Sequence 271`
- `Nested Sequence 278`
- `Nested Sequence 28`
- `Nested Sequence 281`
- `Nested Sequence 282`
- `Nested Sequence 287`
- `Nested Sequence 31`
- `Nested Sequence 318`
- `Nested Sequence 35`
- `Nested Sequence 358`
- `Nested Sequence 38`
- `Nested Sequence 41`
- `Nested Sequence 415`
- `Nested Sequence 418`
- `Nested Sequence 441`
- `Nested Sequence 445`
- `Nested Sequence 45`
- `Nested Sequence 48`
- `Nested Sequence 50`
- `Nested Sequence 51`
- `Nested Sequence 52`
- `Nested Sequence 53`
- `Nested Sequence 56`
- `Nested Sequence 57`
- `Nested Sequence 58`
- `Nested Sequence 59`
- `Nested Sequence 61`
- `Nested Sequence 65`
- `Nested Sequence 68`
- `Nested Sequence 71`
- `Nested Sequence 78`
- `Nested Sequence 80`
- `Nested Sequence 81`
- `Nested Sequence 82`
- `Nested Sequence 83`
- `Nested Sequence 86`
- `Nested Sequence 89`
- `Nested Sequence 91`
- `Nested Sequence 98`

### telefoon aanzetten (130)
- `130 telefoon aanzetten`
- `eenwieler aanemen`
- `Klaargaan zitten typen`
- `Medicatie aangevraagt en telefoon weer aangezet`
- `Naar beneden en boven want telefoon vergeten` *(zelfde lower-case zin ×2 in bron)*

### terwijl ik dat vastleg (151)
- `151 terwijl ik dat vastleg`
- `Spiegels in de schelp terwijl ik dat film`

### Theaterstuk voorselectie (240)
- `240 Theaterstuk voorselectie`
- `Hue (vs Sat) Selector`
- `Nested Sequence 01`
- `Nested Sequence 06`
- `Nested Sequence 10`
- `Nested Sequence 107`
- `Nested Sequence 120`
- `Nested Sequence 124`
- `Nested Sequence 140`
- `Nested Sequence 200`
- `Nested Sequence 201`
- `Nested Sequence 202`
- `Nested Sequence 203`
- `Nested Sequence 204`
- `Nested Sequence 205`
- `Nested Sequence 206`
- `Nested Sequence 207`
- `Nested Sequence 208`
- `Nested Sequence 210`
- `Nested Sequence 214`
- `Nested Sequence 217`
- `Nested Sequence 220`
- `Nested Sequence 222`
- `Nested Sequence 224`
- `Nested Sequence 228`
- `Nested Sequence 229`
- `Nested Sequence 23`
- `Nested Sequence 230`
- `Nested Sequence 232`
- `Nested Sequence 233`
- `Nested Sequence 234`
- `Nested Sequence 237`
- `Nested Sequence 238`
- `Nested Sequence 240`
- `Nested Sequence 241`
- `Nested Sequence 242`
- `Nested Sequence 243`
- `Nested Sequence 245`
- `Nested Sequence 246`
- `Nested Sequence 248`
- `Nested Sequence 249`
- `Nested Sequence 250`
- `Nested Sequence 254`
- `Nested Sequence 260`
- `Nested Sequence 264`
- `Nested Sequence 27`
- `Nested Sequence 271`
- `Nested Sequence 272`
- `Nested Sequence 273`
- `Nested Sequence 274`
- `Nested Sequence 277`
- `Nested Sequence 278`
- `Nested Sequence 279`
- `Nested Sequence 28`
- `Nested Sequence 280`
- `Nested Sequence 281`
- `Nested Sequence 282`
- `Nested Sequence 283`
- `Nested Sequence 284`
- `Nested Sequence 287`
- `Nested Sequence 290`
- `Nested Sequence 291`
- `Nested Sequence 292`
- `Nested Sequence 293`
- `Nested Sequence 298`
- `Nested Sequence 299`
- `Nested Sequence 30`
- `Nested Sequence 300`
- `Nested Sequence 301`
- `Nested Sequence 302`
- `Nested Sequence 304`
- `Nested Sequence 305`
- `Nested Sequence 306`
- `Nested Sequence 308`
- `Nested Sequence 310`
- `Nested Sequence 32`
- `Nested Sequence 320`
- `Nested Sequence 321`
- `Nested Sequence 322`
- `Nested Sequence 323`
- `Nested Sequence 324`
- `Nested Sequence 327`
- `Nested Sequence 328`
- `Nested Sequence 330`
- `Nested Sequence 332`
- `Nested Sequence 334`
- `Nested Sequence 34`
- `Nested Sequence 340`
- `Nested Sequence 341`
- `Nested Sequence 344`
- `Nested Sequence 345`
- `Nested Sequence 346`
- `Nested Sequence 347`
- `Nested Sequence 350`
- `Nested Sequence 352`
- `Nested Sequence 354`
- `Nested Sequence 360`
- `Nested Sequence 362`
- `Nested Sequence 364`
- `Nested Sequence 370`
- `Nested Sequence 372`
- `Nested Sequence 374`
- `Nested Sequence 380`
- `Nested Sequence 382`
- `Nested Sequence 384`
- `Nested Sequence 40`
- `Nested Sequence 400`
- `Nested Sequence 401`
- `Nested Sequence 402`
- `Nested Sequence 403`
- `Nested Sequence 404`
- `Nested Sequence 405`
- `Nested Sequence 406`
- `Nested Sequence 407`
- `Nested Sequence 408`
- `Nested Sequence 409`
- `Nested Sequence 41`
- `Nested Sequence 410`
- `Nested Sequence 417`
- `Nested Sequence 420`
- `Nested Sequence 424`
- `Nested Sequence 430`
- `Nested Sequence 44`
- `Nested Sequence 440`
- `Nested Sequence 441`
- `Nested Sequence 444`
- `Nested Sequence 445`
- `Nested Sequence 45`
- `Nested Sequence 48`
- `Nested Sequence 49`
- `Nested Sequence 50`
- `Nested Sequence 52`
- `Nested Sequence 60`
- `Nested Sequence 62`
- `Nested Sequence 64`
- `Nested Sequence 70`
- `Nested Sequence 72`
- `Nested Sequence 80`
- `Nested Sequence 82`
- `Nested Sequence 90`
- `Sat (vs Sat) Selector`
- `Theaterstuk voorselectie` *(zelfde lower-case zin ×2 in bron)*

### thee
- `153 Apotheekbezoek`
- `177 thee drinken`
- `Appotheek en video ervan gemaakt`
- `else:`
- `Feather`
- `Hue vs Hue`
- `Koffie en thee en huisarts gebeld`
- `Mees annelie thee zetten eten` *(zelfde lower-case zin ×2 in bron)*
- `Mute`
- `Seed`
- `Thee en pillen`
- `Thee zetten tijdens filmen`
- `thee.mp4`
- `Type`

### thee drinken (177)
- *(geen duidelijke match in deze ruwe data; kies of verzin 1–2 korte triggers om te goedkeuren)*

### thuis heen en weer lopen (77)
- `2bananen en tomaat eetloopje`
- `77 thuis heen en weer lopen`
- `Bankkussens weer er in gedaan` *(zelfde lower-case zin ×2 in bron)*
- `Documenten der uitkering weer op orde`
- `Naar bus gegeaan gelopen`
- `Nu weer bij mees thuis`
- `Procent en premiere pro procent`
- `Spullen bij yannick weggebracht en yannick doei gezegt en nu weer thuis`
- `thuis`
- `Weer thuis na sleutel halen en boodschap`
- `Wiel er weer op draaien`

### to do lijstje maken (134)
- `134 to do lijstje maken`
- `Broodje maken filmend` *(zelfde lower-case zin ×2 in bron)*
- `Fotos lijstje geschreven bezigheden maken` *(zelfde lower-case zin ×2 in bron)*
- `Ontbijt maken liftmoment annelie` *(zelfde lower-case zin ×2 in bron)*
- `To do lijstje maken`
- `To do lijstje maken filmend` *(zelfde lower-case zin ×2 in bron)*

### toneelstuk uitzoeken met mama
- `Theaterstuk uitgezocht met mama` *(zelfde lower-case zin ×2 in bron)*
- `Theaterstuk uitgezocht met mama verfilmen` *(zelfde lower-case zin ×2 in bron)*
- `toneelstuk uitzoeken met mama.mp4`

### tram
- `Contrast`
- `Tram`
- `Tram en lopen`
- `Tram trein`
- `tram.mp4`
- `Trams met annelie`
- `Tramvideo maken`
- `Transform`
- `try:`

### trein
- `Aangekomen op utrecht centraal fietsenstaling dus trein gereisd`
- `Annelie reis fietsen en trein en melle tegenkomen en boekhouding doen in trein`
- `Bus en trein`
- `Creative`
- `editten` *(zelfde lower-case zin ×3 in bron)*
- `eindeel`
- `Gewacht op trein`
- `Ik zit in de trein`
- `In de trein`
- `Lezen in de trein`
- `Muziek luisteren in de trein`
- `Op de fiets dus daarvoor ook trein`
- `Refine`
- `Reizen naar trein`
- `tijd`
- `Tint`
- `Tram trein`
- `trein` *(zelfde lower-case zin ×2 in bron)*
- `Trein cr`
- `trein en fiets`
- `Trein kletsen isa`
- `Trein lopen met annelie`
- `trein.mp4`
- `Treindeel gehad`
- `treinenmeer`
- `Treinreis cr  en lezen`
- `Typen?` *(zelfde lower-case zin ×2 in bron)*

### trippendewcjuistformaat
- `Blend With Original`
- `End` *(zelfde lower-case zin ×2 in bron)*
- `SpeedGrade Custom`
- `trippendewcjuistformaat.mp4`

### Typsessie Setup (143)
- `143 Typsessie Setup`
- `Nested Sequence 01`
- `Nested Sequence 10`
- `Nested Sequence 101`
- `Nested Sequence 103`
- `Nested Sequence 104`
- `Nested Sequence 107`
- `Nested Sequence 109`
- `Nested Sequence 110`
- `Nested Sequence 111`
- `Nested Sequence 113`
- `Nested Sequence 114`
- `Nested Sequence 117`
- `Nested Sequence 119`
- `Nested Sequence 123`
- `Nested Sequence 124`
- `Nested Sequence 130`
- `Nested Sequence 131`
- `Nested Sequence 133`
- `Nested Sequence 134`
- `Nested Sequence 135`
- `Nested Sequence 136`
- `Nested Sequence 138`
- `Nested Sequence 139`
- `Nested Sequence 140`
- `Nested Sequence 141`
- `Nested Sequence 144`
- `Nested Sequence 145`
- `Nested Sequence 148`
- `Nested Sequence 149`
- `Nested Sequence 153`
- `Nested Sequence 154`
- `Nested Sequence 161`
- `Nested Sequence 163`
- `Nested Sequence 164`
- `Nested Sequence 166`
- `Nested Sequence 167`
- `Nested Sequence 169`
- `Nested Sequence 171`
- `Nested Sequence 173`
- `Nested Sequence 174`
- `Nested Sequence 176`
- `Nested Sequence 177`
- `Nested Sequence 179`
- `Nested Sequence 183`
- `Nested Sequence 184`
- `Nested Sequence 193`
- `Nested Sequence 194`
- `Nested Sequence 196`
- `Nested Sequence 201`
- `Nested Sequence 203`
- `Nested Sequence 204`
- `Nested Sequence 210`
- `Nested Sequence 211`
- `Nested Sequence 214`
- `Nested Sequence 216`
- `Nested Sequence 217`
- `Nested Sequence 223`
- `Nested Sequence 224`
- `Nested Sequence 23`
- `Nested Sequence 230`
- `Nested Sequence 232`
- `Nested Sequence 233`
- `Nested Sequence 234`
- `Nested Sequence 235`
- `Nested Sequence 236`
- `Nested Sequence 237`
- `Nested Sequence 238`
- `Nested Sequence 241`
- `Nested Sequence 243`
- `Nested Sequence 246`
- `Nested Sequence 248`
- `Nested Sequence 249`
- `Nested Sequence 253`
- `Nested Sequence 254`
- `Nested Sequence 263`
- `Nested Sequence 264`
- `Nested Sequence 271`
- `Nested Sequence 273`
- `Nested Sequence 274`
- `Nested Sequence 281`
- `Nested Sequence 283`
- `Nested Sequence 284`
- `Nested Sequence 291`
- `Nested Sequence 293`
- `Nested Sequence 30`
- `Nested Sequence 300`
- `Nested Sequence 301`
- `Nested Sequence 302`
- `Nested Sequence 304`
- `Nested Sequence 305`
- `Nested Sequence 306`
- `Nested Sequence 308`
- `Nested Sequence 31`
- `Nested Sequence 310`
- `Nested Sequence 311`
- `Nested Sequence 313`
- `Nested Sequence 316`
- `Nested Sequence 317`
- `Nested Sequence 32`
- `Nested Sequence 320`
- `Nested Sequence 321`
- `Nested Sequence 322`
- `Nested Sequence 323`
- `Nested Sequence 324`
- `Nested Sequence 325`
- `Nested Sequence 326`
- `Nested Sequence 327`
- `Nested Sequence 328`
- `Nested Sequence 33`
- `Nested Sequence 330`
- `Nested Sequence 331`
- `Nested Sequence 332`
- `Nested Sequence 333`
- `Nested Sequence 334`
- `Nested Sequence 335`
- `Nested Sequence 336`
- `Nested Sequence 337`
- `Nested Sequence 338`
- `Nested Sequence 34`
- `Nested Sequence 340`
- `Nested Sequence 341`
- `Nested Sequence 343`
- `Nested Sequence 344`
- `Nested Sequence 345`
- `Nested Sequence 346`
- `Nested Sequence 347`
- `Nested Sequence 35`
- `Nested Sequence 350`
- `Nested Sequence 352`
- `Nested Sequence 353`
- `Nested Sequence 354`
- `Nested Sequence 355`
- `Nested Sequence 357`
- `Nested Sequence 358`
- `Nested Sequence 36`
- `Nested Sequence 360`
- `Nested Sequence 361`
- `Nested Sequence 362`
- `Nested Sequence 363`
- `Nested Sequence 364`
- `Nested Sequence 365`
- `Nested Sequence 367`
- `Nested Sequence 368`
- `Nested Sequence 37`
- `Nested Sequence 370`
- `Nested Sequence 371`
- `Nested Sequence 372`
- `Nested Sequence 373`
- `Nested Sequence 374`
- `Nested Sequence 375`
- `Nested Sequence 376`
- `Nested Sequence 377`
- `Nested Sequence 38`
- `Nested Sequence 380`
- `Nested Sequence 381`
- `Nested Sequence 382`
- `Nested Sequence 383`
- `Nested Sequence 384`
- `Nested Sequence 386`
- `Nested Sequence 387`
- `Nested Sequence 40`
- `Nested Sequence 400`
- `Nested Sequence 401`
- `Nested Sequence 403`
- `Nested Sequence 404`
- `Nested Sequence 405`
- `Nested Sequence 406`
- `Nested Sequence 407`
- `Nested Sequence 408`
- `Nested Sequence 409`
- `Nested Sequence 41`
- `Nested Sequence 410`
- `Nested Sequence 411`
- `Nested Sequence 413`
- `Nested Sequence 416`
- `Nested Sequence 417`
- `Nested Sequence 419`
- `Nested Sequence 423`
- `Nested Sequence 43`
- `Nested Sequence 430`
- `Nested Sequence 431`
- `Nested Sequence 432`
- `Nested Sequence 433`
- `Nested Sequence 434`
- `Nested Sequence 435`
- `Nested Sequence 436`
- `Nested Sequence 437`
- `Nested Sequence 438`
- `Nested Sequence 439`
- `Nested Sequence 44`
- `Nested Sequence 440`
- `Nested Sequence 441`
- `Nested Sequence 443`
- `Nested Sequence 444`
- `Nested Sequence 445`
- `Nested Sequence 45`
- `Nested Sequence 48`
- `Nested Sequence 49`
- `Nested Sequence 51`
- `Nested Sequence 53`
- `Nested Sequence 61`
- `Nested Sequence 63`
- `Nested Sequence 64`
- `Nested Sequence 71`
- `Nested Sequence 81`
- `Nested Sequence 83`
- `Nested Sequence 91`
- `Nested Sequence 93`
- `Nested Sequence 94`
- `Poep setup bouwen`
- `Typ setup` *(zelfde lower-case zin ×2 in bron)*
- `Werk plek setup`

### uiteten restaurant (168)
- `168 uiteten restaurant`
- `delen = regel.split(" ", 1)`
- `Restaurant tijd`
- `return resultaten`

### uitkleden (160)
- `135 Naar bed gaan in bed gaan liggen met uitkleden`
- `160 uitkleden`
- `if len(delen) < 2:`
- `Nested Sequence 06`
- `Nested Sequence 10`
- `Nested Sequence 101`
- `Nested Sequence 103`
- `Nested Sequence 107`
- `Nested Sequence 109`
- `Nested Sequence 110`
- `Nested Sequence 130`
- `Nested Sequence 150`
- `Nested Sequence 161`
- `Nested Sequence 163`
- `Nested Sequence 165`
- `Nested Sequence 166`
- `Nested Sequence 167`
- `Nested Sequence 169`
- `Nested Sequence 176`
- `Nested Sequence 190`
- `Nested Sequence 196`
- `Nested Sequence 210`
- `Nested Sequence 216`
- `Nested Sequence 260`
- `Nested Sequence 310`
- `Nested Sequence 316`
- `Nested Sequence 360`
- `Nested Sequence 410`
- `Nested Sequence 416`
- `Nested Sequence 60`
- `Nested Sequence 66`
- `Nested Sequence 67`
- `Theatervoorstelling over de dood uitkleden` *(zelfde lower-case zin ×2 in bron)*
- `uitgekleed` *(zelfde lower-case zin ×2 in bron)*
- `Uitkleden annelie eten opwarmen` *(zelfde lower-case zin ×2 in bron)*
- `Uitkleden en tanden poetsen`

### uitrekenen (138)
- `138 uitrekenen`
- `Film gekenen`
- `Rekenen` *(zelfde lower-case zin ×3 in bron)*
- `uitgekleed` *(zelfde lower-case zin ×2 in bron)*

### vaag plannen (164)
- `164 vaag plannen`
- `Vaag plannen`

### Video referentie doorgestuurd (238)
- `238 Video referentie doorgestuurd`
- `Dag 1 videografiek gemaakt`
- `Video referentie doorgestuurd` *(zelfde lower-case zin ×2 in bron)*

### video's kijken (107)
- `"13:10\tBakfiets plan en kijken hout",`
- `("23:03", "Batterijlaadspecificaties kijken"),`
- `107 video's kijken`
- `Annelie Tanden gepoetst video teruggeken geheel` *(zelfde lower-case zin ×2 in bron)*
- `Batterijlaadspecificaties kijken`
- `Dekenbankmode en de video`
- `Fake morning routine video gemaakt`
- `Film kijken avind getegetn en 4 min met anelie gebeld`
- `Filmpje kijken delerium dacht ik met annelie tot annelie het te eng vond` *(zelfde lower-case zin ×2 in bron)*
- `Pinet video?`
- `Poep video gemaakt`
- `SHORT FORM LEREN video afkijken`
- `Video over lego`
- `Video terug kijken` *(zelfde lower-case zin ×2 in bron)*
- `Video terugkijken` *(zelfde lower-case zin ×2 in bron)*
- `Video zoeken`

### video's Laten zien (190)
- `190 video's Laten zien.`
- `Nested Sequence 06`
- `Nested Sequence 10`
- `Nested Sequence 101`
- `Nested Sequence 103`
- `Nested Sequence 107`
- `Nested Sequence 109`
- `Nested Sequence 110`
- `Nested Sequence 119`
- `Nested Sequence 130`
- `Nested Sequence 150`
- `Nested Sequence 169`
- `Nested Sequence 179`
- `Nested Sequence 190`
- `Nested Sequence 195`
- `Nested Sequence 196`
- `Nested Sequence 197`
- `Nested Sequence 210`
- `Nested Sequence 219`
- `Nested Sequence 290`
- `Nested Sequence 310`
- `Nested Sequence 410`
- `Nested Sequence 419`
- `Nested Sequence 50`
- `Nested Sequence 90`
- `resultaten = []`

### videoberwerking
- `Cr voor videobeeld`
- `Video over lego`
- `Video zoeken`
- `Voorboring gedaan?` *(zelfde lower-case zin ×2 in bron)*
- `Weer wakker` *(zelfde lower-case zin ×2 in bron)*

### Visualiseren Edit (131)
- `131. Visualiseren Edit`
- `Dag  edit` *(zelfde lower-case zin ×2 in bron)*
- `Dag edit` *(zelfde lower-case zin ×12 in bron)*
- `Dag edit en rekenprobleem chstgpt` *(zelfde lower-case zin ×2 in bron)*
- `Dier? edit tijd lijst ligt open dus ik denk dag edit` *(zelfde lower-case zin ×2 in bron)*
- `Edit`
- `Edit van de dag`
- `Geinstaleerd voor de edit sessie`
- `Instaleren les 2`
- `Sequence Height`
- `Visual Curve Editor`
- `Visualiseren edit` *(zelfde lower-case zin ×6 in bron)*
- `Visualiseringsvideos edit`
- `Visualistaie edit` *(zelfde lower-case zin ×2 in bron)*

### visualiseren filmen (74)
- `74 visualiseren filmen`
- `Aanrecht glinster filmen` *(zelfde lower-case zin ×3 in bron)*
- `Anti-flicker Filter`
- `Croissant tekeningen filmen`
- `Dansen in de keuken filmen`
- `Film`
- `Instaleren les 2`
- `Noodles chappen en filmen ervan`
- `Pagga en filmen`
- `visualiseringsvideos filmen`

### Vlooienmars tegenkomen op onze kat (210)
- `210 Vlooienmars tegenkomen op onze kat`
- `Vlooienmars onderzoekenen bespreken met isa` *(zelfde lower-case zin ×2 in bron)*
- `Vlooienmars tegenkomen op onze kat` *(zelfde lower-case zin ×2 in bron)*

### Voortgang posten (243)
- `243 Voortgang posten`
- `Voorboring gedaan?` *(zelfde lower-case zin ×2 in bron)*
- `Voortgang posten pillen en cola` *(zelfde lower-case zin ×2 in bron)*

### Vormontwikkeling (66)
- `66 Vormontwikkeling`
- `Transition Timing`

### Vraag aan docent (184)
- `184. Vraag aan docent`
- `Flesje gevuld en vraag aan docent`
- `Klaargaan zitten typen`

### vuilnis wegbrengen (215)
- `215 vuilnis wegbrengen`
- `Bankkussens weer er in gedaan` *(zelfde lower-case zin ×2 in bron)*
- `spullen wegbrengen`
- `Vuilnis wegbrengen` *(zelfde lower-case zin ×2 in bron)*

### vuilniszak in prullenbak (228)
- `228`
- `228 vuilniszak in prullenbak`
- `vuilniszak` *(zelfde lower-case zin ×2 in bron)*

### wachten (199)
- `199 wachten`
- `92 wachten`
- `Lopen wachten annelie` *(zelfde lower-case zin ×2 in bron)*
- `wachten`
- `Wachten op eten kletsen met isa`

### wachten (92)
- `199 wachten`
- `92 wachten`
- `Lopen wachten annelie` *(zelfde lower-case zin ×2 in bron)*
- `wachten`
- `Wachten op eten kletsen met isa`
- `Wakker 2`

### Was eruit in en nieuwe was erin (208)
- `# Bereken de resultaten met de nieuwe afrondingen`
- `208 Was eruit in en nieuwe was erin`
- `Alles opgeruimt en weer aangekleed`
- `En wat je in Premiere Pro invult is:`
- `Was er uit in en nieuwe was er in` *(zelfde lower-case zin ×5 in bron)*

### was ophangen
- `Apa bronnen` *(zelfde lower-case zin ×3 in bron)*
- `Gekletst met mees over hoe berlijn was`
- `Naar huisgelopen en broodje gemaakt en annelie gebveld heel even met de vraag of broodje lekker was`
- `Soep opgewarmt`
- `Spiegel uit het frame gehaald en was opgehangen twee keer kant a djiggy dje geluoisyterd`
- `Was  van lijn af` *(zelfde lower-case zin ×2 in bron)*
- `Was in machine` *(zelfde lower-case zin ×2 in bron)*
- `Was opgehangen` *(zelfde lower-case zin ×6 in bron)*
- `Was ophangen filmend`
- `was ophangen.mp4`

### water drinken (186)
- `186 water drinken,`
- `Nested Sequence 186`
- `Net wakker door wekker`
- `Plassen water drinken`

### water vullen (170)
- `170 water vullen,`
- `Nested Sequence 01`
- `Nested Sequence 06`
- `Nested Sequence 10`
- `Nested Sequence 101`
- `Nested Sequence 102`
- `Nested Sequence 103`
- `Nested Sequence 104`
- `Nested Sequence 105`
- `Nested Sequence 107`
- `Nested Sequence 108`
- `Nested Sequence 109`
- `Nested Sequence 110`
- `Nested Sequence 117`
- `Nested Sequence 120`
- `Nested Sequence 127`
- `Nested Sequence 130`
- `Nested Sequence 140`
- `Nested Sequence 150`
- `Nested Sequence 157`
- `Nested Sequence 167`
- `Nested Sequence 170`
- `Nested Sequence 171`
- `Nested Sequence 173`
- `Nested Sequence 174`
- `Nested Sequence 175`
- `Nested Sequence 176`
- `Nested Sequence 177`
- `Nested Sequence 178`
- `Nested Sequence 179`
- `Nested Sequence 187`
- `Nested Sequence 190`
- `Nested Sequence 197`
- `Nested Sequence 210`
- `Nested Sequence 217`
- `Nested Sequence 27`
- `Nested Sequence 271`
- `Nested Sequence 272`
- `Nested Sequence 277`
- `Nested Sequence 278`
- `Nested Sequence 281`
- `Nested Sequence 287`
- `Nested Sequence 310`
- `Nested Sequence 317`
- `Nested Sequence 370`
- `Nested Sequence 41`
- `Nested Sequence 410`
- `Nested Sequence 417`
- `Nested Sequence 441`
- `Nested Sequence 50`
- `Nested Sequence 51`
- `Nested Sequence 57`
- `Nested Sequence 60`
- `Nested Sequence 61`
- `Nested Sequence 67`
- `Nested Sequence 70`
- `Nested Sequence 71`
- `Nested Sequence 72`
- `Nested Sequence 77`
- `Nested Sequence 78`
- `Nested Sequence 80`
- `Nested Sequence 81`
- `Water vullen` *(zelfde lower-case zin ×2 in bron)*
- `Yt en water vullen`

### wateren
- `2 ijsjes gegeten en wateren` *(zelfde lower-case zin ×2 in bron)*
- `25 plantjes wateren`
- `Adjustments`
- `Feather`
- `Plantjes wateren` *(zelfde lower-case zin ×2 in bron)*
- `Pluk wateren`
- `Poepen en wateren` *(zelfde lower-case zin ×2 in bron)*
- `Sharpen`
- `wakker` *(zelfde lower-case zin ×8 in bron)*
- `Wakker 2`
- `Wakker2`
- `wakkertwee`
- `wateren` *(zelfde lower-case zin ×4 in bron)*
- `Wateren Glas opruimen` *(zelfde lower-case zin ×2 in bron)*
- `wateren kletsen met annelie en mees annelie doei gezegt`
- `Wateren verfilmen` *(zelfde lower-case zin ×2 in bron)*
- `wateren.mp4`
- `Whites`

### wekkernegeren
- `eenwieler aanemen`
- `Half wakker worden`
- `Wakker banaanmethylfenidaaat`
- `Wakker bannanmythik`
- `WAKKER maar ook al aangekleed`
- `Wakker weer`
- `wakkertwee`
- `wakkerweer` *(zelfde lower-case zin ×2 in bron)*
- `Weer ogen openen`
- `Weer wakker` *(zelfde lower-case zin ×2 in bron)*
- `Weer wakker dus geslapen`
- `Weer wakker geworden`
- `wekker` *(zelfde lower-case zin ×2 in bron)*
- `Wekker negeren`
- `wekkernegeren.mp4`

### Wie gesetup (52)
- `52. Wie gesetup`
- `Werk plek setup`
- `Wii gesetupt`
- `Wii setup`

### wiel weer op fiets zetten (161)
- `161 wiel weer op fiets zetten`
- `Wiel er weer op draaien`

### wii party
- `Input`
- `Intensity`
- `Opacity`
- `Wii cotroller opgehaald`
- `Wii party`
- `Wii party met isa en piemelmees`
- `wii party.mp4`

### wii poppetje maken (174)
- `174 wii poppetje maken`
- `Wii poppetje maken`

### wii spellen opgezocht (55)
- `55 wii spellen opgezocht,`
- `Aangekleed wii spellen opgezocht`
- `Wii cotroller opgehaald`

### witvlak
- `Blacks`
- `Tint Balance`
- `White Balance`
- `Whites`
- `wit vlak.mp4`
- `witvlak.mp4`

### worstjes gegeten (43)
- `"19:17\tBestanden gegeten en gelachen",`
- `"21:30\tSoep Gegeten en veel gelachen",`
- `3 broodje gegeten en mees annelie gekletst`
- `43 worstjes gegeten`
- `Broodje gegeten` *(zelfde lower-case zin ×3 in bron)*
- `Broodje Gegeten in ieder geval spullen gepakt. En voor de rest ?`
- `Broodje gegeten melk gedronken`
- `Chocopastabroodjes gegeten` *(zelfde lower-case zin ×2 in bron)*
- `gegeten`
- `Gegeten in park`
- `Nested Sequence 103`
- `Nested Sequence 113`
- `Nested Sequence 130`
- `Nested Sequence 131`
- `Nested Sequence 133`
- `Nested Sequence 163`
- `Nested Sequence 173`
- `Nested Sequence 203`
- `Nested Sequence 204`
- `Nested Sequence 223`
- `Nested Sequence 224`
- `Nested Sequence 23`
- `Nested Sequence 230`
- `Nested Sequence 232`
- `Nested Sequence 233`
- `Nested Sequence 234`
- `Nested Sequence 235`
- `Nested Sequence 236`
- `Nested Sequence 237`
- `Nested Sequence 238`
- `Nested Sequence 241`
- `Nested Sequence 243`
- `Nested Sequence 246`
- `Nested Sequence 248`
- `Nested Sequence 249`
- `Nested Sequence 253`
- `Nested Sequence 254`
- `Nested Sequence 263`
- `Nested Sequence 264`
- `Nested Sequence 273`
- `Nested Sequence 274`
- `Nested Sequence 283`
- `Nested Sequence 284`
- `Nested Sequence 293`
- `Nested Sequence 30`
- `Nested Sequence 300`
- `Nested Sequence 301`
- `Nested Sequence 302`
- `Nested Sequence 304`
- `Nested Sequence 305`
- `Nested Sequence 306`
- `Nested Sequence 308`
- `Nested Sequence 31`
- `Nested Sequence 310`
- `Nested Sequence 311`
- `Nested Sequence 313`
- `Nested Sequence 316`
- `Nested Sequence 317`
- `Nested Sequence 32`
- `Nested Sequence 320`
- `Nested Sequence 321`
- `Nested Sequence 322`
- `Nested Sequence 323`
- `Nested Sequence 324`
- `Nested Sequence 325`
- `Nested Sequence 326`
- `Nested Sequence 327`
- `Nested Sequence 328`
- `Nested Sequence 33`
- `Nested Sequence 330`
- `Nested Sequence 331`
- `Nested Sequence 332`
- `Nested Sequence 333`
- `Nested Sequence 334`
- `Nested Sequence 335`
- `Nested Sequence 336`
- `Nested Sequence 337`
- `Nested Sequence 338`
- `Nested Sequence 34`
- `Nested Sequence 340`
- `Nested Sequence 341`
- `Nested Sequence 343`
- `Nested Sequence 344`
- `Nested Sequence 345`
- `Nested Sequence 346`
- `Nested Sequence 347`
- `Nested Sequence 35`
- `Nested Sequence 350`
- `Nested Sequence 352`
- `Nested Sequence 353`
- `Nested Sequence 354`
- `Nested Sequence 355`
- `Nested Sequence 357`
- `Nested Sequence 358`
- `Nested Sequence 36`
- `Nested Sequence 360`
- `Nested Sequence 361`
- `Nested Sequence 362`
- `Nested Sequence 363`
- `Nested Sequence 364`
- `Nested Sequence 365`
- `Nested Sequence 367`
- `Nested Sequence 368`
- `Nested Sequence 37`
- `Nested Sequence 370`
- `Nested Sequence 371`
- `Nested Sequence 372`
- `Nested Sequence 373`
- `Nested Sequence 374`
- `Nested Sequence 375`
- `Nested Sequence 376`
- `Nested Sequence 377`
- `Nested Sequence 38`
- `Nested Sequence 380`
- `Nested Sequence 381`
- `Nested Sequence 382`
- `Nested Sequence 383`
- `Nested Sequence 384`
- `Nested Sequence 386`
- `Nested Sequence 387`
- `Nested Sequence 40`
- `Nested Sequence 400`
- `Nested Sequence 401`
- `Nested Sequence 403`
- `Nested Sequence 404`
- `Nested Sequence 405`
- `Nested Sequence 406`
- `Nested Sequence 407`
- `Nested Sequence 408`
- `Nested Sequence 409`
- `Nested Sequence 41`
- `Nested Sequence 410`
- `Nested Sequence 411`
- `Nested Sequence 413`
- `Nested Sequence 416`
- `Nested Sequence 417`
- `Nested Sequence 419`
- `Nested Sequence 423`
- `Nested Sequence 43`
- `Nested Sequence 430`
- `Nested Sequence 431`
- `Nested Sequence 432`
- `Nested Sequence 433`
- `Nested Sequence 434`
- `Nested Sequence 435`
- `Nested Sequence 436`
- `Nested Sequence 437`
- `Nested Sequence 438`
- `Nested Sequence 439`
- `Nested Sequence 44`
- `Nested Sequence 440`
- `Nested Sequence 441`
- `Nested Sequence 443`
- `Nested Sequence 444`
- `Nested Sequence 445`
- `Nested Sequence 45`
- `Nested Sequence 48`
- `Nested Sequence 49`
- `Nested Sequence 53`
- `Nested Sequence 63`
- `Nested Sequence 64`
- `Nested Sequence 83`
- `Nested Sequence 93`
- `Nested Sequence 94`
- `Noodles gegeten en met isa gekletst`
- `Pauze Gekletst en salade gegeten`
- `Short story geschreven`
- `Soep Gegeten en veel gelachen`
- `Worstjes gegeten en gekletst met isa`

### yoghurt eten
- `HDR White`
- `ontbeten`
- `Ontbeten en cr`
- `Source Text`
- `yoghurt eten.mp4`
- `Yoghurt gegeten`
- `youtubetijdsblip`

### zalf smeren (191)
- `191 zalf smeren`
- `Nested Sequence 291`
- `Nested Sequence 91`
- `Zalf gesmeerd`
- `Zalf smeren` *(zelfde lower-case zin ×2 in bron)*

### zingen over de dood (122)
- `122 zingen over de dood`
- `In de buurt rondlopen barren in en zingen over de dood`
- `Net wakker door wekker`

### zoenen (172)
- `172 zoenen`
- `Annelie zoenen`

### Zondutje (46)
- `46 Zondutje`
- `dutje`
- `In de zon dutje`

---

## Nog niet duidelijk gekoppeld (sample)
- `"00:17\tCr yt",` (×1)
- `"10:24\tcr",` (×1)
- `"18:04\tNiks?",` (×1)
- `"18:35\tPraat en ontbijtbeeld gemaakt",` (×1)
- `"19:21\tRichting de voordeur",` (×1)
- `"19:58\tNaar huis en thuiskomen",` (×1)
- `"20:17\tgekookt",` (×1)
- `"23:33\tBESTANDMANAGEMENT",` (×1)
- `"2:22\tcr",` (×1)
- `"9:15\tWakker",` (×1)
- `"Activiteit": activiteit,` (×1)
- `"Eindtijden": ", ".join(data["eindtijden"])` (×1)
- `"Premier Waarde": str(premier_totaal).replace(".", ","),` (×1)
- `"Procent": str(procent_totaal).replace(".", ","),` (×1)
- `"Totaal Duur (min)": totaal_duur,` (×1)
- `# Bereken de dubbele activiteiten` (×1)
- `# correctie over middernacht` (×2)
- `# Duur` (×2)
- `# eindtijd | activiteit | duur (min) | procent | premier waarde` (×1)
- `# Filter alleen activiteiten die meerdere keren voorkomen` (×1)
- `# Input: lijst van regels met eindtijd en activiteit` (×1)
- `# Splits de regel in eindtijd en activiteit` (×1)
- `# Tweede tabel: dubbele activiteiten` (×1)
- `# Voorbeeldgebruik:` (×1)
- `("10:58", "Zelf Wakker eigen wekker negeren ook voor beeld dan baterham peerpil"),` (×1)
- `("12:30", "Vertrek met auto"),` (×1)
- `("18:00", "Naar ouders huis met auto weer en liedjes lusiteren"),` (×1)
- `("20:41", "Naar huis gefietst"),` (×1)
- `("22:47", "cr"),` (×1)
- `("23:17", "Ineens yt"),` (×1)
- `("23:45", "Niks?"),` (×1)
- `1 uur 3 min` (×1)
- `1 uur 35 min` (×1)
- `1.mp4` (×1)
- `10` (×1)
- `10.mp4` (×1)
- `100.mp4` (×1)
- `101.mp4` (×1)
- `101.mp4.mov` (×1)
- `102.mp4` (×1)
… *en 413 meer*
