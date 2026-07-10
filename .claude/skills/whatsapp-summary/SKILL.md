---
name: whatsapp-summary
description: Reads all WhatsApp items in Needs_Action, classifies them by urgency, and gives a summary. Read-only, no actions taken, no files moved or modified.
---

# WhatsApp Summary Skill

## When to use
Trigger whenever the user asks "what WhatsApp messages came in", "summarize WhatsApp",
"any important WhatsApp messages", or similar.

## Steps
1. List all files matching WHATSAPP_*.md in /Needs_Action.
2. For each file, extract the sender name, message content, and timestamp from the content.
3. Classify each one as Urgent, Important, or Unimportant using the same logic
   as the Email Triage Rubric in Company_Handbook.md:
   - Urgent: mentions deadlines, money, direct business requests, or explicit urgency words
   - Important: genuine questions or requests with no hard deadline
   - Unimportant: casual chat, confirmations, non-actionable replies
4. Present a summary grouped by urgency category, most urgent first.
5. This is a read-only skill — do NOT create Plan.md files, do NOT move files to
   /Done, and do NOT create any Pending_Approval files. Just report back.