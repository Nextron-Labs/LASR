# Measures

The interactive map in `site/` shows one cell per layer and strategy. Each cell holds the idea from the [reference matrix](../../README.md#reference-matrix) and the measures in this folder.

- `_shared.toml` defines the high-leverage criteria and the owner names.
- `<layer>.toml` holds the measures whose main cell is on that layer, for example `data.toml`.

After a change, run `python3 tools/build_site.py`. It checks every file and writes `site/data.js`. Add `--preview` to see cases that still wait for confirmation.

## A measure

```toml
[[measure]]
id = "backups-out-of-domain"          # unique, lowercase, hyphens
title = "Take backup systems out of the domain"
layer = "data"                        # must match the file name
strategy = "isolate"                  # eliminate | restrict | isolate | choke-points | substitute | limit-time
also = [["identity", "isolate"]]      # optional: other cells where it also belongs
details_idea = true                   # optional: this measure expands the cell's idea from the matrix
summary = "One or two sentences: the change itself."
removes = "What disappears, for whom. Name the starting point if it matters."
remains = "What stays reachable, and what becomes critical because of the change."
routes_around = ["Ways around the change, the mountain paths", "..."]
verify = ["What to count or test from the starting point, before and after."]
effort = "medium"                     # typical: low | medium | high
time_to_effect = "weeks"              # typical: days | weeks | months
side_effects = "What can break, in one or two sentences."
owner = "Backup team"                 # one of the owners in _shared.toml
leverage = ["removes-class", "holds-under-pressure"]   # criteria ids, only those clearly met
starting_points = ["compromised-employee-account"]     # empty means all
scenarios = ["ransomware"]            # ransomware | data theft | initial access | lateral movement |
                                      # privilege escalation | supply chain | persistence | extortion | fraud
link = "layers/data/README.md"        # optional: repo path for further reading
case = { text = "...", source = "...", url = "https://...", confirm = false }   # optional
```

## Writing rules

- **Sort by the primary intended effect.** Put the measure in the cell of its main effect and list other cells in `also`. Don't write the same measure twice.
- **Name what remains.** Every measure leaves something reachable. Say what.
- **Routes around it are required.** They are the mountain paths around a choke point, the exceptions, the old copies. At least two.
- **Verification is from the starting point.** Prefer something a team can count or test before and after.
- **High leverage is strict.** List a criterion only if it clearly holds. A measure needs two to be marked, and at least one of them must be `removes-class` or `holds-under-pressure`: breadth and speed alone don't earn a mark. Most measures shouldn't be marked.
- **No invented numbers.** No percentages, costs or effect sizes without a public source. Effort and time to effect are typical values, not promises.
- **Cases need a public source.** A `case` names its source and, where possible, a URL. Commit a case only once its source has agreed to publication: git history keeps it even after the line is deleted. While you wait, you can set `confirm = true` in a local copy that you don't commit. The site build leaves such cases out.
- **No product endorsements.** Name a product only as an example of a feature, and prefer the feature's generic name.
- **Plain English.** Short sentences, active voice, no marketing words.
