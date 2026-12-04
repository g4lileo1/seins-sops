# SOP review notes — No-show SOP

For the SOP owner; not part of the rep instructions.

## Decisions needed

- **Outbound dialer:** the previous SOP had closers call no-shows from the old CRM's dialer. No replacement
  has been confirmed. The draft uses **Sendblue**, as the current SOP does. Affects step 1.
- **Unbooked-lead target:** an older SOP lists `[50%]` with no owner sign-off. The draft leaves it out of the
  KPIs until it is confirmed.
- **Sendblue assignee during recovery:** one source says the setter, another the closer. The draft keeps
  current practice (the closer stays **Contact owner**). Affects step 5.
- **Sales Team Scorecard link:** not supplied, so not guessed. Add it once the owner shares it.

## Missing evidence

- **Unverified in the interface:** the wording of the recovery alert in step 4 is taken from the automation
  config, not seen on screen.

## Sources

| Source | Status | Supplied |
|---|---|---|
| No-show SOP (current wiki page) | Current (owner-confirmed) | Steps, deadlines, KPI wording |
| No-show SOP (old CRM version) | Superseded | The immediate, named handoff to the setter |
| Recovery automation config | Implementation note | What the system tries to do automatically (step 4) |

## What was verified

- Opened a test contact's **End of Call form** read-only and cancelled without saving; labels match.
- Did not trigger the recovery automation end to end; step 4 relies on the config.

## Coverage of previous SOP

| Required action in previous SOP | New SOP step | Status |
|---|---|---|
| Wait for the lead, then call them | No-show SOP step 1 | Covered |
| Tell the setter who booked the lead, right away | No-show SOP step 2 | Covered (restored in audit) |
| Log the outcome before the next call | No-show SOP step 3 | Covered |
| Mark the calendar event as a no-show | No-show SOP step 4 | Covered (manual fallback only) |
