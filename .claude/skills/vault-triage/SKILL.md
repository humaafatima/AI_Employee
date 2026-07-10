---
name: vault-triage
description: Reads Needs_Action items and Company_Handbook.md rules, summarizes findings into Dashboard.md, and moves resolved items to Done. Use whenever new items appear in Needs_Action.
---

# Vault Triage Skill

## When to use
Trigger this whenever the user asks to "check the vault", "process needs action", or after a Watcher script has added new files to /Needs_Action.

## Steps
1. Read Company_Handbook.md rules, including the Email Triage Rubric.
2. For each item in /Needs_Action, classify it as Urgent, Important, or Unimportant per the rubric.
3. Urgent → create Plan.md in /Plans, draft any external action into /Pending_Approval, wait for human approval before calling any MCP tool.
4. Important → draft a reply inline in the item's own file (append a "## Draft Reply" section), move to /Done, no approval needed since nothing is sent.
5. Unimportant → log a single line in Dashboard.md, move to /Done, no plan or draft needed.
6. Never create a Pending_Approval file for Important or Unimportant items.