# Gmail Watcher — Setup

Watches **unread + important** Gmail messages and saves each new one as a markdown
note in `/Needs_Action` (with YAML frontmatter) for the `vault-triage` skill to process.

- **Read-only** Gmail scope (`gmail.readonly`) — the watcher **cannot send or delete** mail.
- Deduplicates handled messages via `processed_ids.json`.
- Logs activity and errors to `/Logs/gmail_watcher.log`.

## One-time setup

1. In [Google Cloud Console](https://console.cloud.google.com/):
   - Create/select a project and **enable the Gmail API**.
   - Configure the OAuth consent screen (External is fine; add your Gmail as a test user).
   - Create an **OAuth client ID → Desktop app**.
2. Download the client JSON and save it in this folder as **`credentials.json`**.
3. First run (opens a browser once for consent):
   ```
   venv\Scripts\python.exe gmail_watcher.py --once
   ```
   A `token.json` is cached so future runs are non-interactive.

## Running

```
venv\Scripts\python.exe gmail_watcher.py              # poll forever (every 60s)
venv\Scripts\python.exe gmail_watcher.py --interval 120
venv\Scripts\python.exe gmail_watcher.py --once       # single pass (Task Scheduler / cron)
```

## Output frontmatter

Each note is written as `EMAIL_<subject-slug>_<gmail_id>.md`:

```yaml
type: email
sender: "..."
subject: "..."
received_at: "2025-07-07T16:00:00+00:00"
priority: urgent | high | normal   # from IMPORTANT / STARRED labels
status: unread
gmail_id: ...
thread_id: ...
```

## Security note

`credentials.json` and `token.json` are secrets. Keep them out of any sync/backup
that others can read. Deleting `token.json` forces re-consent.
