---
type: pending_approval
action: send_email
created: 2026-07-10
status: awaiting_approval
---

# Pending Approval: Send Test Email

## What will happen
If you approve this by moving this file into `/Approved`, I will call the
`send_email` MCP tool **once** with exactly the following:

- **To:** humaf1904@gmail.com (yourself)
- **Subject:** AI Employee Test
- **Body:**
  ```
  This is a test of the send_email MCP tool.
  ```

## Notes
- No email has been sent yet. Per the Approval Rule, the `send_email` tool will
  NOT be called until this file is moved to `/Approved`.
- If you move this file to `/Rejected` instead, I will cancel and log why in
  Dashboard.md.
