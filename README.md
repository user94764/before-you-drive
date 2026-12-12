# Before You Drive

[Open the route preview](https://user94764.github.io/before-you-drive/) ·
[Start at the Austin Building](https://user94764.github.io/before-you-drive/#austin-mcd)

Leo Wang · STAT 3255 · University of Connecticut · Fall 2026

Which parts of a drive around Storrs have a history of crashes?
Pick a starting point and destination to see the sections of CT 195
along your route. The app uses a fixed historical snapshot. Plan before
you leave and check current directions separately.

## Try it in class

1. The default trip goes from Downtown Storrs Parking Garage to the
   CVS on Middle Turnpike. Expand the list to explore eight sections.
2. Find the section at miles 8.61–9.34. It had 20 matched crashes in
   2021–2025. Only 18 enter the rate because traffic data stop in 2024.
3. Search for Austin and McDonald's. The preview now has 27 sections.
   Click a section to zoom to it. Each count covers the full section.
4. Open the clock and select **Find the peak**. The 5–6 p.m. total of
   159 covers all of Mansfield across five years. The clock shows local
   time. Its color follows historical counts for that hour.
5. **Open in Google Maps** sends the two endpoints to Google when
   selected. Google chooses its own route. The preview does not send
   road colors or change Google Maps.

## Reading the map

The analysis matches eligible road crashes to CT 195 sections using
the reported road name and location type. A crash must be within 20 m
of the closest section and at least 5 m closer to that section than to
the next. Ambiguous locations are left out. Intersections are checked
separately using both road names and a 100 m radius at Dog Lane and
CT 89. The blue rings show those counts. Keep them separate from
section totals to avoid double counting.

The traffic viewer covers 172 sections of CT 195, including 160 in
Tolland County and 118 in Mansfield. For each year, multiply annual
average daily traffic by days in the year and section length in miles.
Add the four years of driving, then divide matched crashes for the
same years by that total and multiply by one million.

| Mansfield section | Crashes, 2021–2024 | Vehicle-miles | Crashes per million vehicle-miles |
| --- | ---: | ---: | ---: |
| Near Middle Turnpike | 18 | 10,134,298 | 1.78 |
| Near Bolton Road | 5 | 405,453 | 12.33 |
| All 118 sections combined | 250 | 159,124,715 | 1.57 |

The app colors 41 sections that met the display rule of at least three
matches across at least two years in 2021–2025. It shows only those
encountered on the chosen route. Green is below the combined rate,
amber starts at that rate and red starts at twice that rate. Gray means
no displayed rate. These thresholds are project choices. A short
section or a small count can make the rate change sharply. The map
cannot estimate your odds of a crash or identify the safest route.

## Run and check

Open `docs/index.html` locally or serve `docs/` as a static site. No
API key, package installation, or build step is needed. Run
`python verify.py` with Python 3.9+ to check the bundled totals, rate
calculations, and road links. These are checks on the snapshot. The
repository does not include individual crash reports or rebuild the
original spatial matches.

The local road graph uses distance and mapped one-way restrictions.
It can miss turn restrictions and precise entrances. A place pin may
represent a building or housing area rather than a driveway. The app
processes searches in the browser. It does not request GPS access.

## Sources and credits

- [Connecticut Crash Data Repository](https://www.ctcrash.uconn.edu/)
  and [public crash layer](https://gis.cti.uconn.edu/arcgis/rest/services/Crash_Dashboards/ConnecticutCrash/FeatureServer/0).
  Mansfield road counts cover 2021–2025, from the November 2026 snapshot.
- [CTI State Segments](https://gis.cti.uconn.edu/arcgis/rest/services/CTI/Streetlight_AADT/FeatureServer/4).
  CTDOT traffic estimates for 2021–2024, using the December 2026 extract.
- [OpenStreetMap contributors](https://www.openstreetmap.org/copyright).
  The local road and place database in [atlas.js](docs/atlas.js) is
  available under the [Open Database License](https://opendatacommons.org/licenses/odbl/1-0/).
- [Leaflet 1.9.4](https://leafletjs.com/) uses the
  [BSD 2-Clause license](docs/leaflet-license.txt).
- Codex assisted with programming, visualization, research and
  documentation. This is a student project, independent of UConn and CTDOT.
