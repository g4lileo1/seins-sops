<p align="center">
  <img src=".claude-plugin/icon.png" width="96" alt="Sein's SOPs icon">
</p>

<h1 align="center">Sein's SOPs</h1>

<p align="center">
  A Claude Code skill that turns notes, recordings and old docs into SOPs a rep can follow on day one.
</p>

<p align="center">
  <a href="#install">Install</a> ·
  <a href="#use-it">Use it</a> ·
  <a href="#what-a-finished-sop-looks-like">Example</a> ·
  <a href="#how-it-works">How it works</a> ·
  <a href="#whats-inside">What's inside</a>
</p>

---

Most SOPs fail the same way: they explain the system instead of telling the person what to click, they lose
the human handoffs the old process carried, and they quietly invent policy where the sources said nothing.

`sop-make` writes SOPs the other way round. One task per SOP, verb-first steps in the order the rep does
them, the exact on-screen labels in bold, an annotated screenshot under any step where a control is hard to
find, and KPIs a manager can actually check. Anything unresolved goes into a separate review note for the
owner, so a missing decision never becomes a guess inside a rep's steps.

It works for any team and any tool: CRM, scheduling, messaging, Notion, Google Workspace, Shopify, Discord or
an internal app. The method comes from a real sales team's CRM migration, where a couple of dozen old SOPs
were reviewed, rewritten, published and then audited against the originals.

## Install

Paste this into Claude Code, Codex, or any AI agent that can run commands on your computer. It installs the
skill for you:

```text
Install the "sop-make" skill from https://github.com/g4lileo1/seins-sops for me.

1. Download or clone the repo into a temporary folder.
2. Copy the folder skills/sop-make, with everything inside it (SKILL.md, references/, scripts/), into the
   folder your app loads skills from:
   - Claude Code: ~/.claude/skills/sop-make
   - Codex: ~/.agents/skills/sop-make (older Codex versions: ~/.codex/skills/sop-make)
   - Any other agent that supports SKILL.md skills: its user-level skills folder
   If a sop-make folder is already there, replace it with this version.
3. Check that Python 3 is installed. If Pillow is missing, install it with: python3 -m pip install pillow
   (it is only used to annotate screenshots).
4. Delete the temporary folder, confirm where the skill now lives, and tell me if I need to restart the app
   for it to show up.

If you can't run commands or edit files where I'm talking to you, don't guess: give me step-by-step
instructions to add this skill myself in the app I'm using.
```

## Use it

Just ask. The skill triggers on any request for an SOP, process doc, how-to, step-by-step guide or playbook,
even if you never say "SOP":

- *"Write an SOP for how closers handle a no-show in HubSpot. Here are my notes: …"*
- *"Turn this Loom transcript into a step-by-step guide for VAs processing refunds in Shopify."*
- *"We have three old onboarding docs. Replace them with one SOP and tell me what's missing."*
- *"Revise our setter booking SOP. The CRM renamed a few fields last week."*

In Claude Code you can also call it directly: `/sop-make [task] [role] [tool] [sources] [publish destination]`.

Claude drafts locally, checks the draft, and replies with the file paths, each SOP's one-line purpose and the
open decisions. It publishes to Notion, Google Docs or Claude Docs only when you ask, then reads the
published copy back to confirm every step and image survived.

## What a finished SOP looks like

The [example](examples/no-show/) is a real SOP with the team's details removed. The screenshot is a mock form
annotated with the skill's own script.

> ### No-show SOP
>
> **Purpose:** Report a missed sales call and hand it back to the setter for rebooking.
>
> 1. Join at the scheduled time. If the lead is still missing after **5–10 minutes**, call them through **Sendblue**.
> 2. If they do not answer, message the setter who booked the lead immediately. Include the HubSpot contact link and ask them to rebook.
> 3. Open the contact's **End of Call form**, select **No Show**, add your notes, and submit before your next call.
>
>    <img src="examples/no-show/assets/no-show.png" width="420" alt="The Call Outcome field with a red arrow pointing to No Show">
>
> 4. If the recovery alert says the system could not mark the event as a no-show, mark it manually in **Calendly**.
> 5. Keep the existing closer as **Contact owner**. The setter handles rebooking using the Recovery SOP.
>
> **KPIs**
> - 100% of missing leads called after waiting 5–10 minutes.
> - 100% of no-shows reported before the next call.
> - 100% of unanswered no-shows handed to the correct setter the same day.

What did *not* go into the SOP went into the owner's [review note](examples/no-show/review-notes.md):
the unconfirmed target, the conflicting sources and the link nobody supplied.

## How it works

| Step | What happens |
|---|---|
| **1. Define the job** | Who uses it, what triggers it, where they start, what "done" looks like. One task and one outcome per SOP; handoffs link to the next role's SOP. |
| **2. Read and walk** | Owner-confirmed process wins, older docs fill in dropped details, and the real interface settles labels. The walk-through is read-only: nothing is submitted, sent or saved. |
| **3. Write the steps** | Verb first, exact bold labels, `→` navigation paths, timing inline, each exception right after the step that can fail, every handoff named. |
| **4. Add screenshots** | Only where a control is hard to find. Cropped, red arrow or outline, indented under its step, no customer data. |
| **5. Set KPIs** | Approved targets and completion checks only: what counts, for which cases, by when. Unconfirmed numbers go to the review note. |
| **6. Check** | Automated lint, a read-through from the rep's starting point, and for replacements a line-by-line coverage table against the old SOPs. |

## What's inside

```text
seins-sops/
├── skills/sop-make/
│   ├── SKILL.md                    # the method Claude follows
│   ├── references/
│   │   ├── template.md             # SOP, review-note and coverage-table templates
│   │   ├── worked-example.md       # the No-show SOP, annotated line by line
│   │   └── publishing.md           # Notion, Google Docs and Claude Docs routes + read-back
│   └── scripts/
│       ├── sop_tool.py             # check an SOP, or render it to standalone HTML
│       └── annotate_screenshot.py  # grid, crop, arrows and boxes for screenshots
├── examples/no-show/               # a finished SOP, its screenshot and its review note
└── .claude-plugin/                 # plugin + marketplace manifests
```

The scripts also work on their own:

```bash
python3 skills/sop-make/scripts/sop_tool.py check examples/no-show/03-no-show.md
```

`check` catches missing sections, leftover template text, broken image paths, missing alt text, images
outside their step, KPIs with no measurable condition, and anything that looks like contact details or a
secret. `html` renders a standalone preview with images embedded, ready to paste into Google Docs or Notion.

```bash
python3 skills/sop-make/scripts/annotate_screenshot.py -h
```

`grid` overlays pixel coordinates on a raw capture, `annotate` crops it and draws the arrows and outlines,
and `manifest` re-renders every figure in one go after you recapture a screen.

## License

[MIT](LICENSE)
