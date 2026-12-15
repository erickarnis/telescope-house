# Telescope House

A relocatable, motorized enclosure concept for the Sky-Watcher Virtuoso GTi 150P. [V4](V4/Design.md) uses a removable skid base and four nesting panels. Wind resistance, anchoring and automatic closure still need physical testing.

[Interactive model](V4/Observatory.html) · [Budget in CAD](V4/Budget.csv) · [Verification results](V4/Verification.txt)

## Views

| Open | Closed | Transport |
| --- | --- | --- |
| ![Telescope with panels open](V4/Open.png) | ![Closed enclosure](V4/Closed.png) | ![Upper section separated from the base](V4/Split.png) |

## Open the model on macOS

The viewer runs offline in a WebGL 2 browser. To download and open it, run

```sh
git clone https://github.com/erickarnis/telescope-house.git
cd telescope-house
open V4/Observatory.html
```

For CAD edits, start with [Observatory.py](V4/Observatory.py). The [design notes](V4/Design.md#verification) include commands to regenerate the STEP files and repeat the checks.
