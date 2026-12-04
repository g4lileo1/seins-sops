# Publishing SOPs

Publish only when the user asks. It puts instructions in front of the team. Draft and check locally first.

## Rules for every destination

- **Confirm the target.** Find out whether you are writing to an existing doc or page (which one) or creating
  a new one, and whether you are updating the SOP in place or adding a new version beside the old one. If the
  user named it, that is the answer. Otherwise ask once.
- **Touch only what was asked.** Don't change sharing or permissions, and don't archive, rename or delete the
  original SOPs unless the owner asks. A replacement isn't finished until its coverage table has no open
  rows.
- **Rewrite cross-links.** A relative link such as `[Recovery SOP](08-recovery.md)` must point to the
  published copy of that SOP. If it isn't published yet, use plain text with its name until it is.
- **Read the copy back.** Compare the destination against the local Markdown:
  - every step is present, in order, with its numbering;
  - bold labels and → paths survived;
  - links open the right published SOPs;
  - each image is present, under the right step, and readable at the doc's width.

  Check text by reading the page or doc text. Check images by looking at the page, either with a screenshot
  or the browser's page view.
- **Log it.** Add the link and the read-back result to the "Published" section of `review-notes.md`.

## Claude Docs

When the user asks for the SOP as a doc in Claude Docs (the first-party docs connector, if this session has
it), follow that connector's own instructions: load its docs skill or `guide` topic index before editing.
Upload screenshots following its uploads topic so they are real images, not links to local files.

## Google Docs

- Text works through the Google Workspace skill or connector.
- **Images:** in the original project, an anonymous (signed-out) browser editor blocked image uploads. What
  worked was to render the SOP to standalone HTML with embedded PNGs (`scripts/sop_tool.py html`), open it
  in the user's signed-in Chrome, then copy it and paste it into the doc.
- For a set of SOPs, one native document tab per SOP, in SOP order, worked well. Pageless layout keeps each
  screenshot next to its step.
- Check that the doc reports **Saved to Drive**. Then reopen the first tab after finishing the last one to
  confirm the earlier images persisted.

## Notion

- Use the Notion connector if it is authorized. If it reports that it needs authentication, tell the user to
  authorize it via `/mcp`. Otherwise, work in the user's signed-in Chrome.
- When updating an existing page, edit in place and keep its existing screenshot blocks unless they are
  outdated. Read back the rendered page text afterwards. Notion can silently drop list nesting on paste,
  which moves images out of their steps.
- In an SOP database, set properties such as Status, Owner or Role only when asked, using the values the
  database already uses.

## Anywhere else (Slack canvas, Confluence, a wiki, a shared drive)

The same rules apply: confirm the target, publish, rewrite links, read it back, and log it. If the
destination can't hold images inline, attach the PNGs and refer to them by step number. Say this in the
review note.
