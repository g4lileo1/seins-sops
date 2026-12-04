# Templates

## SOP (rep-facing)

Copy this exactly: the four headings, in this order. Replace every bracketed line; `sop_tool.py check` flags
any bracket left behind.

```markdown
# [Task name] SOP

## Purpose

[One sentence describing what the rep will accomplish and when to use the SOP.]

## Step by step

1. [Start in the named tool or view and take the first action.]
2. [Use the exact **Control label** and specify the required value.]

   ![Control label highlighted in the relevant screen](assets/control.png)

3. [Verify the result. If it fails, give the fallback or escalation.]
4. [If a handoff is needed, name the recipient, what to send, and who owns the next action.]

## KPIs

- [Observable completion check or approved target with a timeframe.]
```

Notes:
- The image line is indented three spaces and surrounded by blank lines, so Markdown keeps it inside step 2
  and renderers (Notion, Docs paste, GitHub) show it under that step.
- Name files `NN-task-slug.md` (`03-no-show.md`) so a set sorts in the order a rep meets the tasks.
- Link related SOPs inline at the handoff step: `using the [Recovery SOP](08-recovery.md)`.

## Review note (owner-facing)

One per SOP set. Drop sections that would be empty, but keep "Decisions needed" even if it says "None".

```markdown
# SOP review notes — [SOP or set name]

Prepared [date]. For [owner]; not part of the rep instructions.

## Decisions needed

- **[Topic]:** [the gap or conflict; what each source says]. The draft currently [keeps current practice /
  leaves the field to the team / omits the target]. Affects [SOP name] step [n].

## Missing evidence

- **Screens to capture:** [Tool → view/state → control to highlight] for [SOP] step [n].
- **Unverified in the interface:** [label or behavior taken from an older source but not seen on screen].

## Sources

| Source | Status | Supplied |
|---|---|---|
| [Name](link) | Current (owner-confirmed) / Older / Superseded / Implementation note | [what it contributed] |

## What was verified

- [Screens opened read-only; test records/forms used; editors opened and cancelled without saving.]
- [What was NOT tested end to end, e.g. "automation behavior taken from config, not triggered".]

## Coverage of previous SOP (revisions and replacements)

| Required action in previous SOP | New SOP step | Status |
|---|---|---|
| [action, in the old SOP's words] | [SOP] step [n] | Covered / Dropped (owner decision, date) / Open |

## Published

- [Destination link]: read back [date]. [n] steps in order, [n] images under the right steps, links checked.
```

## Source register (sets and large revisions)

When more than a handful of sources are involved, keep the register as its own file
(`00-source-register.md`) and link it from the review note. Columns: source, owner-confirmed current?
(yes/no), last edited, link, which new SOP uses it.
