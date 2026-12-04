# Worked example: No-show SOP

This is a real SOP from a sales team's CRM migration, with the team's details removed. The tools and
specifics in it (HubSpot, Sendblue, Calendly, "setter", "closer", "End of Call form", 5–10 minutes) belong to
that one workflow. Use it to calibrate length, tone and explicitness, not as content for other teams.

Context: closers take booked sales calls; setters book them and own rebooking. The team had just moved to a
new CRM, so several older SOPs described the previous system.

## The finished SOP (after the owner's review)

```markdown
# No-show SOP

## Purpose

Report a missed sales call and hand it back to the setter for rebooking.

## Step by step

1. Join at the scheduled time. If the lead is still missing after **5–10 minutes**, call them through **Sendblue**.
2. If they do not answer, message the setter who booked the lead immediately. Include the HubSpot contact link and ask them to rebook.
3. Open the contact's **End of Call form**, select **No Show**, add your notes, and submit before your next call.

   ![The Call Outcome field with a red arrow pointing to No Show](assets/no-show.png)

4. If the recovery alert says the system could not mark the event as a no-show, mark it manually in **Calendly**.
5. Keep the existing closer as **Contact owner**. The setter handles rebooking using the [Recovery SOP](08-recovery.md).

## KPIs

- 100% of missing leads called after waiting 5–10 minutes.
- 100% of no-shows reported before the next call.
- 100% of unanswered no-shows handed to the correct setter the same day.
```

## Why each line looks the way it does

| Line | Technique |
|---|---|
| Purpose | One verb-first outcome sentence that says when to use it (a missed call) and what done means (handed back). |
| Step 1 | Timing (**5–10 minutes**) and the named tool (**Sendblue**) sit inside the step where they apply. |
| Step 2 | Opens with the exception ("If they do not answer"), right after the step that can fail. The handoff names the recipient (the setter *who booked the lead*), the timing (*immediately*), what to send (*contact link*) and the ask (*rebook*). |
| Step 3 | Exact form and option labels in bold; deadline ("before your next call"); screenshot directly beneath, alt text naming the control. |
| Step 4 | Automation is mentioned only as "here is what you do when it fails"; the rep isn't told how the automation works. |
| Step 5 | States who owns what next (closer stays **Contact owner**, setter rebooks) and links the receiving role's SOP at the handoff. |
| KPIs | Each is checkable: what counts (missing leads called / no-shows reported / handed to the correct setter), which cases, by when. Two are completion checks derived from deadlines in the steps. |

## What the first draft got wrong

The first local draft was close but missed things that the replacement audit two days later, which compared
it line by line against the older SOPs, caught:

- **Purpose** read "This SOP shows what to do when a lead does not join their call." That describes the
  document instead of the outcome.
- **Handoff** said "message the setter who booked them" with no timing. The old SOP required an *immediate*,
  *named* handoff; a CRM alert or shared-channel post alone did not count. Restored as "immediately".
- **Schedule checks** each call block came back from the older SOP during the same audit.

The lesson that generalizes: new drafts tend to lose the human handoffs that the old process carried
implicitly, because automation now covers the system side. The coverage table in the review note exists to
catch exactly this before anything is retired.

## What stayed in the review note, not the SOP

From the same project, things that were *not* written into rep steps because no owner had decided them:

- Which outbound dialer replaces the old CRM's dialer (old SOP named it; no replacement verified).
- Whether a bracketed `[50%]` unbooked-lead target was real (left out of KPIs until confirmed).
- Whether the setter or closer is the Sendblue assignee during recovery (sources conflicted; current practice kept).
- The exact Sales Team Scorecard URL (not supplied, so not guessed).
