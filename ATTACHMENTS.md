# JMR’s Antikythera Watch

**42 mm mechanical watch · Unbuilt prototype**

[Open the watch](https://jmrothberg.github.io/Antikythera/Watch.html) · [Assembly sequence](#assemble-the-watch) · [Materials by part](Validation/watch-materials.csv) · [Bench tests](#bench-tests)

## Critical assemblies and sizing

Select a group below or use **Critical assemblies** in the viewer (**Assemblies** on small screens). The scale bar follows the zoom.

| Power | Regulation | Displays and supports |
|---|---|---|
| [Mainspring](https://jmrothberg.github.io/Antikythera/Watch.html#inspect-mainspring) | [Escapement](https://jmrothberg.github.io/Antikythera/Watch.html#inspect-escapement) | [Annual drive](https://jmrothberg.github.io/Antikythera/Watch.html#inspect-annual) |
| [Barrel and arbor](https://jmrothberg.github.io/Antikythera/Watch.html#inspect-barrel) | [Fork and roller](https://jmrothberg.github.io/Antikythera/Watch.html#inspect-fork) | [Lunar anomaly](https://jmrothberg.github.io/Antikythera/Watch.html#inspect-lunar) |
| [Ratchet and click](https://jmrothberg.github.io/Antikythera/Watch.html#inspect-ratchet) | [Balance](https://jmrothberg.github.io/Antikythera/Watch.html#inspect-balance) | [Moon phase](https://jmrothberg.github.io/Antikythera/Watch.html#inspect-phase) |
| [Crown and stem](https://jmrothberg.github.io/Antikythera/Watch.html#inspect-stem) | [Hairspring](https://jmrothberg.github.io/Antikythera/Watch.html#inspect-hairspring) | [Spiral readers](https://jmrothberg.github.io/Antikythera/Watch.html#inspect-readers) |
| [Cam and detent](https://jmrothberg.github.io/Antikythera/Watch.html#inspect-selector) | [Balance jewels](https://jmrothberg.github.io/Antikythera/Watch.html#inspect-pivots) | [Plate supports](https://jmrothberg.github.io/Antikythera/Watch.html#inspect-supports) |
| [Going train](https://jmrothberg.github.io/Antikythera/Watch.html#inspect-train) | [Motion works](https://jmrothberg.github.io/Antikythera/Watch.html#inspect-hands) | [Case and lugs](https://jmrothberg.github.io/Antikythera/Watch.html#inspect-casing) |

| Component | Nominal dimensions | Design target or estimate |
|---|---|---|
| [Mainspring](https://www.vintagewatchstraps.com/mainsprings.php) | 323.95 × 1.074 × 0.0955 mm strip, 9.308 mm bore inside the bridle, 2.625 mm arbor | 49.37% fill, 1.812 N·mm at full wind |
| [Hairspring and balance](https://horopedia.org/balance/) | 12 turns, 96.65 × 0.1193 × 0.01164 mm strip | 3 Hz at a balance inertia of 9.143 × 10⁻¹¹ kg·m² |
| Pin escapement | 3.848 mm wheel, 15 steel pins of 0.137 mm diameter on a 3.520 mm circle, two 0.173 mm ruby pallets | 12° advance per beat |

The [spring calculations](Validation/regulator.txt) give minimum sampled gaps of 6.5 µm between mainspring turns and 82.7 µm between hairspring turns. With a 35 µN·m load, a quality factor of 100 and 8% impulse efficiency, the [simulation](Validation/watch-regulator.csv) predicts 212° amplitude after 100 seconds and about 35 hours to stall. The model prescribes the release motion. Actual amplitude and power reserve require a running prototype.

## Assemble the watch

Use **Build** to step through the [204 operations](Validation/watch-assembly.csv). **Show entry** or **Preview** shows how each group approaches its seat. The count follows the workpiece on the current fixture. A screw head and shank can count as two of the 546 modeled solids.

| Steps | Work | Stop and verify |
|---|---|---|
| [1–27](https://jmrothberg.github.io/Antikythera/Watch.html#build-1) | Train and barrel | Fit both bearing lands squarely. Verify the long fourth staff clears the dial side. Keep the barrel unloaded. |
| [28–39](https://jmrothberg.github.io/Antikythera/Watch.html#build-28) | Escapement and regulator | Support the balance setting before fitting the staff. Inspect lock, drop, endshake and the hairspring plane. |
| [40–58](https://jmrothberg.github.io/Antikythera/Watch.html#build-40) | Civil time | Fasten both dial feet from behind before the next rail blocks the driver. Check the 12-to-1 hand ratio. |
| [59–85](https://jmrothberg.github.io/Antikythera/Watch.html#build-59) | Annual drive and front plates | Guide the long shafts with fixture pilots. Check for free rotation after each plate. |
| [86–103](https://jmrothberg.github.io/Antikythera/Watch.html#build-86) | Winding and correction | Test both setting branches separately. The two epoch screw heads must remain accessible until tightened. |
| [104–129](https://jmrothberg.github.io/Antikythera/Watch.html#build-104) | Rear astronomical train | Check lunar pin freedom and keep the eight rear heads outside the reader paths. |
| [130–135](https://jmrothberg.github.io/Antikythera/Watch.html#build-130) | Movement mounting | Seat all fourteen spacer stacks before tightening the long screws in stages. Measure plate distortion. |
| [136–155](https://jmrothberg.github.io/Antikythera/Watch.html#build-136) | Crown transmission | Check gate pin access, bevel contact, winding and both setting positions. |
| [156–175](https://jmrothberg.github.io/Antikythera/Watch.html#build-156) | Indications | Set the arms and hands on supported shafts. Sweep all levels and test the manual spiral reset. |
| [176–198](https://jmrothberg.github.io/Antikythera/Watch.html#build-176) | Casing and closure | Check the stem clip and running movement before covering it. Fit the front gasket above the crystal and the rear seat below its crystal. |
| [199–204](https://jmrothberg.github.io/Antikythera/Watch.html#build-199) | Strap attachments | Check side play, free swing and bar retention on both lined strap ends. |

Support each hub or bridge directly during pressing. Nine of the 48 [internal screw approaches](Validation/watch-drivers.csv) require early access. In particular, tighten the regulator screws before fitting the dial and the click screw before fitting the selector fork. The preview samples rigid insertion paths. The endstone retainers must flex past their lips during assembly.

## Crown and winding

[Move the crown](https://jmrothberg.github.io/Antikythera/Watch.html#changeover) to see the gate lift the fork and spindle. Two neutral intervals separate the three drive positions. The model aligns the slots automatically. A real crown may need a slight turn to engage.

| Position | Stem pull | Spindle lift | Driven hub |
|---|---:|---:|---|
| Wind | 0 | 0 | Hollow arbor and ratchet |
| Astronomy | 0.716 mm | 0.373 mm | Index hub and astronomical correction train |
| Time | 1.432 mm | 0.746 mm | Clock hub and hand-setting train |

Insert the spindle through the hollow arbor from the rear. Assemble the gate, leaf, sleeve and fork on the bench, press the follower through the service port and fit the unit from the front.

## Supports and service

Open **Attachments** (**Parts** on small screens) and select a part. Gold identifies the part and green its immediate supports. **Trace to case** follows the connections. Set **Separate layers** to zero to see the installed positions.

- **Mounting.** Lower the movement through the back. Two dowels locate the [carrier](https://jmrothberg.github.io/Antikythera/Watch.html#joint-Carrier) through a round hole and a relieved slot. Four screws clamp it to the case shoulder. The [power stack](https://jmrothberg.github.io/Antikythera/Watch.html#joint-Bolt_Power_A) uses paired screws and compression sleeves.
- **Stem.** Fit the tube and stem, then secure the clip from the front. For removal, take off the front bezel and crystal, undo both clip screws and lift the clip before withdrawing the stem. Remove the rear closure and casing screws to lift out the movement.

## Proposed materials

The [part register](Validation/watch-materials.csv) specifies stock, finish, supports, retention and inspection for each solid in the default 365-day build.

| Component | Proposed material and process |
|---|---|
| Plates, pillars, rails and drum | CuZn37 brass, nickel barrier and rhodium finish. Mask bearing seats and threads. Use a separate bronze drum liner. |
| Wheels, staffs and pinions | Gilded CuZn37 webs with burnished teeth. Hardened and tempered 100Cr6 pinions, pivots and working pins. Polish the running surfaces. See the [wheel and pinion construction reference](https://horopedia.org/centre-wheel/). |
| Pivot bearings | 18 synthetic ruby hole jewels plus two ruby endstones, two pallet stones and one impulse stone. The 51 other scheduled seats, phase bush and two socket guides use CuSn8 bronze. Set each bush in a backed plate and gauge it after pressing. [Jewel bearings](https://horopedia.org/bearings-jewels/) take moving pivots. Fixed escape pins are staked, with no revolving joint at their roots. |
| Regulator and springs | Age-hardened CuBe2 [balance](https://horopedia.org/balance/), Nivarox-type Fe–Ni [hairspring](https://horopedia.org/hairspring-balance-spring/), Nivaflex-type Co–Ni mainspring, 17-7 PH strip for the leaves, retainers and bridle. Purchase finished spring stock. Match the spring to measured inertia and poise the finished balance. |
| Screws and guides | Hardened and tempered C100S internal fasteners, aged 17-4 PH guides, exterior screws and stem. CuSn8 split friction bushes. Qualify every sliding pair after finishing. |
| Indications | Fired vitreous enamel over Cu-ETP copper with a counter-enamelled back. Braze copper feet before firing. Gold-plate brass hands and scales and use two-part epoxy dial ink. Use shellac for adjustable pallet and impulse stone seats. |
| Exterior | Passivated 316L case, bezels, grip, tube and strap liners, 17-4 PH core and bars, polished synthetic sapphire crystals, trial 70 Shore A FKM seals and 75 Shore A FKM strap ends. Verify compound compatibility and compression set. |

For [lubrication trials](https://portal.eta.ch/en/technicaldocuments/index/pdf/id/1915/#page=15), use Moebius 9010 on light jewel pivots, HP-1300 on loaded slow journals, 9501 on sliding setting faces and 9415 on escapement contacts. Test barrel braking grease on the bridle and compatible silicone grease on the FKM stem seals. Keep spring coils and friction inserts clean.

## Bench tests

Digital checks traced 679 support links to the case, screened 69 pivot seats and compared the 41-wheel astronomical train at 761 dates over 76 years. Physical assembly, fit and durability remain unverified.

1. **Winding fixture.** Test engagement from arbitrary angles, reversal, pull force and slip at the crown and drum. Estimated shear in the 0.334 mm round spindle section rises from 247 MPa at full wind to 410 MPa at 3 N·mm. Check the flat, sleeve and lugs separately.
2. **Running movement.** Measure endshake, spring recovery, lock, drop, amplitude, rate and reserve under load. Inspect the pin escapement and lunar slot for wear.
3. **Cased watch.** Check plate distortion, reader reset, stem removal, strap retention, shock resistance and sealing. Establish thread forms, finished fits and tolerances before releasing drawings.
