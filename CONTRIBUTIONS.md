# Jonathan Rothberg’s contributions

[Run the instrument](https://jmrothberg.github.io/Antikythera/Antikythera.html) · [Read the research dossier](output/pdf/Research.pdf) · [Inspect the sources](PUBLICATIONS.md)

## Research direction

Jonathan Rothberg proposed this project and set three requirements that shape the instrument. Revisit recent research against primary X-rays, treat existing models as hypotheses, and make the moving reconstruction physically buildable on a desktop printer. He also asked for the evidence and the design decisions to be published together so others could test them.

The December 2026 edition was developed with OpenAI Codex. Codex carried out the literature search, data analysis, programming, design and digital validation under Rothberg’s direction.

## What this project adds

**A controlled physical comparison.** Two six-wheel sets implement equations 1 and 2 of Voulgaris, Mouratidis and Vossinakis on the same bearing centres. The project fixes the frame and changes tooth modules. Both arms of the comparison are available as [animated models](https://jmrothberg.github.io/Antikythera/) and print files. The use of common centres is a modern experimental constraint. The two underlying ratios belong to the cited authors.

**A check on a reported number.** Page 6 of [arXiv 2412.07023 v2](https://arxiv.org/pdf/2412.07023v2#page=6) reports the first gear train’s excess as about 0.0002901 turns per Saros. Multiplying by 360 gives about 0.10445°, while the following prose gives about 0.064476°. The second train gives about 0.06449°. The [exact fractions](Validation/node-audit.csv) make the discrepancy reproducible. This is a unit conversion check on that version of the paper. There is no claim of priority for noticing it.

**An independent check on the images.** A polar frequency scan recovered a 32-tooth peak on four nearby CT sections of one wheel. A second, damaged arc gave competing peaks. A separate section-by-section fit to Fragment C returned 355.25 positions, or 354.00 after trimming both ends. The project publishes [the method](Tools/evidence.py), [the frequency sweep](Tools/periods.py) and the sensitivity tables. These are new computations on existing data.

**A traceable fabrication design.** The same generated mesh data feed a browser instrument, GLB animation, individual STLs and arranged 3MF files. An inspector ties each selected part to its print plate. Changeable front scales, a stepped journal and lift-out spiral followers make particular choices testable. The measured bronze object had different teeth and construction.

**A reversible case study.** Jonathan Rothberg proposed a direct comparison of the working mechanism alone and in its presumed case. Both versions now offer it at the same model time. The [accompanying notes](CASE.md) identify the published readings and distinguish the project’s choices of scale, finish and text placement. The Greek readings and the correction to the intercalary month come from the cited scholars.

**A hand drive shared by print and simulation.** The [central lunar input](https://doi.org/10.3390/heritage9030095) is a scholarly proposal. This project implements it with a ridged, engraved knob on Bcore. Dragging the knob uses the inverse lunar equation so the Moon hand follows the knob and the annual hand advances by the corresponding variable amount. Time-driven playback uses the same gearing. The geometry and browser tests do not establish physical performance.

## What would justify a claim of world leadership?

No ranking of surviving museum displays or published models has been established. The project’s strongest claim is that its tests can be repeated. A credible comparison would use the same blinded CT landmarks, inscription constraints, tooth-count uncertainty, torque, lost motion, wear and cycle-closure tests for every candidate. An independent team should build both variants and publish measurements, including failures. Until then, “the world’s most advanced Antikythera” describes an ambition, not a verified archaeological result.
