# JMR’s Antikythera Watch · Movement 05

**Engineering review · 12 December 2026 · Unbuilt 42 mm prototype**

[Try the three crown positions](https://jmrothberg.github.io/Antikythera/Watch.html#changeover) · [Inspect all 25 revisions](https://jmrothberg.github.io/Antikythera/Watch.html#revisions) · [Inspect the carrier](https://jmrothberg.github.io/Antikythera/Watch.html#joint-Carrier) · [Watch the 36-second changeover film](https://jmrothberg.github.io/Antikythera/Social/Watch-changeover.mp4)

## How to read the model

Select **Attachments**, then choose or tap a part. Gold marks the selected part, green marks its immediate supports and gray marks related pieces. **Trace to case** shows the modeled support branches and lists one route as clickable links. **Separate layers** offsets the pieces for inspection. Return the slider to zero to see their actual reference positions. The exploded view does not simulate a physical extraction. The moving watch and static inspection share the same geometry.

Each of the 536 registered solids in the default watch has an entry. Separate regions of an integral piece can have separate names, such as the head and shank of a screw. This is a geometry count, not a purchasing quantity. The alternate calendar scales, optional explanatory overlays and decorative strap hardware are outside this register. The case middle is called CaseWall in the inspector and Case/Seat.stl in the geometry archive.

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
| [Balance staff](https://jmrothberg.github.io/Antikythera/Watch.html#joint-Staff_balance) | Two hole jewels guide the pivots between front and rear train bridges. Each bridge is supported at both ends by the Train and Counter stacks. | Two cap stones limit end travel. Each lipped setting has a pilot in a counterbore. The true-size axial retainers sit beneath annular lips. The enlarged shock setting is illustrative. |
| [Escape pin](https://jmrothberg.github.io/Antikythera/Watch.html#joint-Pin00) | Each of 15 fixed pins seats in an individual escape-wheel bore. The wheel runs on a staff in two jeweled seats. | A fixed working pin does not rotate in its root. Verify stake retention, projection, pallet lock and release. |
| [Dial feet](https://jmrothberg.github.io/Antikythera/Watch.html#joint-Dial_foot_1) | Two screws enter the feet through the front rail. Four rails span both Hours and Setting stacks. | Attach feet to the dial backing and fasten to the front rail before placing the obstructing layers. Brazed spigots locate the backing before enameling. |
| [Astronomical deck](https://jmrothberg.github.io/Antikythera/Watch.html#joint-Deck) | Four headed ties and rear screws clamp the continuous plates. Ties 03 and 04 trap the two side straps under shortened rear spacers. The straps bolt to the carrier. | The other eight ties seat in blind bosses under the two rear spirals. Specify their drive, retention and thread depth. |
| [Lunar pin](https://jmrothberg.github.io/Antikythera/Watch.html#joint-Kpin) | The shoulder is fixed to k1, the tip slides freely in k2, and both wheels run on the eccentric step carried by e4. The concentric shafts return the load to plate bushes. | Keep the working tip free. Check the step keeper, sliding friction, surface finish and slot margin. |
| [Rear reader](https://jmrothberg.github.io/Antikythera/Watch.html#joint-CursorG) | A captive slider passes through the reader with a collar below it. The reduced tip runs in the spiral. The reader shaft is bushed at both ends. | At the end of the track, remove the rear closure, release the clip, lift the follower and refit it at the start. The animation resets automatically. |

## The 25 revisions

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
3. Fit both dial screws before closing the rear dial bridges, setting train and astronomical deck. Fit the two epoch shoulder screws before the crossing wheels and strap, and the third and fourth civil shoulder screws before the rear spiral and deck obstruct access. Install Bolt_East_A before the crown saddle and the click screw before the selector fork. The inspector lists each obstruction individually.
4. Insert the flat spindle through the hollow winding arbor from the rear with both drive lugs aligned. Fit the square sleeve from the front and install the grooved collar. Fit the fork, follower and cam. The sleeve and spindle insertion checks isolate the relevant mating parts. Verify bridge closure without using screws to force pivots into holes. Check endshake, free running, spring clearance and the winding and correction paths on a bench fixture. The model does not prove this complete sequence.
5. With the tube, stem and covers separate, lower the movement through the rear opening. Seat the carrier over both locators. Install the four casing screws from the back. Fit the tube, insert the square into the socket and verify retention and all crown positions before closing the watch. Leave the front open to engage the blade in the stem groove and install both clip screws.
6. The front gasket and rear seat lie beneath removable bezels. Each bezel uses six screws. For service, remove the front bezel and crystal, remove both clip screws and lift the clip before withdrawing the stem. Remove the rear closure and casing screws before lifting the movement. Confirm the entire sequence on a fixture.

## What passed

* All 536 exported solids were closed and positive. The rest-pose test detected no overlap above the configured threshold. All 669 support links terminate at the case without a cycle. The minimum surface distance for each link is recorded in the local joint register. Proximity alone cannot demonstrate retention.
* The nominal rear insertion envelope cleared the case bore, shoulder and six local bosses. The locator holes and stem extraction were sampled at 11 axial positions each. A straight driver envelope cleared 16 exterior or casing screws in their intended service states. Of 37 screened internal driver approaches, 29 cleared with the case removed and eight require the order above. This screen covers the listed screwheads, not every possible assembly tool.
* Axes, engaged depth and nominal gaps were checked for the 69 pivot seats. Fixed pin roots and stud locations, screw envelopes and eight blind satellite seats were checked separately. The modeled pivot gap is about 3 µm radial. This is a design assumption pending a production tolerance study.
* The original 41 astronomical wheels and 21 mesh relations were preserved. The solver comparison covered 761 epochs over 76 years. The combined tooth check covered 44 pairs. At 7,601 sampled lunar positions the minimum nominal pin-to-slot margin was about 7.16 µm.

* The selector cleared the static solids at 97 aligned pull positions. A separate sweep checked 193 prescribed detent shapes. The mathematical engagement test checked 241 positions. No sampled position selected two hubs. The leaf motion is prescribed, so this result does not establish elastic feasibility.
* The spindle could enter the hollow arbor from the rear in the aligned orientation, followed by the keyed sleeve from the front. Both miter gears cleared at the 12 sampled phases used for the backlash check.

## Limits before manufacture

The larger round spindle section is 0.334 mm in diameter. At a modeled spring torque of 0.775 N·mm, the nominal round-section shear estimate is 106 MPa. At a hypothetical 3 N·mm input it rises to 410 MPa. These figures use the solid round-shaft expression 16T/(πd³). The flat, sleeve, lugs, local fillets and contacts need their own strength analysis. A split friction bush inside the crown is intended to limit torque. Its breakaway torque has to be measured against actual running resistance, setting resistance and the weakest loaded interface.

The new hardware defines a proposal for each previously flagged interface. It remains an unbuilt prototype. Thread envelopes omit thread forms and fits are nominal. No production tolerance stack, full assembly sequence, fatigue life, shock rating, seal pressure, winding life or timekeeping accuracy has been established. The movement should stay at design review until tested.

Start with a winding fixture carrying the crown core, tube, stem, detent, cam, fork, spindle and three hubs. Test engagement from arbitrary phases in both directions and verify release under reversal. Measure pull force, overtravel, spring recovery and the two slip thresholds at the crown and drum. Then test a complete running-train bridge pair under load, followed by the calendar plates, reader reset and final casing.
