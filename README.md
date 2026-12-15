# Telescope House

[Explore the 3D model](https://erickarnis.github.io/telescope-house/) of a portable, motorized enclosure for the Sky-Watcher Virtuoso GTi 150P. V4 is an open hardware design study for remote astronomy and wildlife observation. [Wind resistance, weather sealing and unattended closure](V4/Design.md#remote-use) still need physical tests.

| Open | Closed | Transport |
| --- | --- | --- |
| ![Telescope with panels open](V4/Open.png) | ![Closed enclosure](V4/Closed.png) | ![Upper section separated from the base](V4/Split.png) |

[Design notes](V4/Design.md) · [Cost estimates in CAD](V4/Budget.csv) · [Build log and open questions](BUILD-LOG.md) · [Verification results](V4/Verification.txt) · [Licenses](LICENSE.md)

## Open the model offline

On macOS with Git and a WebGL 2 browser, run

```sh
git clone https://github.com/erickarnis/telescope-house.git
cd telescope-house
open V4/Observatory.html
```

On other systems, [download the ZIP](https://github.com/erickarnis/telescope-house/archive/refs/heads/main.zip), extract it and open `V4/Observatory.html` in your browser.

To adapt the enclosure, edit [the parametric model](V4/Observatory.py) and [repeat the checks](V4/Design.md#verification). The [hardware design](LICENSES/CERN-OHL-P-2.0.txt), [software](LICENSES/MIT.txt) and [documentation](LICENSES/CC-BY-4.0.txt) have separate licenses.
