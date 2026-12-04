---
name: sop-make
description: Write or revise a rep-ready SOP (standard operating procedure) in Markdown. Each SOP covers one task and has a one-sentence Purpose, verb-first numbered steps in the order the person performs them, exact bold UI labels, annotated screenshots under the steps that need them, and a short KPI list the team can check. Missing evidence and policy decisions go in a separate review note. Works for any team, role and tool (CRM, scheduling, messaging, Notion, Google Workspace, Shopify, Discord, internal apps). Drafts locally, and publishes to Notion, Google Docs or Claude Docs only when asked, then reads the published copy back. Use this skill whenever someone asks for an SOP, a process doc, a how-to, a step-by-step guide or a playbook for setters, closers, reps, VAs, support or ops. Also use it to turn notes, a Loom, a call transcript or old SOPs into team instructions, or to update, merge, audit or replace existing SOPs, even if they never say "SOP".
argument-hint: "[task or SOP to write/revise] [role] [tool] [sources/links] [publish destination]"
---

# SOP Make

This skill produces SOPs that a rep can follow without help, starting from where they actually start. It
comes from the method used on a real sales team's CRM migration. In that project, a couple of dozen written
SOPs were reviewed, the versions the owner confirmed as current took priority, and a new set of guides was
drafted, verified locally, published, and then audited against the originals. That audit restored details
the first drafts had missed. The method applies to any team and tool. The CRM labels, deadlines and KPI
targets in `references/worked-example.md` belong to that one workflow, so treat them as examples, not rules.

## What you deliver

Draft everything locally first:

```
<sop-folder>/
├── NN-task-slug.md      # the rep-facing SOP, built from references/template.md
├── assets/
│   ├── control-name.png # cropped, annotated screenshots linked from the SOP
│   └── raw/             # full original captures; never linked and never shared
└── review-notes.md      # for the SOP owner, not reps: decisions, missing evidence, sources, verification
```

- **Folder:** use the folder the user names. If none is named, use the project's existing SOP folder and follow its numbering and conventions. Find it by looking for `NN-*.md` files with `## Purpose`, `## Step by step` and `## KPIs` headings. If there is no such folder, create `./sops/`. A set of SOPs shares one `assets/` folder and one `review-notes.md`.
- **Review note:** it keeps the SOP clean. Reps get instructions only. Open questions, conflicts and gaps go to the owner in `review-notes.md`, so a missing decision never becomes a guess inside a rep's steps.
- **Reply in chat:** give the file paths, the Purpose line of each SOP, and the open decisions as a short list. Offer to publish if the user hasn't asked. Publish only when asked.

## Read the request

The text after the skill's slash command (or the user's message) usually names some of these. Pull out what is there:

- **Mode:** a new SOP, a revision of an existing one, or a set (several tasks or roles).
- **Task, role and tool:** what gets done, by whom, and in which systems.
- **Sources:** links to existing SOPs, Notion pages, Google Docs, Loom or call transcripts, pasted notes, project files, or test records you can open.
- **Destination:** where to publish, if anywhere.

Look for anything missing in the sources before asking. Ask the user up front only if you can't tell which
task or role the SOP is for. For anything else that is unclear, draft with what is confirmed and log the
question in `review-notes.md`. A usable draft plus a short list of decisions moves the team further than a
round of questions.

## Workflow

### 1. Define the job

Write down four things before drafting: **who** uses the SOP, **what triggers** the task, **where they
start** (tool and view), and **what they should see or have completed at the end**. That end state becomes
the success check you verify in step 6.

Give each task its own SOP with one clear outcome. If the request covers several tasks, or a task that
changes hands, split it into numbered SOPs and link them at the handoff. That way each role can find its next
action, and no SOP tries to serve two readers.

### 2. Read the existing instructions and walk the workflow

Rank sources in this order:

1. **The process the owner has confirmed as current.** It wins wherever sources overlap.
2. **Older SOPs, implementation notes, automation configs and recordings.** Use them to recover details the current version dropped, such as timing, edge cases and who gets told.
3. **The actual interface.** Check button names, field names, status labels, and what the system does automatically. Old SOPs often name labels that have since been renamed.

If the team has an SOP they hold up as the model, copy its structure and tone.

Walk the workflow in **read-only** mode. Open test records and form previews, open editors and cancel them
without saving, and never submit forms, send messages or change settings. Use the user's signed-in browser
for tools that need a login. Reading a screen is not an end-to-end test of an automation, so say which one it
was in the review note.

Never fill a gap with policy you made up, such as a new deadline, target, assignment rule or SLA. When
sources conflict or say nothing, record it in `review-notes.md`. Do this in particular when the conflict
changes the rep's action, the owner or the deadline. Say what each source says and what the draft does in the
meantime, which is usually to keep the current practice. For a set or a revision, keep a short source
register in the review note listing each source, whether it is current, older or superseded, and its link.

### 3. Write the steps in the order the rep performs them

