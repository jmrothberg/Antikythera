# JMR’s Antikythera Watch · Movement 04

**Engineering review · 12 December 2026 · Unbuilt 42 mm prototype**

[Inspect the carrier](https://jmrothberg.github.io/Antikythera/Watch.html#joint-Carrier) · [Watch the 36-second assembly study](https://jmrothberg.github.io/Antikythera/Social/Watch-attachments.mp4)

## How to read the model

Select **Attachments**, then choose or tap a part. Gold marks the selected part, green marks its immediate supports and gray marks related pieces. **Trace to case** shows the modeled support branches and lists one route as clickable links. **Separate layers** offsets the pieces for inspection. Return the slider to zero to see their actual reference positions. The exploded view does not simulate a physical extraction. The moving watch and static inspection share the same geometry.

Each of the 501 registered solids in the default watch has an entry. Separate regions of an integral piece can have separate names, such as the head and shank of a screw. This is a geometry count, not a purchasing quantity. The alternate calendar scales, optional explanatory overlays and decorative strap hardware are outside this register. The case middle is called CaseWall in the inspector and Case/Seat.stl in the geometry archive.

## Where the loads go

The architecture follows the distinction between the movement structure and its casing. [Horopedia describes the main plate and bridges](https://horopedia.org/bridges-en/) as the frame supporting moving and fixed components. Its [uncasing guide](https://horopedia.org/to-uncase/) explains releasing the stem and case fixings. See also the [ETA 6498-1 technical communication, page 19](https://portal.eta.ch/en/technicaldocuments/index/pdf/id/1915/#page=19). The dimensions, carrier, pin locations and stacked bridges here are proposals specific to this watch.

| Start in the inspector | Connection to the case | What to inspect |
|---|---|---|
| [Carrier](https://jmrothberg.github.io/Antikythera/Watch.html#joint-Carrier) | Four slotted screws clamp the movement ring to bosses on the case shoulder. | Two fixed Ø0.334 mm pins enter a round hole and a relieved slot. The round pin locates the ring laterally. The slot sets angular alignment while allowing pin-spacing error. |
| [Power stack](https://jmrothberg.github.io/Antikythera/Watch.html#joint-Bolt_Power_A) | Guide, arbor bridge, two annual rails, selector and correction cap share paired screws through compression sleeves to the ring. | The grip is about 6.38 mm on a Ø0.418 mm shank. Test preload and deflection of this long stack before cutting the final plates. |
| [Crown saddle](https://jmrothberg.github.io/Antikythera/Watch.html#joint-Saddle) | Socket, two bushes, integral carrier feet, rail, saddle, winding bridge, power stack and carrier. | The tube seats independently in the case. A broached socket takes the sliding square. The stem must be removable without dismantling this bridge. |
| [Click cover](https://jmrothberg.github.io/Antikythera/Watch.html#joint-SlideCheek0) | Two screws pass through the cover and guides into the winding bridge. A separate screw holds the leaf heel. | Check cheek spacing, click travel and spring root restraint. The return spring still needs a qualified root joint. |
| [Balance staff](https://jmrothberg.github.io/Antikythera/Watch.html#joint-Staff_balance) | Two hole jewels guide the pivots between front and rear train bridges. Each bridge is supported at both ends by the Train and Counter stacks. | Two cap stones limit end travel. Each lipped setting has a pilot in a counterbore. The enlarged shock spring is illustrative. |
| [Escape pin](https://jmrothberg.github.io/Antikythera/Watch.html#joint-Pin00) | Each of 15 fixed pins seats in an individual escape-wheel bore. The wheel runs on a staff in two jeweled seats. | A fixed working pin does not rotate in its root. Verify stake retention, projection, pallet lock and release. |
| [Dial feet](https://jmrothberg.github.io/Antikythera/Watch.html#joint-Dial_foot_1) | Two screws enter the feet through the front rail. Four rails span both Hours and Setting stacks. | Attach feet to the dial backing and fasten to the front rail before placing the obstructing layers. The backing joint remains open. |
| [Astronomical deck](https://jmrothberg.github.io/Antikythera/Watch.html#joint-Deck) | Four headed ties and rear screws clamp the continuous plates. Ties 03 and 04 trap the two side straps under shortened rear spacers. The straps bolt to the carrier. | The other eight ties seat in blind bosses under the two rear spirals. Specify their drive, retention and thread depth. |
| [Lunar pin](https://jmrothberg.github.io/Antikythera/Watch.html#joint-Kpin) | The shoulder is fixed to k1, the tip slides freely in k2, and both wheels run on the eccentric step carried by e4. The concentric shafts return the load to plate bushes. | Keep the working tip free. Check the step keeper, sliding friction, surface finish and slot margin. |
| [Rear reader](https://jmrothberg.github.io/Antikythera/Watch.html#joint-CursorG) | A captive slider passes through the reader with a collar below it. The reduced tip runs in the spiral. The reader shaft is bushed at both ends. | The collar lock and end-of-track reset remain open. |

## Assembly and service constraints

1. Establish the case shoulder, boss pattern and locator seats. Fit the two dowels and check the ring against them without forcing the slot. The shoulder takes axial load.
2. Assemble the movement outside the case. Fit the bushes and jewel settings, measure them installed and check pivot freedom before tightening the bridges. The 69 scheduled seats comprise 18 hole jewels and 51 bushes. The two additional cap jewels and two horizontal socket bushes are separate.
3. Fit both dial screws before closing the rear dial bridges, setting train and astronomical deck. Fit the two epoch shoulder screws before the crossing wheels and strap, and the third and fourth civil shoulder screws before the rear spiral and deck obstruct access. Install Bolt_East_A before the crown saddle. The inspector lists each obstruction individually.
4. Verify bridge closure without using screws to force pivots into holes. Check endshake, free running, spring clearance and the winding and correction paths on a bench fixture. The model does not prove this complete sequence.
5. With the tube, stem and covers separate, lower the movement through the rear opening. Seat the carrier over both locators. Install the four casing screws from the back. Fit the tube, insert the square into the socket and verify retention and all crown positions before closing the watch. The tube joint and stem release are unresolved.
6. The front gasket and rear seat lie beneath removable bezels. Each bezel uses six screws. For service, remove rear closure, release and withdraw the stem, release the casing screws and lift the movement. Confirm the tube clearance and release mechanism on a fixture before attempting this on hardware.

## What passed

* All 501 exported solids were closed and positive. The rest-pose test detected no overlap above the configured threshold. All 629 support links terminate at the case without a cycle. The minimum surface distance for each link is recorded in the local joint register. Proximity alone cannot demonstrate retention.
* The nominal rear insertion envelope cleared the case bore, shoulder and six local bosses. The locator holes and stem extraction were sampled at 11 axial positions each. A straight driver envelope cleared 16 exterior or casing screws in their intended service states. Of 33 internal approaches, 26 cleared with the case removed and seven require the order above.
* Axes, engaged depth and nominal gaps were checked for the 69 pivot seats. Fixed pin roots and stud locations, screw envelopes and eight blind satellite seats were checked separately. The modeled pivot gap is about 3 µm radial. This is a design assumption pending a production tolerance study.
* The original 41 astronomical wheels and 21 mesh relations were preserved. The solver comparison covered 761 epochs over 76 years. The combined tooth check covered 44 pairs. At 7,601 sampled lunar positions the minimum nominal pin-to-slot margin was about 7.16 µm.

## Before manufacture

**Keep this at prototype review.** The inspector's **Open design** filter groups unresolved joints. The screw bodies represent envelopes without thread forms. The long bridge stacks, very thin rails, setting-screw engagement, spiral fastenings, press fits, oil retention, endshake, tube sealing, positive stem lock, keyless clutches, mainspring hooks, hairspring attachment and shock settings need detailed drawings and tests. The winding and setting animation uses ideal couplings. No manufacturing tolerance stack, strength, shock, waterproofing, wear life or complete tool-by-tool assembly has been validated.

Build and measure the case, carrier and winding-side assembly first. Verify repeatable alignment after tightening, stem removal, lateral crown load and click retention. Follow with a two-bridge running-train fixture to measure pivot losses and spring clearance before committing the astronomical plates.
