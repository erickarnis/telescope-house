# Virtuoso 150P V4 | Relocatable observatory

V4 moves by trailer and lifting equipment. It uses no concrete. The telescope and enclosure share a table frame above a removable base. One site visit sets it up, then local controls would run routine sessions. Expect inspections and occasional service, particularly after thaw, a storm or a fault. This is a CAD study. The joints, load capacity, weather sealing and automatic closure still need development.

Open Observatory.html offline in a WebGL 2 browser. Use Split to separate the two sections and Base to inspect the feet. The telescope is removed in these views. Open and Closed show the operating geometry. Drive and Frame hide parts for inspection. The outage and snow buttons animate scenarios independently of the control tests.

## Site and transport

1. Two treated timber runners, braced posts and crosspieces sit on four reusable spreader pads. The concept assumes level, compacted, free-draining granular support on suitable soil. The pads carry weight and distribute pressure. Check settlement, frost heave, drainage and differential movement at the actual site.
2. The gold tabs mark potential connections for removable tie-downs. No ground anchors are included in the geometry. Select and verify the whole load path for wind uplift, lateral load and overturning in closed, open and stalled positions, plus snow loads. Include the brackets and straps. Do not rely on the mass or assume one anchor per tab. Keep restraints clear of moving panels. [Removable anchor example](https://www.spirafix.com/temporary-fixings) and [soil and load guidance](https://www.spirafix.com/specification/load-charts). Arrange [Ontario utility locates](https://ontariodigauthority.ca/locates-overview/) and check private services before penetrating the ground.
3. Plan for separate transport of the optics, upper section and base. The base can break down further. Leave the spring mechanism assembled. Provide positive panel restraints, stored-energy isolation, rated lift connections and a supported cradle before attempting a move. None is designed here. The drive extends 348 mm below the joint plane. Never support the upper section on its drive cabinet.
4. At each new site verify bearing, anchors, level, alignment, cable paths, motor travel, weather inputs and pointing. Repeat the outage test with a dummy load before installing optics. Earth anchors and pads can leave holes and a gravel patch.

| Item | Nominal envelope in mm | Estimated mass |
|---|---|---|
| Base including pads | 1,370 × 1,370 × 890 | 102 kg |
| Closed upper section without telescope or cradle | 1,486 × 1,392 × 1,514 | 99 kg |
| Assembled, closed | 1,486 × 1,392 × 2,056 | 201 kg excluding telescope and anchors |

Allow 1,572 mm total moving width plus extra room for wind deflection, drifted snow, service and anchors. The lowest panel edge clears bare level ground by 668 mm. This clearance gives no snow load rating. Moving.csv uses model volumes, assumed densities and equipment allowances. Wet lumber and actual hardware can change transport weights. Weigh the finished sections before planning a lift.

## Remote use

A common frame keeps the telescope and panels together during uniform ground movement. It also carries wind and motor vibration to the telescope. First build the lower frame and a mock table with dummy weight. Measure image settling after a slew, vibration in wind, and level repeatability after unloading and reinstalling. Compare with the same telescope on a stable support. Test one complete move before committing to this layout.

The nominal tube centre is 355 mm above the table. The front guard leaves only 21 mm clearance below a horizontal 150 mm on-axis beam. Measure the real mount, cables, focuser and camera through their full range. The sightline check excludes off-axis field angles, site obstacles and frame deformation.

The V3 winch concept pulls four lines through a 62.8 mm stroke. Outer leaves rotate 90° and inner leaves 45°. Individual return springs, release coupling, passive speed control and independent closure sensing still need rated hardware and physical tests. Loads.py gives ideal gravity and spring estimates. Wind, ice, friction, jams and line failures can defeat closure. Test on a guarded rig with dummy optics, including power loss mid-travel, stalled panels and frozen seals.

Interlocks.mjs is a simulation. Level drift inhibits opening or requests closure during operation. A real controller needs a calibrated tilt sensor, fresh data, verified clear travel, a defined response to racking, and a fresh pointing check after movement. A jam or ice buildup can require a site visit. Daylight operation stays inhibited pending independent solar protection. No live telescope control, remote recovery, autofocus or bird tracking is implemented.

## Cost in Canadian dollars

Budget.csv includes C$165 to C$335 for the support and C$265 to C$570 for site materials before tax and contingency. This includes a provisional C$175 to C$350 for removable tie-downs. The full enclosure totals C$2,983 with donor parts or C$4,998 at planning prices after 13% HST and a 20% reserve. These are allowances, not supplier quotes. V3 excluded site costs. The upgrade buys relocation flexibility.

Assumes existing mains and Wi-Fi, DIY labour and an existing telescope. Excludes transport, rigging, cradle, site engineering, real load tests, new utility service, cameras and daylight protection. Reprice the anchors, tilt monitoring, spring returns and damping after equipment selection.

## Verification

Verification.txt records geometry, motion, loads, sightlines and simulated control checks. The split test checks bounding boxes on vertical removal with fasteners released. Seven positions check one side of the mirrored panel geometry against fixed parts and the other leaf. STEP files show nominal solids. Bolt holes, joints, cable routes, lift points and fabrication tolerances require detailing.

To repeat the numerical checks from the extracted V4 directory with uv, Python 3 and Node installed, run these commands.

```
uv run Observatory.py
uv run --python 3.12 --with cadquery JointCheck.py
python3 Estimate.py
python3 Loads.py
node Sightlines.cjs
node --input-type=module -e "import {tests} from './Interlocks.mjs'; console.log(tests())"
```

The HTML and still images are snapshots. Run python3 .work/pack.py after a geometry change to embed Geometry.json with the bundled viewer. Refresh the stills separately if the design changes.