- **Start every step with a verb**, in the order the rep acts. A rep reading at speed needs to know what to do, not what the system is.
- **Name the tool and bold the exact labels** people click or select, spelled the way the interface spells them (**No Show**, **Contact owner**). Reps scan for the label they see on screen.
- **Use arrows for navigation paths:** **Call workspace → After the call → Open EOC form**.
- **Include timing, required inputs and where to check the result** whenever they affect the task. Examples are "after 5–10 minutes", "before your next call" and "include the contact link".
- **Put each exception directly after the step where it can happen**, for example "If they do not answer, …". A separate troubleshooting section at the bottom gets skipped.
- **Make each handoff explicit.** Name the receiving role or person, what to send, and who owns the next action, then link that role's SOP. Handoffs are where work goes missing.
- **Describe automation only for what the rep must do or check.** Example: "The system tries to mark the event as a no-show. If the alert says it could not, mark it manually in **Calendly**." Leave out how the automation works internally.
- **Keep it lean:** no background essays, no "why this matters" sections, no placeholder Loom blocks unless the team's format uses them.
- **Write the Purpose as one verb-first outcome sentence**, such as "Report a missed sales call and hand it back to the setter for rebooking.", not "This SOP shows what to do when…". Use the team's working language and the words the team already uses.

### 4. Add screenshots where a visual helps someone find a control

Not every step needs one. Add one when the control is hard to find or easy to confuse with another.

- **Capture** the real interface with blank or approved test data. Keep credentials, customer data and real contact details out of the shot, and crop out personal details even on test accounts. Use the team's working language in the interface, since browser language changes placeholders and labels.
- **Annotate** by cropping to the relevant control and adding a red arrow or outline. Put the image immediately below its step, indented three spaces so it stays inside the numbered item, with alt text that names the control. Use relative paths (`assets/no-show.png`).
- **Tooling:** `scripts/annotate_screenshot.py` handles annotation. First run `grid` on the raw capture and read off coordinates from the gridded copy. Then run `annotate` with a crop, arrows (the head goes on the control) and boxes. Keep a `manifest.json` in `assets/raw/` when there are several figures, so `manifest` can re-render them all after a recapture. Run `python3 scripts/annotate_screenshot.py -h` for usage.
- **Getting the image as a file:** browser screenshot tools that only show you the image are fine for checking, but they can't be embedded. Save captures to `assets/raw/`. On macOS, `screencapture -x assets/raw/name.png` captures the screen if the app has Screen Recording permission. Otherwise, ask the user to drop screenshots into `assets/raw/`.
- **No access:** if you can't capture a screen, add it to **Screens to capture** in the review note with the tool, the view and state, and the control to highlight. The step must still work without the image, which it will if its text names the label and the path.

### 5. Use KPIs the team can check

End with a short bullet list. Each bullet says what counts, for which cases, and by when:

- Carry over targets the owner has approved. Stated targets are targets, not measured performance.
- Where the documented process sets a deadline, use a completion check, such as "100% of no-shows reported before the next call."
- Scope each KPI to the cases it applies to. A referral ask applies to held calls, not no-shows. Team-wide metrics, such as revenue share, belong to the team, not a single rep checklist.
- Don't turn an unconfirmed figure into a target. That includes a number left in brackets in an old SOP, a "draft" target, or one you would propose. List it under decisions in the review note.

### 6. Check the draft before sharing

1. Run `python3 scripts/sop_tool.py check path/to/SOP.md`. It catches missing sections, template placeholders, broken image paths, missing alt text, local links that don't resolve, images placed outside a step, KPIs with no measurable condition, and text that looks like contact details or secrets. Fix the errors and judge the warnings.
2. **Read it as the rep, from their starting point.** Does the click path match the interface? Do the links work? Does each screenshot sit under the step it shows? Are deadlines, handoffs and the receiving owner present? Can the rep tell they are done, using the end state from step 1? Does every step that can fail have a failure path?
3. **For a replacement:** list every required action in the previous SOP or SOPs. Map each one to a new step, mark it dropped by the owner's decision, or mark it open, using the coverage table in `references/template.md`. Don't call an SOP fully replaced while anything is open, and don't archive or delete the originals unless the owner asks. In the worked example, this audit is what caught the missing immediate handoff to the booking setter.
4. Run `python3 scripts/sop_tool.py html path/to/SOP.md` to get a standalone HTML preview with the images embedded. Look at it to check image placement. The same file is what you paste into Google Docs or Notion when publishing.

## Revising an existing SOP

Read the current version in full first. If it lives in Notion or Docs, read the published copy, because local
copies drift. Keep what is still correct, including screenshots that still match the interface. Change only
what the sources or the interface show has changed, then run the coverage table from step 6.3. If the
destination has a house format the team relies on, such as extra headings or a Loom block, keep it and edit
inside it.

## Publishing (only when asked)

Publishing puts the SOP in front of the team, so do it only on request. If the user says "publish" without
naming where, ask which existing document or page, or whether to create a new one. Read
`references/publishing.md` for the Notion, Google Docs and Claude Docs routes and what worked before. Always
read the destination copy back afterwards: every step present and in order, labels still bold, links pointing
at the published SOPs, and each image under the right step. Record the link and the result of the read-back
in `review-notes.md`.

## Reference files

- `references/template.md`: the SOP template, the review-note template and the coverage table. Copy these.
- `references/worked-example.md`: the No-show SOP, annotated line by line, with the first-draft vs. post-audit differences. Read it when drafting your first SOP in a session, or when unsure how terse or explicit to be.
- `references/publishing.md`: destination-specific publishing and read-back notes.
- `scripts/annotate_screenshot.py`: `grid`, `annotate`, `manifest`.
- `scripts/sop_tool.py`: `check`, `html`.
