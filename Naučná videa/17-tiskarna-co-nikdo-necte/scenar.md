# 17 · Tiskárna, co nikdo nečte / The printer nobody reads – scénář

**Stav:** ✏️ text schválen, hlasy v 5 jazycích namluvené přes Namluvit; snímky K01–K12 dodány (K12 nová verze, původní v K12-puvodni.jpg; K04 s návštěvníkem ponechán), klipy V1, V2, V4 hotové; V3, V5, V6 na výšku dodány (vodorovné zálohy `*-horizontalni.mp4`); V3 má v 7.–8. s prolínačku do koncového snímku – při skládání střih; zbývá V7, V8

**Postup obrazu** jako u dílu 09: klíčové snímky (obrázky) → videoklipy v Gemini/Flow → hlas z ElevenLabs → složení s popisky a ukazatelem průběhu.

## Myšlenka

**AI je tiskárna, která nikdy nepřestane tisknout.** Dřív jsi napsal pár stránek a každou sis přečetl. Dnes stiskneš tlačítko a za hodinu je stránek víc než dřív za měsíc.

- Stránek přibývá rychleji, než je kdokoli stihne přečíst – a lidé stejně chtějí jen krátkou odpověď.
- Někde ve stohu je chyba a zní stejně přesvědčivě jako všechno ostatní.
- Text napsala AI, ale podepisuješ ho ty – odpovědnost zůstává tobě.
- **Řešení:** nech stroj kontrolovat stroj (testy, kontrolní výpočty, druhý model) a to podstatné si přečti sám (čísla, rozhodnutí, cokoli, pod co se podepíšeš).

**Pointa:** Tisknout umí AI. Ručíš stále ty.

**Vychází z:** [Část druhá, kap. 1 Nikdo to nečte](../../Část%20druhá/kapitoly/01-nikdo-to-necte.md) a [Část třetí, kap. 2 Až 42 lidí](../../Část%20třetí/kapitoly/02-az-42-lidi.md) a [kap. 9 Konec období](../../Část%20třetí/kapitoly/09-konec-obdobi.md) („lidé nestíhají ověřovat“); na stejnou otázku se ptali i recenzenti třetího dílu (kdo ty stránky ověřil?).

## Mluvený text

Texty pro hlas jsou v [`texty.md`](texty.md) (finální znění autora z 6. 12. 2026, česky + 4 překlady).

## Popisky v obraze

Krátké popisky přes video (Inter, záře, ukazatel průběhu); hlavní bíle, doplněk tyrkysově (AI, řešení) nebo oranžově (problém). Ostatní jazyky doplním při skládání do `zdroj/make.py`.

| Scéna | 🇨🇿 | 🇬🇧 |
|---|---|---|
| 1 | Pár stránek denně · každou sis přečetl a promyslel | A few pages a day · read and thought over |
| 2 | AI = tiskárna · hodina > měsíc | AI = a printer · an hour > a month |
| 3 | Nikdo to nestíhá číst · chtějí krátkou odpověď | Nobody can keep up · they want a short answer |
| 4 | Někde je chyba · zní přesvědčivě | There's a mistake · it sounds convincing |
| 5 | Podepíšeš, co jsi nečetl · chybu pak těžko najdeš | You sign what you haven't read · the mistake is hard to find later |
| 6 | Aspoň stroj kontroluje stroj · testy, výpočty, druhý model | A machine checks the machine · tests, calculations, a second model |
| 7 | To podstatné čti sám · čísla, rozhodnutí, podpis | Read what matters · numbers, decisions, signature |
| 8 | AI tiskne · ručíš ty | AI prints · you vouch |

## Klíčové snímky – prompty pro generování obrázků

**Postup pro konzistenci (Gemini, Nano Banana):**

1. Vygeneruj **K01** a vyber nejlepší variantu – určí vzhled celého videa (pracovna, postava, světlo).
2. Každý další snímek generuj **s přiloženým předchozím snímkem** (u K09 a K11 přilož i K01 kvůli postavě). Prompty jsou psané jako úprava přiloženého obrázku.
3. Formát vždy **9:16**. Žádný čitelný text v obraze – stránky mají jen neurčité šedé řádky (popisky přidáme až při skládání).

**Vizuální kód:** svítí jen **AI = tyrkysová tiskárna** (barva série) a později **tyrkysový kontrolní stroj**. **Chyba = oranžová záře.** Postava má vždy **hořčicově žlutý pletený svetr, tmavě zelenou čepici a kulaté brýle**, je to zavalitá „plastelínová“ figurka, obličej spíš z profilu nebo skloněný.

**Společný styl** (je v K01, K09 a K11; u ostatních ho drží přiložený obrázek):

> Vertical 9:16 frame. Stylized 3D animated-film look: soft, slightly clay-like materials, gently rounded shapes, rich but natural colors. Warm late-afternoon golden sunlight through a tall window on the left, sky outside fading into deep violet-blue, soft cinematic depth of field. No readable text, no letters, no logos, no watermark.

