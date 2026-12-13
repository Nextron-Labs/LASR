# Running a LASR workshop

[Overview](../README.md) · [Spreadsheet template](lasr-workshop-template.xlsx?raw=true) · [Blank matrix](blank-matrix.md) · [Measure card](measure-card.md)

*Working draft.*

**Spreadsheet template:** [lasr-workshop-template.xlsx](lasr-workshop-template.xlsx?raw=true) follows this guide. Agree on the frame in the Scope sheet, walk the layers on the Map sheet, record each decision with owner, target date and check in the Tasks sheet, and look up details in the Measures sheet. Fill in the light yellow cells.

LASR is meant to be used by a mixed group: security architects, administrators, developers, incident responders and the people who decide what gets done. Together they walk through the layers for one system and one starting point, and look for changes that remove or limit attack paths. The map works with the [poster](../README.md#the-poster) and an empty [matrix](blank-matrix.md).

## Before the workshop

Agree on three things and write them at the top of the sheet:

- **Scope.** One system, application or environment, not the whole organization.
- **Starting access.** Whose view do we take? An anonymous internet user, a compromised employee account, a compromised developer account, a build runner or a supplier account. A supplier account includes the applications and tokens the supplier has in your tenant, not only its people. With network access, look at outbound connections as well.
- **Required business capability.** What does this system actually have to do, and for whom? Everything else is a candidate for reduction.

## Steps

1. **Set the frame.** Fix scope, starting access and required capability.
2. **Map what is there.** For each layer, note the existing access, functions and dependencies from that starting point. Mark existing controls differently from new ideas.
3. **Look for alternatives.** Use the six strategy columns to find changes. Empty cells are fine. Nobody has to fill every field.
4. **Describe each idea.** Note for whom which capability disappears, what stays reachable and which routes go around the change.
5. **Compare and choose.** Compare effect, effort, time to effect and new dependencies. Pick a few priorities.
6. **Commit and check.** Name an owner and a target state that can be checked. After the change, test again from the original starting point.

## Ground rules

- **The layers are a map, not a sequence.** An attacker doesn't have to pass through them in order. A layer's height says nothing about its priority.
- **Sort by primary intended effect.** A measure can be implemented on one layer and aim at another. Need-to-know permissions are implemented in Identity & Session and aim at Knowledge. Listing a measure in more than one place is fine.
- **No scores on the blank sheet.** LASR doesn't assign a hardening level and doesn't expect completeness.
- **No fixed ranking of strategies.** Eliminate isn't always better than Isolate. What has the most leverage depends on the organization.

## Finding high-leverage measures

The goal is to find measures that take moderate effort and quickly remove much of the relevant exposure, ideally without a six- to twelve-month project. The Pareto principle is a useful way to think about it. There is no measured 80/20 split and no guaranteed risk reduction behind it.

- **Effect:** how much relevant exposure disappears from the chosen starting point?
- **Effort:** including migration, exceptions and ongoing operation.
- **Time to effect:** high leverage doesn't mean fast. A choke point can take two days in one organization and months in another. Look at time separately.
- **New dependencies:** what becomes critical because of the change, and what happens if it fails or is compromised?

A simple chart helps: implementation effort on the horizontal axis, reduction in relevant exposure on the vertical. The measures worth doing first sit in the upper left. Mark the ones with a short time to effect separately. Participants place their own measures. Don't plot universal rankings.

There are two ways to mark priorities on the matrix:

1. **A star in the cell**, labelled "High leverage in our environment". Any strategy can earn one.
2. **A separate column**, "High-Leverage Measures", on the right of the matrix, with the most promising measures per layer. Choke points are frequent candidates, but not the only ones.

## Evidence

Good evidence counts something concrete from the starting point, before and after:

- origins that still answer direct requests
- SSH services directly reachable from a defined network
- wiki spaces outside its need readable by a test account

Show the starting point and what remains as separate numbers. The number of closed routes can't be translated into a percentage of risk reduction.

## What LASR doesn't replace

Patching, secure configuration, detection, response and backups remain necessary. LASR helps to shorten the time in which an attacker can reach or use a weakness at all.
