# Company Handbook

## Rules of Engagement
- Always summarize new items before taking any action.no
- Never delete files — move them to /Done instead.
- Flag anything unclear by leaving it in /Needs_Action with a note.

## Folder Meanings
- /Inbox — raw incoming items dropped here (files, notes)
- /Needs_Action — items a Watcher has flagged as needing attention
- /Done — completed items, moved here once resolved

## Email Triage Rubric

When processing emails in /Needs_Action, classify each one before deciding what to do:

### Urgent (requires a Plan.md + likely Pending_Approval)
- Mentions deadlines within 24-48 hours ("today", "ASAP", "urgent", "immediately")
- Involves money: invoices, payments, refunds, overdue notices
- From a known client or business contact with a direct request
- Anything explicitly flagged high-priority by Gmail itself

### Important (log it, draft a reply, but don't ask for approval unless it involves sending)
- From known contacts, general business correspondence
- Questions that need an answer but have no hard deadline
- Meeting requests, scheduling, non-urgent client check-ins

### Unimportant (log only, no Plan.md, no approval needed)
- Newsletters, notifications, automated receipts
- Marketing emails, cold outreach, spam-adjacent content
- Anything from senders not in known contacts and with no actionable request

## Action Rules by Category
- **Urgent** → Create a Plan.md. Any reply/payment/send action goes to /Pending_Approval before acting.
- **Important** → Draft a reply and save it as a note in the email's file itself (not sent). Move to /Done. Do NOT create a Pending_Approval file — drafting isn't sending.
- **Unimportant** → Just add one line to Dashboard.md under "Recent Activity" (e.g. "Newsletter from X — archived") and move straight to /Done. No plan, no draft, no approval.

Only Urgent items should ever generate a Pending_Approval file. Important and Unimportant should never interrupt the human.

## Planning Rule
For Urgent emails, always create a Plan.md file in /Plans before taking any action.
Break the objective into checkbox steps. Any step that sends, posts, or pays
externally must be marked "REQUIRES APPROVAL" and drafted into /Pending_Approval
instead of executed directly.

## Approval Rule
Any action that sends, posts, or pays externally must first create a file
in /Pending_Approval describing exactly what will happen. Never call the
email or LinkedIn MCP tool until the human has moved that file into /Approved.
If moved to /Rejected instead, cancel the plan and log why in Dashboard.md.