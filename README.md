# LASR - Layered Attack Surface Reduction

**An application of Defensive Minimalism** · *Working draft, December 2026*

LASR (say "laser") helps teams map their own environment and find changes that remove or limit attack paths. It is particularly useful when hardening every exposed system would take longer than the organization can afford.

LASR is a map, not a standard. It gives teams questions for developing their own measures. It doesn't assign a hardening level and doesn't expect an entry in every field.

**Interactive map:** [labs.nextron-systems.com/LASR](https://labs.nextron-systems.com/LASR/)

**Slides:** [view the LASR deck in Figma](https://www.figma.com/deck/w2ZaH8APvreCnK2hjZc40K)

## The poster

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="poster/lasr-poster-dark.png">
  <img alt="LASR poster: nine colored layers from Knowledge at the top to Network & Service at the bottom, each with its question, what it covers and three example reductions, and the six strategies Eliminate, Restrict, Isolate, Choke Points, Substitute and Limit Time" src="poster/lasr-poster-light.png">
</picture>

Vector versions: [dark](poster/lasr-poster-dark.svg) · [light](poster/lasr-poster-light.svg)

Landscape: [dark PNG](poster/lasr-poster-landscape-dark.png) · [light PNG](poster/lasr-poster-landscape-light.png) · [dark SVG](poster/lasr-poster-landscape-dark.svg) · [light SVG](poster/lasr-poster-landscape-light.svg)

Each layer has its own color, so people can remember a layer by its color as well as by its name, the way parking garages color-code their floors.

## Why now

For twenty-five years, everyone got the automated scans and only a few targets got a person's full attention. Agentic Offensive Frameworks change that. An agent reads documentation, follows up on odd responses, tries another approach when the first one fails and comes back to a minor finding when it learns something new, on many targets at once. Custom applications, old APIs, forgotten staging systems, build logs, repository history and archived web pages all get a close look now.

Investigations of these attacks show that the techniques reflect the victim's environment more than the attacker's tradecraft. What an organization exposes largely decides what an agent can do with it.

Defensive minimalism starts from actual need: which capabilities does a role need to do its work, and how much of a system would we choose to build again today? LASR turns that question into a map that a team can walk through, layer by layer. It is meant to find the changes that remove many relevant ways in, quickly and with moderate effort.

## How it works

1. **Pick a starting point**, such as an anonymous internet user, a compromised employee account or a build runner.
2. **Walk the layers** and note what can be reached from that starting point.
3. **Ask the six questions** on every layer to find changes.
4. **Mark what has the most leverage** in your environment, and check the result from the same starting point afterwards.

### The layers

Listed top to bottom, as on the poster. The layers are a map, not an attack sequence. A layer's height says nothing about its priority.

<!-- lasr:begin layers -->
| Layer | Question | What it covers |
|---|---|---|
| [Knowledge](layers/knowledge/README.md) | What can I learn? | File shares, wikis, runbooks, tickets, source code, chats, public and archived pages |
| [Data](layers/data/README.md) | What data can I read, change or export? | File shares, data stores, copies, exports, backups and how long they are kept |
| [Management & Control](layers/management/README.md) | What systems can I control? | Hypervisors, MDM, group policy, software distribution, RMM, cloud control planes |
| [Trust & Dependencies](layers/trust/README.md) | Who or what can affect this system? | Suppliers, packages, updates, integrations, federations, CI jobs |
| [Execution](layers/execution/README.md) | What code can run? | Programs, interpreters, scripts, macros, extensions and where they run |
| [Operating System](layers/os/README.md) | What can running code reach on its host? | Kernel interfaces, drivers, optional features, local privileges and credentials in memory |
| [Identity & Session](layers/identity/README.md) | Who gets access, from where and for how long? | People, machine identities, authentication, authorization, device binding, sessions |
| [Application](layers/application/README.md) | What functions can I use? | URLs, methods, APIs, plugins, features and business processes |
| [Network & Service](layers/network/README.md) | What can I reach, and what answers? | Connections in and out, and the listeners, ports and protocols that answer them |
<!-- lasr:end layers -->

### The strategies

<!-- lasr:begin strategies -->
| Strategy | Workshop question |
|---|---|
| [Eliminate](strategies/eliminate.md) | What can we remove entirely? |
| [Restrict](strategies/restrict.md) | Who needs which part of this capability? |
| [Isolate](strategies/isolate.md) | What can we separate to contain a compromise? |
| [Choke Points](strategies/choke-points.md) | Where can we force relevant access through a controlled path? |
| [Substitute](strategies/substitute.md) | Could something simpler meet the same need? |
| [Limit Time](strategies/limit-time.md) | When does this actually need to be available? |
<!-- lasr:end strategies -->

### Reference matrix

One illustrative idea for each combination. Whether a measure helps depends on the system. Each cell links to its explanation.

<!-- lasr:begin matrix -->
| Layer | [Eliminate](strategies/eliminate.md) | [Restrict](strategies/restrict.md) | [Isolate](strategies/isolate.md) | [Choke Points](strategies/choke-points.md) | [Substitute](strategies/substitute.md) | [Limit Time](strategies/limit-time.md) |
|---|---|---|---|---|---|---|
| **Knowledge** | [Remove obsolete copies](layers/knowledge/README.md#eliminate) | [Need-to-know access](layers/knowledge/README.md#restrict) | [Separate wiki spaces](layers/knowledge/README.md#isolate) | [Enforce access at source](layers/knowledge/README.md#choke-points) | [Share role-specific guides](layers/knowledge/README.md#substitute) | [Expire guest access](layers/knowledge/README.md#limit-time) |
| **Data** | [Delete unused data](layers/data/README.md#eliminate) | [Limit bulk exports](layers/data/README.md#restrict) | [Keep backups off file shares](layers/data/README.md#isolate) | [Query gateway](layers/data/README.md#choke-points) | [Use synthetic test data](layers/data/README.md#substitute) | [Shorten retention](layers/data/README.md#limit-time) |
| **Management & Control** | [Remove unused consoles](layers/management/README.md#eliminate) | [Scope admin roles](layers/management/README.md#restrict) | [Separate admin networks](layers/management/README.md#isolate) | [PAM gateway](layers/management/README.md#choke-points) | [Replace full console with limited tasks](layers/management/README.md#substitute) | [Just-in-time admin](layers/management/README.md#limit-time) |
| **Trust & Dependencies** | [Drop integrations](layers/trust/README.md#eliminate) | [Narrow token scopes](layers/trust/README.md#restrict) | [Isolate builds](layers/trust/README.md#isolate) | [Package proxy](layers/trust/README.md#choke-points) | [Replace a dependency](layers/trust/README.md#substitute) | [Short-lived credentials](layers/trust/README.md#limit-time) |
| **Execution** | [Remove interpreters](layers/execution/README.md#eliminate) | [Allow approved apps](layers/execution/README.md#restrict) | [Sandbox workloads](layers/execution/README.md#isolate) | [Enforce code admission](layers/execution/README.md#choke-points) | [Browser-only endpoints](layers/execution/README.md#substitute) | [Expire exceptions](layers/execution/README.md#limit-time) |
| **Operating System** | [Remove optional features](layers/os/README.md#eliminate) | [Close kernel interfaces](layers/os/README.md#restrict) | [Isolate credential stores](layers/os/README.md#isolate) | [One elevation path](layers/os/README.md#choke-points) | [Use minimal OS images](layers/os/README.md#substitute) | [Expire local admin rights](layers/os/README.md#limit-time) |
| **Identity & Session** | [Remove stale accounts](layers/identity/README.md#eliminate) | [Scope permissions](layers/identity/README.md#restrict) | [Separate admin identities](layers/identity/README.md#isolate) | [Require a shared IdP](layers/identity/README.md#choke-points) | [Use FIDO2](layers/identity/README.md#substitute) | [Shorten sessions](layers/identity/README.md#limit-time) |
| **Application** | [Remove features](layers/application/README.md#eliminate) | [Allow selected routes](layers/application/README.md#restrict) | [Split external portal](layers/application/README.md#isolate) | [Auth proxy](layers/application/README.md#choke-points) | [Simplify the interface](layers/application/README.md#substitute) | [Enable on demand](layers/application/README.md#limit-time) |
| **Network & Service** | [Disable unused services](layers/network/README.md#eliminate) | [Allow selected sources](layers/network/README.md#restrict) | [Segment networks](layers/network/README.md#isolate) | [Egress gateway](layers/network/README.md#choke-points) | [Replace legacy protocols](layers/network/README.md#substitute) | [Expire firewall rules](layers/network/README.md#limit-time) |
<!-- lasr:end matrix -->

## Using LASR in a workshop

**[Download the workshop template (Excel)](workshop/lasr-workshop-template.xlsx?raw=true)**: start your workshop from this workbook instead of a blank sheet.

- **Scope:** agree on the system, the starting access and the business capability it has to provide.
- **Map:** the nine layers and six strategies in the LASR colors, with the measures in every cell. The last row of each layer counts your tasks per cell, so gaps show at a glance.
- **Tasks:** one row per change you decide on, with layer and strategy, the LASR measure it builds on, your priority, who is responsible, the target date, the status and how you'll check the result.
- **Measures:** every measure with what it removes, what remains, the ways around it and how to verify it.

Fill in the light yellow cells. A shortlist exported from the interactive map has the same columns as the Tasks sheet, so its rows paste straight in.

The [workshop guide](workshop/README.md) describes the six steps, how to compare measures by effect, effort and time to effect, and how to mark priorities without a fixed ranking. Use the [blank matrix](workshop/blank-matrix.md) and one [measure card](workshop/measure-card.md) per proposed change. The [examples](examples/README.md) show worked cases.

## What LASR is and isn't

- **A complement to existing frameworks.** CIS Benchmarks give concrete configuration recommendations for specific products. BSI IT-Grundschutz covers a much broader organizational and technical scope, architectural measures included. LASR adds questions that help teams find their own reductions.
- **Not a replacement for the basics.** Patching, secure configuration, detection, response and backups remain necessary. LASR aims to shorten the time in which an attacker can reach or use a weakness at all.
- **Layered like the OSI model, and only in that.** The layers are horizontal bands that are easy to remember. There is no fixed number of layers, no protocol dependency and no order an attacker has to follow.

Defensive Minimalism is the principle. LASR is the working name of a model that applies it. The layers give orientation, the strategies help to find concrete changes, and a choke point is one possible architectural decision among others. The priority of a measure follows from the organization's situation.

## Repository layout

```text
model/lasr.toml     the model: layers, questions, colors, strategies, example ideas
model/measures/     measures for the interactive map, one file per layer
layers/             one page per layer, with a color banner
strategies/         one page per strategy
examples/           worked examples across layers
workshop/           workshop guide, spreadsheet template, blank matrix, measure card
poster/             generated poster, portrait and landscape, dark and light, SVG and PNG
tools/build.py      generates the poster, banners and tables from the model
tools/build_site.py generates the data for the interactive map
tools/build_workshop.py generates the workshop template
site/               the interactive map, a static page without dependencies
```

## Building

Edit `model/lasr.toml`, then run:

```bash
python3 tools/build.py
```

This regenerates the poster, the layer banners, the preview image for links to the map and the tables in this README, the strategy pages and the blank matrix. It also checks that every layer page explains each idea from the model. It needs Python 3.11 or later and nothing else. PNG rendering uses `rsvg-convert` from librsvg if it is installed.

### The interactive map

The map in `site/` reads `site/data.js`, which is generated from the model and the measures and isn't committed. Build it, then open `site/index.html` in a browser:

```bash
python3 tools/build_site.py
```

`--check` only validates the measures. `--preview` also includes cases whose source hasn't agreed to publication yet: use it locally, never for the published site.

To share the map before the site is public, for example for feedback, build it as one file:

```bash
python3 tools/build_site.py --bundle
```

This writes `dist/lasr-map.html`, about 460 KB, which isn't committed. It holds the styles, the data, the code and the workshop template. It opens from disk with a double-click, and needs no server and no network. Its label reads "Preview" with the build date, so feedback can name the version it refers to. It never includes unconfirmed cases: `--bundle` refuses to run with `--preview`. The "Read more on GitHub" links work only for people with access to the repository.

The workflow in `.github/workflows/pages.yml` validates every pull request that touches the model, the measures or the site. After a merge to `main` it publishes the map to GitHub Pages, but only while the repository is public. To turn this on once, set Settings → Pages → Source to "GitHub Actions".

### The workshop template

`workshop/lasr-workshop-template.xlsx` is generated from the model and the measures:

```bash
python3 tools/build_workshop.py
```

This one script needs `openpyxl` (`pip install openpyxl`). The workbook is committed, so nobody needs Python to use it. Rebuild it after changing the model or the measures, then run `tools/build_site.py`, which copies it next to the map for download.

## Status and open questions

LASR is a working draft. Names, order, boundaries, the number of layers and the graphic design are open.

- **How few layers are enough to remember?** LASR started with four layers: Knowledge, Identity & Session, Application and Network & Services. It now has nine. Which of them would you drop or merge without losing measures that matter to you?
- **Which layers stay separate?** Does Management & Control justify its own layer? Do Data and Knowledge stay apart? Service is now part of Network & Service, and Operating System is new. Does the line between what the network reaches and what code on a host reaches hold up in workshops?
- **Where should a team start?** A fixed ranking of the layers doesn't fit every environment. Would example orders for common scenarios help, such as ransomware in a Windows domain or attacks from the internet on web applications?
- **How visible should choke points be?** Should Choke Points stay a column of its own? How do we mark an existing control that can be bypassed?
- **How should priorities be marked?** Which way works best in a workshop, and how does time to effect stay visible?
- **Does the name work?** LASR is also the acronym of the UK's [Laboratory for AI Security Research](https://lasr.ac.uk/), which has no connection to this project. That's why we write out "Layered Attack Surface Reduction" next to it.

**How the measures were made:** AI agents helped to draft and review the measures on the map. Treat them as a starting point, check them against your own environment, and tell us when one is wrong or outdated.

## Contributing

Feedback is welcome, above all on measures that are wrong, missing or wrongly marked as high leverage. [Open an issue](https://github.com/Nextron-Labs/LASR/issues/new/choose) or read the [contribution guide](CONTRIBUTING.md).

## Background reading

- Florian Roth, [The Age of Defensive Minimalism](https://cyb3rops.medium.com/the-age-of-defensive-minimalism-b882c2c7144c), November 2026
- Eyal Sela (Gambit Security), [Inside a New Era of Cyberattacks: What I Learned From Investigating Hundreds of AI Attacks](https://gambit.security/blog-posts/ai-cyberattacks-autonomous-agents), December 2026
- Justin Elze (TrustedSec), [Accuracy Through Volume of Fire](https://trustedsec.com/blog/accuracy-through-volume-of-fire)
- [Mandiant on Agentic Offensive Frameworks](https://cloud.google.com/blog/topics/threat-intelligence/artex-and-friends-enter-agentic-offensive-frameworks)
- [Unit 42 on the Cairn framework and autonomous intrusions](https://unit42.paloaltonetworks.com/cairn-framework-ai-autonomous-attacks/)
- Microsoft Threat Intelligence, [What defenders need to know about ARTEX](https://www.microsoft.com/en-us/security/blog/2026/11/25/what-defenders-need-to-know-artex-agentic-ai-framework-threat-actors-abuse/), November 2026
- Microsoft DART, [Containment and Recovery Operation Guidance in the Fight Against Agentic Intrusions](https://techcommunity.microsoft.com/blog/microsoft-defender-experts/containment-and-recovery-operation-guidance-in-the-fight-against-agentic-intrusi/4582026), December 2026
- Ismael Valenzuela, [Defending Against Agentic Offensive Frameworks](https://www.thinkredactblue.com/blog/defending-against-agentic-offensive-frameworks), December 2026
- FBI, [Threat Overview of ARTEX](https://www.ic3.gov/CSA/2026/261113.pdf) (PDF), November 2026

## License

[MIT](LICENSE)