### Dřív – pár stránek

**K01 · Pár stránek** (scéna 1)

```
Vertical 9:16 frame. Stylized 3D animated-film look: soft, slightly clay-like materials, gently rounded shapes, rich but natural colors. Warm late-afternoon golden sunlight through a tall window on the left, sky outside fading into deep violet-blue, soft cinematic depth of field. No readable text, no letters, no logos, no watermark.

A small cozy study: a sturdy wooden desk under the tall window, bookshelves along the back wall, a green desk lamp, a worn rug, a door on the right. At the desk sits a stocky clay-style writer in a mustard-yellow knitted sweater, a dark green beanie and round glasses, seen in three-quarter view from behind. On the desk: an old mechanical typewriter and a small, neat stack of just a few sheets of paper. The writer holds one sheet up in the light and reads it attentively. Paper sheets show only faint grey lines, no readable text. Camera at eye level, the desk in the lower half of the frame.
```

### AI – tiskárna

**K02 · Tlačítko** (začátek scény 2) – přilož K01

```
Edit the attached image. Keep exactly the same study, style, lighting, camera and the same writer. Change only this: the typewriter is gone; in its place stands a compact, rounded retro-futuristic printing machine that glows soft turquoise-cyan from inside, with a big round button on top. The writer's finger presses the button and the first two sheets are sliding out of the machine. The cyan machine is the only glowing element in the scene. Vertical 9:16, no readable text.
```

**K03 · Chrlí stránky** (konec scény 2) – přilož K02

```
Edit the attached image. Same study, style, lighting and camera. The glowing turquoise-cyan machine is now pouring out a continuous stream of sheets that fly through the air like a waterfall; first piles of paper are forming on the desk and on the floor. The writer leans back in the chair in surprise, hands raised. Sheets show only faint grey lines. Vertical 9:16, no readable text.
```

**K04 · Hory papíru** (konec scény 3) – přilož K03

```
Edit the attached image. Same study and style, camera pulled back so the whole room fits the vertical frame. The room is now full of towering stacks of paper reaching the ceiling, with narrow paths between them; the glowing turquoise-cyan machine is still printing on the desk. The writer stands small among the stacks holding a single sheet. In the open door on the right a visitor in a grey coat leans in impatiently and taps on a wristwatch. Vertical 9:16, no readable text.
```

### Chyba ve stohu

**K05 · Jedna stránka svítí** (začátek scény 4) – přilož K04

```
Using the attached image for style and light, create a close-up of the side of one tall paper stack: hundreds of identical sheet edges filling the frame, the study softly blurred behind. Exactly one sheet in the middle of the stack glows faintly orange from the inside – otherwise it looks exactly like all the others. Shallow depth of field. Vertical 9:16, no readable text.
```

**K06 · Vytažená chyba** (konec scény 4) – přilož K05

```
Edit the attached image. Same close-up. The writer's hand (mustard-yellow knitted sleeve) has pulled the orange-glowing sheet halfway out of the stack. On the sheet, among faint grey lines, a few tiny glowing orange specks sit on one line. Everything else unchanged. Vertical 9:16, no readable text.
```

### Podpis

**K07 · Razítko nad stohem** (začátek scény 5) – přilož K04

```
Using the attached image for style, lighting and the writer, show the writer standing at the desk in front of one gigantic paper stack that towers far above the head. The writer holds a heavy wooden rubber stamp raised above the top sheet, hesitating. The glowing turquoise-cyan machine hums quietly on the side of the desk. Camera low, looking slightly up at the stack. Vertical 9:16, no readable text.
```

**K08 · Váhání** (konec scény 5) – přilož K07

```
Edit the attached image. Same scene and camera, a moment later: the writer has set the stamp down beside the stack without using it and stands upright, arms crossed, looking at the giant stack thoughtfully. The long shadow of the stack falls across the writer. Vertical 9:16, no readable text.
```

### Řešení – stroj kontroluje stroj

**K09 · Kontrolní stroj** (začátek scény 6) – přilož K04 a K01

```
Vertical 9:16 frame. Stylized 3D animated-film look: soft, slightly clay-like materials, gently rounded shapes, rich but natural colors. Warm late-afternoon golden sunlight through a tall window on the left, sky outside fading into deep violet-blue, soft cinematic depth of field. No readable text, no letters, no logos, no watermark.

The same study and the same writer as in the attached images. Next to the glowing turquoise-cyan printing machine now stands a second machine, also glowing turquoise-cyan: a small conveyor belt passing under a row of round scanning lenses. Sheets travel from the printer along the belt under the lenses. Most sheets continue into a neat tray; a few sheets that glow orange are being pushed off the belt into a separate small tray. The writer watches from the side with hands in the sweater pockets. Vertical 9:16, no readable text.
```

**K10 · Uklizeno** (konec scény 6) – přilož K09

