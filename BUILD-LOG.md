# Telescope House build log

## December 15, 2026 · Design studies

The results below come from CAD and simulations. No physical prototype has been tested.

1. **V1 blocked part of the horizon.** The covers needed 3,649 mm of width through their travel. At zero elevation, the enclosure blocked the centre of the view in 176 of 1,440 sampled directions. Another 130 directions lost part of the 150 mm beam.
2. **V2 nested the covers.** Four curved panels reduced the width to 1,572 mm and cleared the sampled horizon. The two drives and timed engagement between panels added parts that could bind.
3. **V3 linked the panels to one drive.** Separate cable radii let the outer panels rotate 90° while the inner panels turn 45°. Raising the table increased ground clearance. The front guard left only 21 mm below the estimated horizontal beam.
4. **V4 removed the permanent foundation.** The upper section separates from a braced skid base. A first pass at the base placed a bracket inside a runner. Moving the bracket resolved the overlap in the [joint check](V4/JointCheck.py). The drive still projects 348 mm below the joint, so transport requires a cradle. Sharing the base with the telescope also creates a path for vibration.

## Measurements that would help

1. **Telescope fit.** On a Virtuoso GTi 150P, measure the height of the horizontal tube centre above the supporting table. The model assumes 355 mm. Include the camera and focuser arrangement if you check the swing envelope.
2. **Image stability.** Compare settling times on the proposed base and a stable reference support with the same target, magnification and slew. Report the wind conditions and how you determined when the image settled.
3. **Weather and power loss.** Share test results from comparable enclosures, especially where frost, cable slack or a stalled panel prevented closure. The V4 controls are a simulation. There is no tested drive, wiring diagram or automatic recovery system yet.

[Open an issue](https://github.com/erickarnis/telescope-house/issues/new) with the version, setup, units, observations and any proposed change. Distinguish measurements from estimates. Remove coordinates and private network information from photos and logs. Keep local settings in `.local/`.

For a hardware change, include a dated description, retain the [license notices](LICENSE.md) and report which [checks](V4/Design.md#verification) you ran. Include any new clearance or load assumptions.
