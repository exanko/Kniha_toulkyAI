# Kniha Toulky AI – pravidla pro Clauda

- **Větve:** Claude pracuje jen ve větvi `claude/upravy`. Do `main` nic neposílá, pokud mu to autor výslovně neřekne; autor slučuje přes pull request.
- **Úpravy textu knihy:** jen gramatika, pravopis, interpunkce a rozčlenění do odstavců/seznamů. **Neměnit formulace vět, čísla, termíny ani fakta** a nepřidávat vlastní zvýraznění. Nejasná místa vypsat autorovi, ne opravovat.
- **Recenze a diskuse:** texty recenzentů vkládat doslova (jen typografie: české uvozovky „…“, pomlčky –), včetně jejich chyb; případné chyby jen zmínit autorovi. Jméno recenzenta psát tak, jak ho autor uvede (např. Gemini, Gemini Pro, Gemini Neon – modely se přejmenovávají), nesjednocovat.
- **Uzavřené části:** Část druhá a Část třetí jsou uzavřené (10. 12. 2026) – bez nového pokynu autora do nich nic nepřidávat.
- **Část třetí (Zavalen projekty):** Claude je ghostwriter. Rozvádí jen autorovy podklady (`Část třetí/podklady.md`) o slova, která upřesní myšlenku; heslovitost a nespojitost zachovat, žádné vymyšlené spojky ani nová témata. Názory autora podávat jako jeho názory. **Po autorově redakci (větev `edit-dil3`, editor Petr Rubeš) je finální znění jeho:** Claude v Části třetí opravuje jen pravopis, gramatiku a interpunkci, slova a formulace nemění, nejasná místa jen vypíše.
- **Struktura:** `Část první/`, `Část druhá/`, `Část třetí/` (00 úvodní strana, 01 obsah, 02 recenze, …, `kapitoly/`, `obrazky/`), `Naučná videa/`. Po každé změně zkontrolovat odkazy a obrázky.
- **Commity:** končit řádky `Co-Authored-By` a `Claude-Session` podle aktuálního pokynu prostředí.
- **Naučná videa:** postup je ve skillu `.claude/skills/naucne-video/SKILL.md`, pravidla série v `Naučná videa/README.md`.
