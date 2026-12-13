# JMR’s Antikythera Watch · Movement 07

**Engineering review · 13 December 2026 · Unbuilt 42 mm prototype**

[Try the three crown positions](https://jmrothberg.github.io/Antikythera/Watch.html#changeover) · [Inspect the carrier](https://jmrothberg.github.io/Antikythera/Watch.html#joint-Carrier) · [Watch the 36-second changeover film](https://jmrothberg.github.io/Antikythera/Social/Watch-changeover.mp4)

## Critical assemblies and sizing

Select any of the 18 **Critical assemblies** to isolate it. On smaller screens, use **Assemblies**. The same navigation stays in place for the watch, parts and assembly steps. **More views** opens service cutaways and **Displays** goes directly to the astronomical indications. The orthographic scale bar follows zoom. Select a part for its material, then open **Joint** or its assembly step. **⅒ speed** slows the simulation and **One beat** pauses it after one advance. Return the crown to Wind for normal running. [Watch the 36-second power and regulator film](https://jmrothberg.github.io/Antikythera/Social/Watch-regulator.mp4).

| Power | Regulation | Displays and supports |
|---|---|---|
| [Mainspring](https://jmrothberg.github.io/Antikythera/Watch.html#inspect-mainspring) | [Escapement](https://jmrothberg.github.io/Antikythera/Watch.html#inspect-escapement) | [Annual drive](https://jmrothberg.github.io/Antikythera/Watch.html#inspect-annual) |
| [Barrel and arbor](https://jmrothberg.github.io/Antikythera/Watch.html#inspect-barrel) | [Fork and roller](https://jmrothberg.github.io/Antikythera/Watch.html#inspect-fork) | [Lunar anomaly](https://jmrothberg.github.io/Antikythera/Watch.html#inspect-lunar) |
| [Ratchet and click](https://jmrothberg.github.io/Antikythera/Watch.html#inspect-ratchet) | [Balance](https://jmrothberg.github.io/Antikythera/Watch.html#inspect-balance) | [Moon phase](https://jmrothberg.github.io/Antikythera/Watch.html#inspect-phase) |
| [Crown and stem](https://jmrothberg.github.io/Antikythera/Watch.html#inspect-stem) | [Hairspring](https://jmrothberg.github.io/Antikythera/Watch.html#inspect-hairspring) | [Spiral readers](https://jmrothberg.github.io/Antikythera/Watch.html#inspect-readers) |
| [Cam and detent](https://jmrothberg.github.io/Antikythera/Watch.html#inspect-selector) | [Balance jewels](https://jmrothberg.github.io/Antikythera/Watch.html#inspect-pivots) | [Plate supports](https://jmrothberg.github.io/Antikythera/Watch.html#inspect-supports) |
| [Going train](https://jmrothberg.github.io/Antikythera/Watch.html#inspect-train) | [Motion works](https://jmrothberg.github.io/Antikythera/Watch.html#inspect-hands) | [Case and lugs](https://jmrothberg.github.io/Antikythera/Watch.html#inspect-casing) |

| Measured or specified quantity | Movement 06 | Movement 07 |
|---|---:|---:|
| Active mainspring length × height × thickness, mm | 184.94 × 1.074 × 0.0597 | 323.95 × 1.074 × 0.0955 |
| Barrel arbor diameter | 1.790 mm | 2.625 mm |
| Active strip area / working annulus | 16.84% | 49.37% |
| Linear full-wind torque estimate | 0.775 N·mm | 1.812 N·mm |
| Hairspring turns at rest | 6 | 12 |
| Hairspring active length × height × thickness, mm | 47.13 × 0.1193 × 0.00917 | 96.65 × 0.1193 × 0.01164 |
| Escape wheel outside diameter | 3.580 mm | 3.848 mm |
| Steel pin diameter | 0.119 mm | 0.137 mm |
| Ruby pallet diameter | 0.149 mm | 0.173 mm |

**Mainspring.** [David Boettcher’s mainspring sizing analysis](https://www.vintagewatchstraps.com/mainsprings.php) gives two useful comparisons, the area occupied by the strip and the diameter of its arbor relative to strip thickness. The 9.308 mm working bore is measured inside the slipping bridle. Divide active length times thickness by the area between that bore and the arbor. The selected diameter is 27.5 strip thicknesses. The updated barrel lid and axial keyway match the larger arbor. The 1.074 mm strip height leaves about 0.060 mm per side. Measure the torque curve, permanent set, wall slip, hook strength and usable turns on a barrel fixture before setting either slip limit.

**Hairspring.** [Horopedia’s balance reference](https://horopedia.org/balance/) describes the coupling between inertia and restoring torque. For a 3 Hz target and modeled inertia of 9.143 × 10⁻¹¹ kg·m², the target torsional stiffness is 3.249 × 10⁻⁸ N·m/rad. Solve the rectangular-strip approximation E h t³ / (12 L) for thickness using 200 GPa as a provisional modulus. This gives a trial section for the 12-turn spring. The choice of 12 turns is a design assumption. Terminal geometry, the active length between the welds, supplier modulus, collet and spring inertia, positional rate and beat error need measurement.

**Escapement.** This remains a custom pin wheel with two cylindrical ruby contacts. Its impulse geometry differs from a [Swiss lever escapement](https://horopedia.org/swiss-lever-escapement/). The 3.520 mm pin circle and thicker rim leave at least 0.095 mm of radial metal at each bore and 0.092 mm between rim and fourth staff at nominal size. The fork remains at its stop through the free arc, including swings beyond 180°. The two prescribed locks release half a 24° pitch per beat. Pin spacing and ideal lock geometry alone cannot establish impulse, safety action, draw, drop, wear or self-starting.

**Numerical checks.** The [regulator sweep](Validation/watch-regulator.csv) tests both half-cycles at twelve winding levels. The model clears the prescribed pin paths at 501 points per half-pitch, with contact at lock. The two spring packing checks sample 121 positions each. The smallest sampled adjacent-turn gaps are 6.5 µm for the mainspring and 82.7 µm for the hairspring. A linear spring, 35 µN·m reflected load, Q of 100 and assumed 8% impulse efficiency give approximately 212° swing after 100 seconds from full wind and 34.61 hours to simulated stall. These are sensitivity estimates. A bench test must establish actual power reserve and amplitude. [Calculation output](Validation/regulator.txt)

## Assemble the watch

[Start at the bare bridge](https://jmrothberg.github.io/Antikythera/Watch.html#build-1) · [Assembly register](Validation/watch-assembly.csv) · [Materials and retention by part](Validation/watch-materials.csv) · [Driver access](Validation/watch-drivers.csv)

**204 operations cover 546 modeled solids.** A headed screw may have separate geometry for the head and shank. Order a single screw. The default build uses the 365-day scale. Substitute scales use the same plated brass, finish and two-foot mounting. The strap ends extend to the edge of the display. The rest of the band and buckle are outside this watch-head study.

Use **Build** to step forward or backward. Each bench fixture shows its own workpiece. The completed module returns to the movement when it is fitted. The number on the fixture counts the pieces on that workpiece. **Show entry** or **Preview** moves the incoming group toward its seat. Where sequence matters, the part list numbers successive groups. **Locate** isolates a part in gold, **Inspect joint** opens its supports and **Assembly step** takes you back to its first fitting. **Full view** shows the whole workpiece at the current step.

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

### Where the order comes from

The [ETA 6498-1 technical communication, assembly and lubrication diagrams](https://portal.eta.ch/en/technicaldocuments/index/pdf/id/1915/#page=12) gives a production hand-wound reference. Follow the practice of building and checking individual trains before covering them. The two-sided display and long fourth staff dictate a different order here. The front-mounted regulator must be fitted before the time dial obstructs its screw. Carry the unpowered plates on a stepped holder with removable pilots until the carrier is clamped. Use a supporting stake under a hub or bridge for press work. Never transmit a pressing force through the opposite jewel or pivot.

* **Train and regulator** · Fit the third and fourth wheels before the second. Press both balance cups on the bare bridges. A separate bridge and two slotted screws now retain the lever and balance pivots between supported side rails. Verify their freedom before fitting the dial. The spring-loaded endstones still require a deflection trial.
* **Astronomy** · The collar above the return plate and those above the two spiral plates now follow their plates. The selector bridge precedes the last idler rail. Eight accessible screws replace the inaccessible rear ties. The original tooth counts, axes, ratios and pin-and-slot motion are preserved.
* **Crown** · The entry bore in the grip base now clears the inner flange. A transverse service port admits the stepped follower with the gate at rest. The front lip clears the removable release clip. Each of the two slotted clip screws has a 0.251 mm nominal shank and a 0.501 mm head on a wider pad. Check thread strip torque and repeated stem extraction on a sacrificial assembly.
* **Strap** · Machine four lugs with the case middle. Each slotted bar has a 1.193 mm bearing diameter and a reduced threaded tip. A ribbed steel tube moulded into the elastomer pivots on the polished bar. Gauge the bore after moulding. Test articulation against the case, repeated bending, pullout and loosening.

### Proposed material and finish schedule

Every default solid has a row in the [material register](Validation/watch-materials.csv) with its first operation, stock and finish, supports, retention and inspection. Render colours identify functions. The grades below are choices for prototypes. A production drawing must still define heat treatment, surface roughness, plating thickness, interference, thread form and tolerance after finishing.

| Component | Proposed material and process |
|---|---|
| Plates, pillars, rails and drum | CuZn37 brass, nickel barrier and rhodium finish. Mask bearing seats and threads. Use a separate bronze drum liner. |
| Wheels, staffs and pinions | Gilded CuZn37 webs with burnished teeth. Hardened and tempered 100Cr6 pinions, pivots and working pins. Polish the running surfaces. See the [wheel and pinion construction reference](https://horopedia.org/centre-wheel/). |
| Pivot bearings | 18 synthetic ruby hole jewels plus two ruby endstones, two pallet stones and one impulse stone. The 51 other scheduled seats, phase bush and two socket guides use CuSn8 bronze. Set each bush in a backed plate and gauge it after pressing. [Jewel bearings](https://horopedia.org/bearings-jewels/) take moving pivots. Fixed escape pins are staked, with no revolving joint at their roots. |
| Regulator and springs | Age-hardened CuBe2 [balance](https://horopedia.org/balance/), Nivarox-type Fe–Ni [hairspring](https://horopedia.org/hairspring-balance-spring/), Nivaflex-type Co–Ni mainspring, 17-7 PH strip for the leaves, retainers and bridle. Purchase finished spring stock. Match the spring to measured inertia and poise the finished balance. |
| Screws and guides | Hardened and tempered C100S internal fasteners, aged 17-4 PH guides, exterior screws and stem. CuSn8 split friction bushes. Qualify every sliding pair after finishing. |
| Indications | Fired vitreous enamel over Cu-ETP copper with a counter-enamelled back. Braze copper feet before firing. Gold-plate brass hands and scales and use two-part epoxy dial ink. Use shellac for adjustable pallet and impulse stone seats. |
| Exterior | Passivated 316L case, bezels, grip, tube and strap liners, 17-4 PH core and bars, polished synthetic sapphire crystals, trial 70 Shore A FKM seals and 75 Shore A FKM strap ends. Verify compound compatibility and compression set. |

**Joining and lubrication trials.** Use an enamel-compatible high-temperature silver braze on dial-foot samples and qualify the firing cycle before making the dial. Use autogenous laser welds only after proving the heat-affected zones on coupons. Use a [barrel winder](https://horopedia.org/mainspring-winders/) to transfer the spring. The [ETA oil chart](https://portal.eta.ch/en/technicaldocuments/index/pdf/id/1915/#page=15) and [Horopedia lubrication reference](https://horopedia.org/oils/) inform the trial plan. Start with Moebius 9010 for light jewel pivots, HP-1300 for loaded slow journals, 9501 for sliding keyless faces and 9415 for escapement contact trials. The pin escapement and lunar slot require wear tests. Use a barrel-specific braking grease on the bridle track and compatible silicone grease on the FKM stem seals. Keep the hairspring, friction inserts and press seats clean. Establish quantities and slip torque on test parts.

### What the entry check establishes

The build script tracks the solids on each fixture, transfers each completed module as a unit and checks the final case against the full register. Section intersections order rigid insertions along the approach axis. Groups that carry several layers have 250 total stages. Complex surfaces use sampled sections, so a clean result can miss a local obstruction. The two rigid endstone retainers encounter a lip and require elastic compression. Clips, seals, joined components and overmoulding are represented at their installed shape. The preview illustrates approach and order. It does not calculate strain, tool reactions, tolerances or contact forces.

## How to read the model

Select **Attachments** (**Parts** on smaller screens), then choose or tap a part. Gold marks the selected part, green marks its immediate supports and gray marks related pieces. **Trace to case** shows the modeled support branches and lists one route as clickable links. **Separate layers** offsets the pieces for inspection. Return the slider to zero to see their actual reference positions. The exploded view does not simulate a physical extraction. The moving watch and static inspection share the same geometry.

Each of the 546 registered solids in the default watch has an entry. Separate regions of an integral piece can have separate names, such as the head and shank of a screw. This is a geometry count, not a purchasing quantity. The alternate calendar scales, optional explanatory overlays and decorative strap hardware are outside this register. The case middle is called CaseWall in the inspector and Case/Seat.stl in the geometry archive.

## How the selector works

Pulling the stem moves a gate. Its inclined slot raises a guided fork, which acts on a grooved collar on the spindle. The crown turns a bevel pair and a square sleeve on the spindle flat. Opposed lugs inside the hollow winding shaft drive one hub at a time. Two neutral regions separate the three working positions.

| Position | Stem pull | Spindle lift | Driven hub |
|---|---:|---:|---|
| Wind | 0 | 0 | Hollow arbor and ratchet |
| Astronomy | 0.716 mm | 0.373 mm | Index hub and astronomical correction train |
| Time | 1.432 mm | 0.746 mm | Clock hub and hand-setting train |

A [conventional sliding pinion](https://horopedia.org/sliding-pinion-or-shifting-pinion/) provides a reference for the sliding drive and fork. This particular cam, square sleeve and three internal drive positions are a custom proposal. The **Changeover** view shows the cam, drive lugs and selected hub. During neutral travel the software brings the slots into alignment. A real mechanism may require a slight turn of the crown. The model holds the running train during setting and assumes ideal friction take-up. It does not solve tooth-edge impact or predict the force felt by the wearer.

## Where the loads go

The architecture follows the distinction between the movement structure and its casing. [Horopedia describes the main plate and bridges](https://horopedia.org/bridges-en/) as the frame supporting moving and fixed components. Its [uncasing guide](https://horopedia.org/to-uncase/) explains releasing the stem and case fixings. See also the [ETA 6498-1 technical communication, page 19](https://portal.eta.ch/en/technicaldocuments/index/pdf/id/1915/#page=19). The dimensions, carrier, pin locations and stacked bridges here are proposals specific to this watch.

| Start in the inspector | Connection to the case | What to inspect |
|---|---|---|
| [Carrier](https://jmrothberg.github.io/Antikythera/Watch.html#joint-Carrier) | Four slotted screws clamp the movement ring to bosses on the case shoulder. | Two fixed Ø0.334 mm pins enter a round hole and a relieved slot. The round pin locates the ring laterally. The slot sets angular alignment while allowing pin-spacing error. |
| [Power stack](https://jmrothberg.github.io/Antikythera/Watch.html#joint-Bolt_Power_A) | Guide, arbor bridge, two annual rails, selector and correction cap share paired screws through compression sleeves to the ring. | The grip is about 6.38 mm on a Ø0.418 mm shank. Test preload and deflection of this long stack before cutting the final plates. |
| [Crown saddle](https://jmrothberg.github.io/Antikythera/Watch.html#joint-Saddle) | Socket, two bushes, integral carrier feet, rail, saddle, winding bridge, power stack and carrier. | The tube seats independently in the case. A broached socket takes the sliding square. The stem must be removable without dismantling this bridge. |
| [Click cover](https://jmrothberg.github.io/Antikythera/Watch.html#joint-SlideCheek0) | Two screws pass through the cover and guides into the winding bridge. A separate screw holds the leaf heel. | Check cheek spacing, click travel and spring root restraint. A transverse pin fixes the spring in its mortise. Test preload and fatigue. |
| [Balance staff](https://jmrothberg.github.io/Antikythera/Watch.html#joint-Staff_balance) | Two hole jewels guide the pivots between front and rear train bridges. The removable front centre section screws onto the two outboard rails. The rear rail spans both stacks. | Two cap stones limit end travel. Each lipped setting has a pilot in a counterbore. The true-size axial retainers sit beneath annular lips. The enlarged shock setting is illustrative. |
| [Escape pin](https://jmrothberg.github.io/Antikythera/Watch.html#joint-Pin00) | Each of 15 fixed pins seats in an individual escape-wheel bore. The wheel runs on a staff in two jeweled seats. | A fixed working pin does not rotate in its root. Verify stake retention, projection, pallet lock and release. |
| [Dial feet](https://jmrothberg.github.io/Antikythera/Watch.html#joint-Dial_foot_1) | Two screws enter the feet through the front rail. Four rails span both Hours and Setting stacks. | Attach feet to the dial backing and fasten to the front rail before placing the obstructing layers. Brazed spigots locate the backing before enameling. |
| [Astronomical deck](https://jmrothberg.github.io/Antikythera/Watch.html#joint-Deck) | Four headed ties and rear screws clamp the continuous plates. Ties 03 and 04 trap the two side straps under shortened rear spacers. The straps bolt to the carrier. | Eight rear slotted shoulder screws pass through external ears and tubular pillars into the deck. Check thread pullout and the reader sweep. |
| [Lunar pin](https://jmrothberg.github.io/Antikythera/Watch.html#joint-Kpin) | The shoulder is fixed to k1, the tip slides freely in k2, and both wheels run on the eccentric step carried by e4. The concentric shafts return the load to plate bushes. | Keep the working tip free. Check the step keeper, sliding friction, surface finish and slot margin. |
| [Rear reader](https://jmrothberg.github.io/Antikythera/Watch.html#joint-CursorG) | A captive slider passes through the reader with a collar below it. The reduced tip runs in the spiral. The reader shaft is bushed at both ends. | At the end of the track, remove the rear closure, release the clip, lift the follower and refit it at the start. The animation resets automatically. |

## Changeover and display details carried forward

Each link opens the actual part in the inspector. The final column lists checks that require hardware.

| Part | Proposed joint | Bench check |
|---|---|---|
| [Calendar_extension](https://jmrothberg.github.io/Antikythera/Watch.html#joint-Calendar_extension) | Turn a continuous staff. The stepped spigot marks the interface between two inspection regions of the same blank. | Check runout after pivot finishing and slip torque on the driven wheel. |
| [ClickLeaf](https://jmrothberg.github.io/Antikythera/Watch.html#joint-ClickLeaf) | The extended spring root enters a heel mortise and is cross-pinned. The free end bears against the click. | Measure installed preload, click return and fatigue. |
| [Dial_rim](https://jmrothberg.github.io/Antikythera/Watch.html#joint-Dial_rim) | Front retaining lip overlaps the dial edge. Press the rim onto the metal substrate before fitting the hands. | Check rim retention and firing allowance. |
| [Enamel](https://jmrothberg.github.io/Antikythera/Watch.html#joint-Enamel) | Two spigots fit blind sockets in the metal dial backing. Braze the feet to the backing before applying the enamel. | Check flatness and hand clearance after firing. |
| [End_setting_1](https://jmrothberg.github.io/Antikythera/Watch.html#joint-End_setting_1) | A piloted cup locates the cap over the hole jewel. A removable tension ring bridges the stone. | Measure spring preload, travel and return under shock. This is an axial retainer. |
| [End_setting_2](https://jmrothberg.github.io/Antikythera/Watch.html#joint-End_setting_2) | A piloted cup locates the cap over the hole jewel. A removable tension ring bridges the stone. | Measure spring preload, travel and return under shock. This is an axial retainer. |
| [Front_gasket](https://jmrothberg.github.io/Antikythera/Watch.html#joint-Front_gasket) | The bezel recess confines a face gasket above the crystal. Installed section is 0.179 mm. | Trial compression with the selected free section. Check crystal stress and leakage. |
| [Hairspring](https://jmrothberg.github.io/Antikythera/Watch.html#joint-Hairspring) | A split collet and outer stud provide terminal weld lands. Set beat before locking the stud. The active strip length remains 47.13 mm. | Qualify terminal welds and measure elastic rate and flatness on the regulator. |
| [Kcap](https://jmrothberg.github.io/Antikythera/Watch.html#joint-Kcap) | A slotted screw enters a blind pilot in the eccentric step. Its flange traps k2. Support the boss during release. | Confirm thread holding torque and k2 endshake. |
| [KeeperG](https://jmrothberg.github.io/Antikythera/Watch.html#joint-KeeperG) | Split retaining clip seats in a turned groove below the reader. At cycle end open the back, remove the clip, lift the slotted follower and return it to the inner turn. | Cycle the clip and verify tip clearance. On-screen resets are automatic. |
| [KeeperN](https://jmrothberg.github.io/Antikythera/Watch.html#joint-KeeperN) | Split retaining clip seats in a turned groove below the reader. At cycle end open the back, remove the clip, lift the slotted follower and return it to the inner turn. | Cycle the clip and verify tip clearance. On-screen resets are automatic. |
| [Minute_extension](https://jmrothberg.github.io/Antikythera/Watch.html#joint-Minute_extension) | Turn a continuous staff. The stepped spigot marks the interface between two inspection regions of the same blank. | Check runout after pivot finishing and slip torque on the driven wheel. |
| [Miter_output](https://jmrothberg.github.io/Antikythera/Watch.html#joint-Miter_output) | The broached bevel wheel turns the long square. The spindle translates without losing drive. | Confirm lash, square wear and axial thrust under crown torque. |
| [NodeDial](https://jmrothberg.github.io/Antikythera/Watch.html#joint-NodeDial) | Two integral locating feet seat in matched blind holes in Face. Press in squarely and lift evenly at both feet to service. | Trial fit on a spare plate and measure indication error after seating. |
| [Rear_seat](https://jmrothberg.github.io/Antikythera/Watch.html#joint-Rear_seat) | A stepped seal locates in the rear counterbore. The outer flange seats against the middle and the inner shelf supports the rear crystal. | Measure assembled squeeze, thermal clearance and leak rate. |
| [Ribbon](https://jmrothberg.github.io/Antikythera/Watch.html#joint-Ribbon) | The hooked inner tab slides into an axial undercut. Weld the outer tab to the split bridle. The bridle provides a slipping interface at full wind. | Calibrate slip and running torque experimentally. The viewer caps the wind at six turns. |
| [Set_spindle](https://jmrothberg.github.io/Antikythera/Watch.html#joint-Set_spindle) | Opposed dogs on a sliding spindle select the hollow arbor, astronomy hub or time hub. The square runs through the miter and a fork moves the grooved collar. | Verify engagement from arbitrary rotational phases. The simulation indexes the slots automatically. |
| [Socket](https://jmrothberg.github.io/Antikythera/Watch.html#joint-Socket) | Insert the socket and inner flange through both bushes. Tighten the stepped outer lock collar on the reduced end before inserting the square. | Measure endshake, locking torque and withdrawal clearance. |
| [Spring_land](https://jmrothberg.github.io/Antikythera/Watch.html#joint-Spring_land) | Slotted collet grips the staff. Attach the inner terminal at the outer land opposite the slit. | Set interference and check concentricity and poise. |
| [Spring_stud](https://jmrothberg.github.io/Antikythera/Watch.html#joint-Spring_stud) | The outer turn ends at the side of a fixed stud. Weld the terminal with the stud supported off the movement. | Verify joint fatigue and active length before installing. |
| [Stem](https://jmrothberg.github.io/Antikythera/Watch.html#joint-Stem) | The groove captures a removable clip which pulls the three-notch cam. Release the clip before stem withdrawal. | Measure clip pull-out force, wear and detent repeatability. |
| [Stem_tube](https://jmrothberg.github.io/Antikythera/Watch.html#joint-Stem_tube) | Screw the pilot into the case and compress the shoulder gasket. Two internal glands seal the stem. Thread profile is represented by its envelope. | Specify thread, seal compound and squeeze. Pressure test after cycling. |
| [Winding_shaft](https://jmrothberg.github.io/Antikythera/Watch.html#joint-Winding_shaft) | The hollow shaft receives the dogs in wind only. Front shoulders and a collar under the rear bearing constrain axial movement. | Measure endshake, tube twist and keyway stress. |
| [Zodiac](https://jmrothberg.github.io/Antikythera/Watch.html#joint-Zodiac) | Two integral locating feet seat in matched blind holes in Face. Press in squarely and lift evenly at both feet to service. | Trial fit on a spare plate and measure indication error after seating. |
| [scale365](https://jmrothberg.github.io/Antikythera/Watch.html#joint-scale365) | Two integral locating feet seat in matched blind holes in Face. Press in squarely and lift evenly at both feet to service. | Trial fit on a spare plate and measure indication error after seating. |

## Assembly and service constraints

1. Establish the case shoulder, boss pattern and locator seats. Fit the two dowels and check the ring against them without forcing the slot. The shoulder takes axial load.
2. Assemble the movement outside the case. Fit the bushes and jewel settings, measure them installed and check pivot freedom before tightening the bridges. The 69 scheduled seats comprise 18 hole jewels and 51 bushes. The two additional cap jewels and two horizontal socket bushes are separate.
3. Tighten both regulator screws before fitting the dial. Fit both dial screws before closing the rear dial bridges, setting train and astronomical deck. Fit the two epoch shoulder screws before the crossing wheels and strap, and the third and fourth civil shoulder screws before the rear spiral and deck obstruct access. Install Bolt_East_A before the crown saddle and the click screw before the selector fork. The inspector lists each obstruction individually.
4. Insert the flat spindle through the hollow winding arbor from the rear with both drive lugs aligned. Preassemble the selector on the bench. Fit the gate, leaf and sleeve, slide the collar into the fork, seat the fork and press its follower through the access port. Offer the complete unit from the front. The sleeve and spindle insertion checks isolate the relevant mating parts. Verify bridge closure without using screws to force pivots into holes. Check endshake, free running, spring clearance and the winding and correction paths on a bench fixture. The model does not prove this complete sequence.
5. With the tube, stem and covers separate, lower the movement through the rear opening. Seat the carrier over both locators. Install the four casing screws from the back. Fit the tube, insert the square into the socket and verify retention and all crown positions before closing the watch. Leave the front open to engage the blade in the stem groove and install both clip screws.
6. The front gasket and rear seat lie beneath removable bezels. Each bezel uses six screws. For service, remove the front bezel and crystal, remove both clip screws and lift the clip before withdrawing the stem. Remove the rear closure and casing screws before lifting the movement. Confirm the entire sequence on a fixture.

## What passed

* All 546 exported solids were closed and positive. The rest-pose test detected no overlap above the configured threshold. All 679 support links terminate at the case without a cycle. The minimum surface distance for each link is recorded in the local joint register. Proximity alone cannot demonstrate retention.
* The nominal rear insertion envelope cleared the case bore, shoulder and six local bosses. The locator holes and stem extraction were sampled at 11 axial positions each. A straight driver envelope cleared 16 exterior or casing screws in their intended service states. Of 48 screened internal driver approaches, 39 cleared with the case removed and nine require earlier access. Both transverse strap drivers were also checked. This screen covers the listed screwheads, not every possible assembly tool.
* Axes, engaged depth and nominal gaps were checked for the 69 pivot seats. Fixed pin roots and stud locations, screw envelopes and eight rear threaded pilot envelopes were checked separately. The modeled pivot gap is about 3 µm radial. This is a design assumption pending a production tolerance study.
* The original 41 astronomical wheels and 21 mesh relations were preserved. The solver comparison covered 761 epochs over 76 years. The combined tooth check covered 44 pairs. At 7,601 sampled lunar positions the minimum nominal pin-to-slot margin was about 7.16 µm.

* The selector cleared the static solids at 97 aligned pull positions. A separate sweep checked 193 prescribed detent shapes. The mathematical engagement test checked 241 positions. No sampled position selected two hubs. The leaf motion is prescribed, so this result does not establish elastic feasibility.
* The spindle could enter the hollow arbor from the rear in the aligned orientation, followed by the keyed sleeve from the front. Both miter gears cleared at the 12 sampled phases used for the backlash check.

## Limits before manufacture

The larger round spindle section is 0.334 mm in diameter. At a modeled spring torque of 1.812 N·mm, the nominal round-section shear estimate is 247 MPa. At a hypothetical 3 N·mm input it rises to 410 MPa. These figures use the solid round-shaft expression 16T/(πd³). The flat, sleeve, lugs, local fillets and contacts need their own strength analysis. A split friction bush inside the crown is intended to limit torque. Its breakaway torque has to be measured against actual running resistance, setting resistance and the weakest loaded interface.

The new hardware defines a proposal for each previously flagged interface. It remains an unbuilt prototype. Thread envelopes omit thread forms and fits are nominal. No production tolerance stack, physical assembly trial, fatigue life, shock rating, seal pressure, winding life or timekeeping accuracy has been established. The movement should stay at design review until tested.

Start with a winding fixture carrying the crown core, tube, stem, detent, cam, fork, spindle and three hubs. Test engagement from arbitrary phases in both directions and verify release under reversal. Measure pull force, overtravel, spring recovery and the two slip thresholds at the crown and drum. Then test a complete running-train bridge pair under load, followed by the calendar plates, reader reset and final casing.
