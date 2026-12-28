# DATE Authors Atlas

**Open the atlas: https://atlas-science.github.io/DATE_atlas/**

A map of the people of **DATE (Design, Automation and Test in Europe)**, the large European
conference on electronic design automation, held every year since 1998.

- Every circle is a person who wrote a paper at DATE, gave a keynote or a talk, sat on a panel
  or chaired a session.
- A line joins two people who wrote a paper together. A thicker line means more joint papers.
- People linked by a chain of co-authors (a co-author of a co-author, and so on) form a *group*.
  The colours show the largest groups.

Click a circle to see the person's DATE papers and co-authors.
Type a name or a word of a title in the search box.

## What is inside

| | |
|---|---|
| Conferences in the atlas | 29 of 29 (DATE 1998 to 2026) |
| Papers | 7729 |
| Industry papers (Designers' Forum and industrial sessions; counted apart) | 269 |
| Posters (counted apart) | 974 |
| Keynotes, panels and invited talks | 754 |
| Sessions | 2244 |
| Authors | 18592 |
| People without a paper (chairs, speakers) | 686 |
| Co-author links | 78062 |

The exact numbers of the current build are in [`data/stats.json`](data/stats.json).

## Where the data come from

From **dblp**, the computer science bibliography (https://dblp.org/db/conf/date/): the tables of
contents of the proceedings of every DATE (and of the Designers' Forum of DATE 2006), with all papers
and their authors, read from the dblp XML dump (https://dblp.org/xml/, free under CC0).

The sessions, the session chairs, the keynotes and the panels come from the programmes on the DATE
web sites (2012-2026, https://date26.date-conference.com/archive) and from the tables of contents of the
DATE proceedings archive (1998-2011, https://past.date-conference.com/proceedings-archive/).
Each paper is put into its session; a keynote or a panel that dblp lists as a paper is shown as a
keynote or a panel.
`tools/import_dblp.py` turns both into one text file per year in [`data/programs/`](data/programs/).

**Papers that dblp misses**: every year was compared with Crossref (the DOI registry of the IEEE
proceedings), title by title. The few papers of the proceedings that dblp does not list are added from
Crossref; they are listed in [`data/additions.tsv`](data/additions.tsv).

**Industry papers** are a category of their own too: the papers of the Designers' Forum, which DATE describes as
a track for practical, industry-oriented design experiences, and of the sessions called "industrial". The list of
these sessions is in [`data/atlas.yaml`](data/atlas.yaml) (field `kinds`).

**Posters** are a category of their own (labelled "poster", counted apart from papers): the papers of the
interactive presentation, poster and late breaking results sessions, and the PhD Forum posters, which are
not in the proceedings and come only from the programmes (`tools/add_programme_posters.py`; posters known
from elsewhere are in [`data/extra-programme/`](data/extra-programme/)).
Dates and places of the conferences are in [`data/workshops.yaml`](data/workshops.yaml).

## How a person is found

dblp gives every author an id of their own and keeps people with the same name apart
("Gang Li 0001", "Gang Li 0015"). The atlas follows dblp exactly: one dblp person is one circle,
and the circle links to the person's dblp page.
A chair or a speaker gets a dblp id only when exactly one dblp person fits the printed name.
A name printed only with initials ("J. Henkel") is linked only to a DATE author; when that is not
possible, it is left out and named in a comment at the top of the file of that year.
If dblp is wrong (one person split in two, or two people joined), the fix is a line in
[`data/people.yaml`](data/people.yaml). Even better, tell dblp, so that every user of dblp gets the fix.

## Workshops held together with the conference

Every workshop that was held only together with DATE and that had its own organizers and its own call for papers
(or its own programme committee) has a small atlas of its own, in a folder of this repository (data in
`<folder>/data/`, page in `docs/<folder>/`, built with `ATLAS_SUB=<folder> python3 tools/build_atlas.py`). The data are
written by `tools/import_workshops.py` from the three tables `data/sources/workshop*.tsv`: the programmes of the
workshops and, where a workshop published proceedings, their dblp records. Their papers are not a part of the DATE
proceedings, so they are not counted among the DATE papers. In the joint atlas of all conferences each workshop is a
galaxy of its own inside the DATE galaxy.
Workshops that also met with other conferences or on their own have atlases of their own in other repositories:
[SCOPES](https://atlas-science.github.io/SCOPES_atlas/), [FMGALS](https://atlas-science.github.io/FMGALS_atlas/),
[MEDIAN](https://atlas-science.github.io/MEDIAN_atlas/), [TRUDEVICE](https://atlas-science.github.io/TRUDEVICE_atlas/),
[REES](https://atlas-science.github.io/REES_atlas/), [AxC](https://atlas-science.github.io/AxC_atlas/),
[SDD](https://atlas-science.github.io/SDD_atlas/).
Workshops with invited talks only, user meetings and industry days are not in.

| Workshop | Full name | Years | Folder |
|---|---|---|---|
| [3D Integration](https://atlas-science.github.io/DATE_atlas/threedint/) | Workshop on 3D Integration: Applications, Technology, Architecture, Design, Automation, and Test | 2009, 2010, 2011, 2012, 2013, 2014, 2015, 2022, 2023, 2024, 2025 | [`threedint/`](threedint/) |
| [M-BED](https://atlas-science.github.io/DATE_atlas/mbed/) | Workshop on Model Based Engineering for Embedded Systems Design | 2010, 2011 | [`mbed/`](mbed/) |
| [PPES](https://atlas-science.github.io/DATE_atlas/ppes/) | Workshop Bringing Theory to Practice: Predictability and Performance in Embedded Systems | 2011 | [`ppes/`](ppes/) |
| [NeuComp](https://atlas-science.github.io/DATE_atlas/neucomp/) | International Workshop on Neuromorphic and Brain-Based Computing Systems | 2013, 2015 | [`neucomp/`](neucomp/) |
| [WICERT](https://atlas-science.github.io/DATE_atlas/wicert/) | Workshop on Industry-Driven Approaches for Cost-effective Certification of Safety-Critical, Mixed-Criticality Systems | 2013 | [`wicert/`](wicert/) |
| [3PMCES](https://atlas-science.github.io/DATE_atlas/tpmces/) | Workshop on Performance, Power and Predictability of Many-Core Embedded Systems | 2014 | [`tpmces/`](tpmces/) |
| [Dependable GPU Computing](https://atlas-science.github.io/DATE_atlas/dgpu/) | International Workshop on Dependable GPU Computing | 2014 | [`dgpu/`](dgpu/) |
| [DUHDe](https://atlas-science.github.io/DATE_atlas/duhde/) | Workshop on Design Automation for Understanding Hardware Designs | 2014, 2015, 2016, 2017, 2018, 2019 | [`duhde/`](duhde/) |
| [ES4CPS](https://atlas-science.github.io/DATE_atlas/es4cps/) | International Workshop on Engineering Simulations for Cyber-Physical Systems | 2014 | [`es4cps/`](es4cps/) |
| [Designing with Uncertainty](https://atlas-science.github.io/DATE_atlas/uncert/) | Workshop on Designing with Uncertainty: Opportunities and Challenges | 2015 | [`uncert/`](uncert/) |
| [HIS](https://atlas-science.github.io/DATE_atlas/his/) | Workshop on Heterogeneous Architectures and Design Methods for Embedded Image Systems | 2015 | [`his/`](his/) |
| [MiFi](https://atlas-science.github.io/DATE_atlas/mifi/) | International Workshop on Model-Implementation Fidelity | 2015, 2016 | [`mifi/`](mifi/) |
| [OPTICS](https://atlas-science.github.io/DATE_atlas/optics/) | International Workshop on Optical/Photonic Interconnects for Computing Systems | 2015, 2016, 2017, 2018, 2019 | [`optics/`](optics/) |
| [Emerging Memory Solutions](https://atlas-science.github.io/DATE_atlas/emergmem/) | International Workshop on Emerging Memory Solutions | 2016, 2017, 2018 | [`emergmem/`](emergmem/) |
| [ERMAVSS](https://atlas-science.github.io/DATE_atlas/ermavss/) | Workshop on Early Reliability Modeling for Aging and Variability in Silicon Systems | 2016 | [`ermavss/`](ermavss/) |
| [RES4ANT](https://atlas-science.github.io/DATE_atlas/res4ant/) | International Workshop on RESource Awareness and Application Auto-tuning in Adaptive and heterogeNeous compuTing | 2016 | [`res4ant/`](res4ant/) |
| [ESIIT](https://atlas-science.github.io/DATE_atlas/esiit/) | International Workshop on Embedded Software for the Industrial IoT | 2018, 2019 | [`esiit/`](esiit/) |
| [ASD](https://atlas-science.github.io/DATE_atlas/asd/) | International Workshop on Autonomous Systems Design | 2019, 2020 | [`asd/`](asd/) |
| [OSDA](https://atlas-science.github.io/DATE_atlas/osda/) | Workshop on Open-Source Design Automation | 2019, 2023, 2024 | [`osda/`](osda/) |
| [CIM](https://atlas-science.github.io/DATE_atlas/cimws/) | Workshop on Computation-In-Memory: from Device to Applications | 2020 | [`cimws/`](cimws/) |
| [eARTS (ARTe)](https://atlas-science.github.io/DATE_atlas/earts/) | European Automotive Reliability, Test and Safety Workshop (2021: Automotive Reliability and Test in Europe, ARTe) | 2021, 2022 | [`earts/`](earts/) |
| [RESCUE](https://atlas-science.github.io/DATE_atlas/rescuews/) | Workshop on Interdependent Challenges of Reliability, Security and Quality | 2021 | [`rescuews/`](rescuews/) |
| [SLOHA](https://atlas-science.github.io/DATE_atlas/sloha/) | Workshop on System-level Design Methods for Deep Learning on Heterogeneous Architectures | 2021 | [`sloha/`](sloha/) |
| [eSLM](https://atlas-science.github.io/DATE_atlas/eslm/) | European Workshop on Silicon Lifecycle Management | 2022 | [`eslm/`](eslm/) |
| [Sustainability in Security](https://atlas-science.github.io/DATE_atlas/sussec/) | Workshop on Sustainability in Security, Security for Sustainability | 2022 | [`sussec/`](sussec/) |
| [Eco-ES](https://atlas-science.github.io/DATE_atlas/ecoes/) | Workshop on Eco-design and circular economy of Electronic Systems | 2023, 2024, 2025 | [`ecoes/`](ecoes/) |
| [NanoSec](https://atlas-science.github.io/DATE_atlas/nanosec/) | Workshop on Nano Security: From Nano-Electronics to Secure Systems | 2023, 2024, 2025, 2026 | [`nanosec/`](nanosec/) |
| [OSSMPIC](https://atlas-science.github.io/DATE_atlas/ossmpic/) | Workshop on Open Source Solutions for Massively Parallel Integrated Circuits | 2025 | [`ossmpic/`](ossmpic/) |
| [ReCPS](https://atlas-science.github.io/DATE_atlas/recps/) | Workshop on Reactive Cyber-Physical Systems: Design, Simulation, and Coordination | 2026 | [`recps/`](recps/) |

## Not in yet

- University booth demos, the PhD forum of 1998-2011 and 2015-2020, and the tutorials of the programmes
  (only keynotes, panels and talks of special sessions are taken from the programmes).
- A few papers per year are not found in the programme and are shown without a session
  (most in 2022: 75 papers).
- Affiliations.

## One of several conference atlases

This atlas is built with the same tools and the same data format as the other conference atlases
(for example the [IWLS Authors Atlas](https://github.com/ATLAS-science/IWLS_ATLAS)). Every build also writes
[`docs/exchange.json`](docs/exchange.json) in the shared format described in
[`CONFERENCE-ATLAS.md`](CONFERENCE-ATLAS.md), so that a combined atlas can follow one person
across conferences.

## Files

| File | What it is |
|---|---|
| `data/atlas.yaml` | settings of this atlas: name, links, texts of the page |
| `data/programs/date<year>.txt` | the sessions, papers and talks of one conference ([format](data/programs/README.md)) |
| `data/workshops.yaml` | number, year, dates, place and dblp page of every DATE |
| `data/additions.tsv` | papers of the proceedings that dblp misses, added from Crossref |
| `data/sources/workshop*.tsv`, `tools/import_workshops.py` | the workshops held together with DATE, their editions and programmes |
| `data/people.yaml` | fixes to dblp, and the dblp id of every person |
| `data/authors.csv` | one line per person: name, papers, co-authors, group |
| `data/papers.csv` | one line per paper |
| `data/layout.json` | positions of the circles (kept between builds) |
| `docs/index.html`, `docs/atlas.js` | the web page (served by GitHub Pages) |
| `docs/exchange.json` | all data in the shared format of the conference atlases |
| `tools/` | the scripts below |

## Building it again

```
pip install -r requirements.txt
python3 tools/import_dblp.py dblp-date.tsv --programme prog --names person-names.tsv.gz 1998 ... 2026
                                       # programme files from a dblp export and the DATE programmes
python3 tools/add_programme_posters.py --programme prog   # then the posters that are not in the proceedings
python3 tools/check_atlas.py           # are the data files correct?
python3 tools/build_atlas.py           # build docs/atlas.js, docs/exchange.json, data/*.csv, data/stats.json
python3 tools/build_atlas.py --layout  # the same, with new positions for everyone
```

The page uses [vis-network](https://visjs.github.io/vis-network/) for the drawing.

## Visit counter

The page counts visits with [GoatCounter](https://www.goatcounter.com/). It sets no cookies and
stores no personal data: only the page, the site a visitor came from, the country, the browser
and the screen size.
To tell people from robots, it also notes, once per visit, what the visitor looks like: a person (moved about the page,
stayed for a minute, opened an author's card), a robot (its browser names a device that cannot exist) or no movement at
all. It never notes which author, nor what was typed.
