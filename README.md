# Jonathan Rothberg's 2016 Antikythera

**[Run the interactive 3D mechanism](https://jmrothberg.github.io/Antikythera/Antikythera.html)** · **[View in its case](https://jmrothberg.github.io/Antikythera/Antikythera.html#case)** · [Compare the 228-tooth train](https://jmrothberg.github.io/Antikythera/Variant228/Antikythera.html) · [Publications and primary data](PUBLICATIONS.md) · [Jonathan Rothberg’s contributions](CONTRIBUTIONS.md)

[![The moving gears, dial readings and part inspector](Preview.png)](https://jmrothberg.github.io/Antikythera/Antikythera.html)

Turn the instrument through 76 model years. Follow the Moon’s changing speed, inspect a proposed role for Fragment D and watch two spiral pointers count lunar months. The viewer and the printable gears come from the same geometry.

**Try this first.** Select **Pin & slot**, choose **1 day / s**, then press **Play**. Watch the red pin travel in the slot as the lunar correction changes sign. Select **Rear** and advance to cell 8 for a combined solar and lunar eclipse possibility. Open **X-ray archive** to compare detector projections with reconstructed CT sections.

The viewer runs in a modern WebGL 2 browser. No account, server or installation is required after downloading [the standalone HTML](https://raw.githubusercontent.com/jmrothberg/Antikythera/main/Antikythera.html) and saving it with the .html extension. Download [the repository ZIP](https://github.com/jmrothberg/Antikythera/archive/refs/heads/main.zip) and extract it for offline access to the documents, alternate viewer and linked parts. The [animated GLB](Antikythera.glb) plays one model year in 60 seconds. The HTML calculates motion at the time you select.

## Case and inscriptions

Select **Case** to add or remove the estimated wooden enclosure. Choose **Front** or **Rear**, then **Set beside** to read the corresponding bronze cover, or **Closed** to see it in place. **Inscriptions** opens Greek excerpts, English glosses and a key to restored letters. The [case research notes](CASE.md) distinguish evidence, estimates and modern additions. The [228T viewer](https://jmrothberg.github.io/Antikythera/Variant228/Antikythera.html#case) has the same controls.

## PDFs in this repository

| Document | Contents |
|---|---|
| [Research](output/pdf/Research.pdf) | Evidence, ratios, calendar correction and illustrated case study on page 9 |
| [Workshop](output/pdf/Workshop.pdf) | Print settings, fit checks and assembly |
| [Templates](output/pdf/Templates.pdf) | Print plate maps and full-size dial artwork |
| [Fragment C composite](Evidence/composite.pdf) | Original numbered calendar-hole image from [Thoeni, Budiselic & Ramsey](https://doi.org/10.7910/DVN/VJGLVS) |

## What is being tested?

Could two proposed draconic gear trains be compared while keeping the frame, lunar gearing and rear calendar fixed? This project builds that comparison. Both versions have **41 gears, 21 meshes and 168 instrument parts**. The six wheels b1, a1, r1, s1, s2 and t1 differ in count or module. Choose a version before assembly.

| Test | Main edition | Alternative |
|---|---:|---:|
| Main wheel | 229 teeth | 228 teeth |
| Draconic turns per Saros | 242.000290135 | 242.000179130 |
| Drift relative to 242 turns | +0.104449° | +0.064487° |
| Minimum nominal tip width | 0.562 mm | 0.429 mm |
| X1 Carbon slice estimate | 1,515 g · 52.74 h | 1,515 g · 52.74 h |

The difference in angular drift is below ordinary printed play. The [audit](Validation/node-audit.csv) also identifies a numerical discrepancy in a published preprint. The [independent hole fit](Evidence/hole-fit.csv) and [angular frequency tests](Evidence/periods.csv) address different parts of the surviving object. None identifies a unique original instrument.

## Print and assemble

1. Read the [workshop manual](output/pdf/Workshop.pdf). Start with [00 Fit](Plates/00_Fit.3mf), which takes about 28 g and 69 minutes in the test profile. Check the shaft and bearing fits and turn the test pair before committing to the build.
2. Use **one** complete set of plates 01–20 from [229T](Plates) or [228T](Variant228/Plates). The two optional rings replace the default 354-division scale. The 3MF files are arranged geometry. Select your printer, material and process in Bambu Studio and slice locally. No printer commands are distributed.
3. Use the [plate maps and full-size dial artwork](output/pdf/Templates.pdf), the [parts list](Parts.csv) and the [assembly coordinates](Assembly.json). Each part is also an individual [STL](Parts). The 228T folder has its own plate layout.

**Validation status.** Both versions passed the [Bambu Studio slice check](Validation/Bambu.csv), [gear-profile tests](Validation/mesh.csv) and [kinematic checks](Validation/kinematics.txt). The assembly has yet to be physically printed, built and run. Treat this as a prototype. The digital model assumes ideal motion and resets the spiral sliders automatically. Lift the physical sliders before reaching a track end.

## Historical scope

This is a lunisolar reconstruction with a disputed node train, a hypothetical Callippic dial and a modern planar phase display. The HTML case is a visual hypothesis with selected inscription readings. The downloadable GLB and print kit retain the open frame. The model omits speculative five-planet gearing and an ancient absolute epoch. The eclipse table gives cyclic possibilities, not a modern ephemeris. The word “2016” belongs to the project title. This research edition dates to **12 December 2026**.

[Research dossier](output/pdf/Research.pdf) · [Build and audit source](Tools) · [Data and software credits](THIRD_PARTY.md) · [Reproduction instructions](REPRODUCE.md)
