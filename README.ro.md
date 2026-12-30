# Photo Archive Shrinker: micșorează un folder cu poze JPG, cu anulare

![O fotografie veche cu un scuter, în fața cuvintelor Photo Archive](images/banner.png)

[English](README.md) · [中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · [Español](README.es.md) · [العربية](README.ar.md) · [Français](README.fr.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · **Română**

Photo Archive Shrinker face pozele JPG deja livrate de aproximativ trei ori mai mici, ca arhiva să ocupe mai puțin. Folosește codorul jpegli de la Google, pe PC-ul tău cu Windows. Păstrează dimensiunea în pixeli, EXIF-ul, notele și profilul de culoare, iar fiecare original e mutat într-un folder separat.

<p align="center">
<a href="../../releases/latest/download/PhotoArchiveShrinker.zip"><img src="https://img.shields.io/badge/Download_for_Windows_%28ZIP%29-7A6A00?style=for-the-badge&logoColor=white" alt="Descarcă pentru Windows (ZIP)" height="46"></a>
&nbsp;
<a href="https://buy.stripe.com/5kQ8wQ01hbys7MVbGQ5wI01"><img src="https://img.shields.io/badge/Leave_a_tip-635BFF?style=for-the-badge&logo=stripe&logoColor=white" alt="Lasă un bacșiș" height="46"></a>
</p>

**De ce asta**

- **Anulare pentru tot folderul**: originalele sunt mutate deoparte, iar o comandă le aduce înapoi
- **Rapid și mic**: de 1,6 ori mai rapid decât Caesium la testul meu, cu fișiere cu 10% mai mici la o calitate măsurată aproape egală
- **Sigur din start**: întâi simulează și păstrează datele EXIF

> [!NOTE]
> **Versiune timpurie (0.1).** Compară câteva mostre la 100% înainte să micșorezi o arhivă întreagă.

![Demo: Photo Archive Shrinker](images/demo.gif)

## Ce s-a testat

| Configurație | Rezultat |
| --- | --- |
| 90 de poze editate, Nikon Z 6II, 24 de megapixeli | Din 0,75 GB au rămas 0,20 GB, în 14 secunde. Metadatele au fost aceleași, iar anularea a readus fișiere identice. |
| 36.606 poze livrate, cu scriptul meu mai vechi și aceleași setări de codare | Din 148,7 GB au rămas 39,4 GB, fără erori |
| Poze de la alte aparate | Netestat |

## Ce face

- Găsește JPG-urile salvate la calitate foarte mare, în toate subfolderele.
- Le salvează din nou la calitatea 80. Când le-am comparat la 100%, diferența era foarte greu de văzut.
- Sare peste pozele deja mici, așa că a doua rulare nu le comprimă încă o dată.
- Sare peste fișierele stricate, pozele cu mișcare (motion photo) și cele care nu ar scădea cu cel puțin 10%.

## Cerințe și dependențe

| Ce | Obligatoriu? | De unde îl iei |
| --- | --- | --- |
| Windows 10 / 11 | Da | Testat pe Windows 11 |
| cjpegli 0.11.2 | Da | Inclus în ZIP. Pentru rulare din sursă, `get-cjpegli.ps1` îl descarcă din versiunea oficială libjxl (52 MB). |
| Spațiu liber | Da | Cam o treime din mărimea pozelor, până ștergi originalele |
| Python 3.11+ | Nu | Doar ca să rulezi codul: Python 3.11 sau mai nou. ZIP-ul nu are nevoie de el. |

## Pornire rapidă

![Patru pași: compari, simulezi, micșorezi, anulezi](images/steps.png)

1. Descarcă ZIP-ul, dezarhivează-l și deschide **shrink.exe**.
2. Trage folderul cu poze în fereastră și apasă Enter. Prima numărătoare nu schimbă nimic.
3. Scrie `YES` ca să micșorezi pozele.
4. Verifică rezultatul. Când ești mulțumit, șterge tu folderul `_originals`: abia atunci se eliberează spațiul.

## Ce îți protejează datele

- Originalele sunt mutate în `<folder>_originals`. Unealta nu le șterge niciodată.
- `--undo` le pune la loc. O poză editată după micșorare rămâne neatinsă.
- Poți opri oricând și rula din nou, ca să continui.
- Nimic nu se încarcă pe internet.

## Linia de comandă

```powershell
git clone https://github.com/johhhnny-sins/photo-archive-shrinker
cd photo-archive-shrinker
powershell -ExecutionPolicy Bypass -File get-cjpegli.ps1
py shrink.py "D:\Photos\Wedding" --sample 5
py shrink.py "D:\Photos\Wedding"
py shrink.py "D:\Photos\Wedding" --run --exclude "album|print"
py shrink.py "D:\Photos\Wedding" --undo
```

## Folosire cu Claude Code, Codex sau alt AI din terminal

[`AGENTS.md`](AGENTS.md) îi spune agentului cum să lucreze în siguranță. Deschide unealta în folderul clonat și lipește:

> Citește AGENTS.md. Rulează simularea, explică-mi rezultatul și întreabă-mă înainte să schimbi ceva.

## Față de alte programe

| Unealtă | Preț | Descărcare pentru Windows |
|---|---|---|
| **Photo Archive Shrinker** | **Gratuit** | **13 MB** |
| [Caesium 2.8.5](https://github.com/Lymphatus/caesium-image-compressor) | Gratuit | 22 MB |
| [JPEGmini Pro](https://jpegmini.com/pricing) | 59 $, fără reduceri | – |

Verificat pe 30 decembrie 2026. Caesium și JPEGmini au fereastră și știu mai multe formate. Photo Archive Shrinker e făcut pentru arhive JPG întregi: mută originalele deoparte, iar o singură comandă le aduce înapoi.

Test de viteză: 40 de poze de 24 de megapixeli, 340 MB. Photo Archive Shrinker a avut nevoie de 4,9 s și a făcut 40 MB. Caesium (linie de comandă 1.5.0, calitate 83) a avut nevoie de 7,6 s și a făcut 44 MB, la o calitate aproape egală, măsurată cu SSIMULACRA2. AMD Ryzen 5 5600X, Windows 11.

## Întrebări frecvente

**Se pierde din calitate?** Da, puțin: compresia JPG nu se poate întoarce. Păstrează originalele pozelor pe care le vei printa mare sau le vei edita din nou.

**De ce nu am mai mult loc pe disc?** Originalele sunt încă acolo. Spațiul se eliberează după ce verifici pozele și ștergi folderul `_originals`.

**Merge pe fișiere RAW?** Nu, doar pe JPG.

**Pot alege calitatea?** Da, de la `--quality 60` la `95`. Implicit e 80.

## Alte unelte gratuite

- [SD Archive](https://github.com/johhhnny-sins/sd-archive/blob/main/README.ro.md): Copiază cardurile SD pe două discuri și verifică fiecare fișier
- [Wedding Auto Exposure](https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure/blob/main/README.ro.md): Expunere și temperatură de culoare în serie în Lightroom Classic, învățate din editările tale
- [RAW Cleanup](https://github.com/johhhnny-sins/raw-cleanup/blob/main/README.ro.md): Găsește pozele RAW pe care nu le-ai exportat și le mută separat
- [Android Photo Backup](https://github.com/johhhnny-sins/android-photo-backup/blob/main/README.ro.md): Copiază pozele de pe un telefon Android pe PC prin USB, cu verificare
- [Debloat Android](https://github.com/johhhnny-sins/debloat-android/blob/main/README.ro.md): Oprește aplicațiile inutile de pe Android prin ADB, fără root, reversibil
- [Debloat LG TV](https://github.com/johhhnny-sins/debloat-lg-tv/blob/main/README.ro.md): Eliberează memorie pe un televizor LG webOS cu root
- [Live Radio Translator](https://github.com/johhhnny-sins/live-radio-translator/blob/main/README.ro.md): Transformă radioul străin în text pe PC-ul tău, cu server MCP pentru Claude
- [WordPress Git Backup](https://github.com/johhhnny-sins/wordpress-git-backup/blob/main/README.ro.md): Păstrează în Git istoricul paginilor și articolelor WordPress

## Contribuie

Deschide un [issue](../../issues) cu modelul aparatului, programul din care ai exportat JPG-ul și mesajul primit. Nu publica pozele clienților.

Ai o întrebare sau o idee? Scrie în [Discussions](../../discussions).

## Licență

[PolyForm Noncommercial 1.0.0](LICENSE). Gratuit, inclusiv pentru ședințele tale foto și video plătite. Dacă vrei să îl vinzi, să îl oferi ca serviciu sau să îl incluzi într-un produs comercial, anunță întâi printr-un [issue](../../issues). Proiect independent, fără legătură cu Google, Adobe, Nikon. Îl folosești pe propria răspundere. ZIP-ul include cjpegli din libjxl, sub licența lui BSD.

Bannerul folosește două poze de pe Pixabay ([poza principală](https://pixabay.com/photos/bike-porto-portugal-3875191/), [mâna cu degetul mare ridicat](https://pixabay.com/photos/hand-finger-like-arm-thumbs-up-5983039/)), care rămân sub [licența Pixabay](https://pixabay.com/service/license-summary/).