```
Edit the attached image. Same study and camera, some time later: the towering stacks are gone; the paper is now in tidy boxes on the shelves. The conveyor and the printer glow softly. The small tray holds a handful of orange-glowing sheets. The writer stands next to it, relieved, holding one of the orange sheets. Vertical 9:16, no readable text.
```

### To podstatné čti sám

**K11 · Čtení podstatného** (scéna 7) – přilož K10 a K01

```
Vertical 9:16 frame. Stylized 3D animated-film look: soft, slightly clay-like materials, gently rounded shapes, rich but natural colors. Warm late-afternoon golden sunlight through a tall window on the left, sky outside fading into deep violet-blue, soft cinematic depth of field. No readable text, no letters, no logos, no watermark.

The same study and the same writer as in the attached images. Evening: the green desk lamp is on. The writer sits at the desk and carefully reads a thin folder of just a few sheets, a pencil in hand, making a small mark in the margin. Behind, the tidy boxes on the shelves and the softly glowing turquoise-cyan machines are slightly out of focus. Calm, focused mood. Vertical 9:16, no readable text.
```

**K12 · Podpis** (scéna 8) – první verze se nepovedla (téměř stejná jako K11, lampa splývá s kontrolním strojem). Nová verze jako detail – přilož K11 a K01:

```
Using the attached images for style, lighting and the writer, create a close-up from slightly above and to the side: the writer's hands in mustard-yellow knitted sleeves rest on the wooden desk and sign a single sheet lying on top of a thin closed folder with a fountain pen, one calm, confident stroke. The green desk lamp casts warm golden light from the left. In the softly blurred background only the turquoise-cyan printer glows faintly; no other machines in frame. Vertical 9:16, no readable text.
```

Původní prompt (nepoužit):

```
Edit the attached image. Same scene and camera. The writer has closed the folder and signs the last sheet with a fountain pen, calm and confident. The turquoise-cyan printer in the background has gone quiet, glowing softly. Warm, golden lamplight. Vertical 9:16, no readable text.
```

## Videoklipy – návrh promptů pro Gemini / Flow

Klip = přechod mezi dvěma klíčovými snímky (začátek → konec), 9:16, 8 s; do délky scény ho pak zrychlíme nebo zpomalíme. Klipy s jedním snímkem jdou v aplikaci Gemini, se začátkem i koncem ve Flow (Video → Frames → start / end frame; případně Veo 3.1).

Do každého promptu patří závěr: *No dialogue, no voiceover, no music, no on-screen text or subtitles. Ambient room sound only.*

| Klip | Snímky | Prompt |
|---|---|---|
| V1 | K01 | The writer slowly types a few lines on the old typewriter, pulls the sheet out, reads it in the window light and places it carefully on the small neat stack. Calm, unhurried pace, static camera at eye level. |
| V2 | K02 → K03 | The writer presses the big button; the turquoise-cyan machine lights up brighter and starts printing, slowly at first, then faster and faster until sheets pour out in a flying stream and pile up on the desk and the floor. The writer leans back in surprise. Static camera. |
| V3 | K03 → K04 | Time-lapse: the paper piles grow into towering stacks that reach the ceiling while the camera slowly pulls back to show the whole room; at the end a visitor appears in the doorway and impatiently taps a wristwatch. |
| V4 | K05 → K06 | Slow push-in along the side of the paper stack; one sheet in the middle starts glowing faintly orange; the writer's hand reaches in and pulls it halfway out, revealing tiny glowing orange specks on one line. Shallow depth of field. |
| V5 | K07 → K08 | The writer raises the heavy stamp above the giant stack, hesitates, slowly lowers it and sets it down unused beside the stack, then stands upright and crosses the arms, looking up at the stack. Low camera, slow and thoughtful. |
| V6 | K09 → K10 | The conveyor runs: sheets glide under the glowing scanning lenses; orange-glowing sheets are pushed off into the small tray; in a time-lapse the towering stacks shrink and the paper ends up in tidy boxes on the shelves. The writer picks one orange sheet from the tray, relieved. |
| V7 | K11 | The writer reads the thin folder carefully, turns a page, pauses, and makes a small pencil mark in the margin. Lamp light, very calm, static camera with a slight slow push-in. |
| V8 | K12 (nový) | Close-up: the fountain pen moves across the sheet in one calm, confident signature; the hand lifts the pen and closes the folder; in the blurred background the turquoise-cyan printer dims to a soft glow. Warm lamplight, static camera, slow gentle push-in. |

## Složení

1. Snímky do `obrazky/` (K01.jpg … K12.jpg), klipy do `klipy/` (V1.mp4 … V8.mp4).
2. Hlas přes workflow Namluvit (Kuba / George / Brian C / Viraj / Zozo) z `texty.md` → `zvuk/`.
3. Skládání jako u dílu 09 (`zdroj/make.py`): klip scény se přizpůsobí délce řeči, přidají se popisky, ukazatel průběhu a hlas; zvuk klipů se nepoužívá.

---

[← Naučná videa](../README.md)
