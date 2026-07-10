import os
import json
import time
import argparse
import logging
from pathlib import Path
from datetime import datetime

from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

SCOPES = ['https://www.googleapis.com/auth/gmail.modify']

VAULT_PATH = Path("E:/Digital FTE/AI_Employee_Vault")
NEEDS_ACTION = VAULT_PATH / "Needs_Action"
LOGS = VAULT_PATH / "Logs"

TOKEN_FILE = VAULT_PATH / "token.json"
CREDS_FILE = VAULT_PATH / "credentials.json"
PROCESSED_FILE = VAULT_PATH / "processed_ids.json"

QUERY = "is:unread"  # easier for testing

NEEDS_ACTION.mkdir(parents=True, exist_ok=True)
LOGS.mkdir(parents=True, exist_ok=True)

logging.basicConfig(
    filename=LOGS / "gmail_watcher.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)

def console(message):
    now = datetime.utcnow().strftime("%Y-%m-%d %H:%M:%SZ")
    print(f"[{now}] {message}")

def load_processed_ids():
    if PROCESSED_FILE.exists():
        try:
            return set(json.loads(PROCESSED_FILE.read_text(encoding="utf-8")))
        except Exception:
            return set()
    return set()

def save_processed_ids(ids):
    PROCESSED_FILE.write_text(
        json.dumps(sorted(list(ids)), indent=2),
        encoding="utf-8"
    )

def get_service():
    creds = None

    if TOKEN_FILE.exists():
        creds = Credentials.from_authorized_user_file(str(TOKEN_FILE), SCOPES)

    if not creds or not creds.valid:
        if not CREDS_FILE.exists():
            raise FileNotFoundError(
                f"credentials.json not found at: {CREDS_FILE}"
            )

        flow = InstalledAppFlow.from_client_secrets_file(str(CREDS_FILE), SCOPES)
        creds = flow.run_local_server(port=0)
        TOKEN_FILE.write_text(creds.to_json(), encoding="utf-8")

    return build("gmail", "v1", credentials=creds)

def get_header(headers, name):
    for h in headers:
        if h.get("name", "").lower() == name.lower():
            return h.get("value", "Unknown")
    return "Unknown"

def clean_filename(text):
    text = text or "no_subject"
    allowed = []
    for char in text:
        if char.isalnum() or char in (" ", "-", "_"):
            allowed.append(char)
        else:
            allowed.append("_")
    return "".join(allowed).strip().replace(" ", "_")[:60]

def create_markdown_file(service, msg_id):
    msg = service.users().messages().get(
        userId="me",
        id=msg_id,
        format="metadata",
        metadataHeaders=["From", "Subject", "Date"]
    ).execute()

    headers = msg.get("payload", {}).get("headers", [])

    sender = get_header(headers, "From")
    subject = get_header(headers, "Subject")
    email_date = get_header(headers, "Date")
    snippet = msg.get("snippet", "")

    filename = f"EMAIL_{clean_filename(subject)}_{msg_id}.md"
    filepath = NEEDS_ACTION / filename

    content = f"""---
type: email
sender: "{sender.replace('"', "'")}"
subject: "{subject.replace('"', "'")}"
received_at: "{datetime.now().isoformat()}"
email_date: "{email_date.replace('"', "'")}"
priority: normal
status: pending
gmail_id: "{msg_id}"
---

# Gmail Message

## From
{sender}

## Subject
{subject}

## Date
{email_date}

## Snippet
{snippet}

## Suggested Actions
- [ ] Review this email
- [ ] Decide if reply is needed
- [ ] Create Plan.md in /Plans
- [ ] Move to /Done after processing

## Safety
This watcher is read-only. It does not send, delete, archive, or modify emails.
"""

    filepath.write_text(content, encoding="utf-8")
    return filepath

def check_once(service):
    processed_ids = load_processed_ids()

    results = service.users().messages().list(
        userId="me",
        q=QUERY,
        maxResults=10
    ).execute()

    messages = results.get("messages", [])
    new_count = 0

    for message in messages:
        msg_id = message["id"]

        if msg_id in processed_ids:
            continue

        try:
            filepath = create_markdown_file(service, msg_id)
            processed_ids.add(msg_id)
            new_count += 1
            logging.info(f"Created file: {filepath}")
            console(f"Created: {filepath.name}")

        except Exception as e:
            logging.error(f"Failed to process email {msg_id}: {e}")
            console(f"Error processing email {msg_id}: {e}")

    save_processed_ids(processed_ids)
    return new_count, len(processed_ids)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--once", action="store_true", help="Run one check only")
    parser.add_argument("--reset", action="store_true", help="Clear processed_ids.json")
    args = parser.parse_args()

    if args.reset and PROCESSED_FILE.exists():
        PROCESSED_FILE.unlink()
        console("processed_ids.json deleted")

    service = get_service()

    known_ids = len(load_processed_ids())
    console(f"Gmail watcher started (query: '{QUERY}', {known_ids} ids known)")
    logging.info(f"Gmail watcher started with query: {QUERY}")

    if args.once:
        new_count, total_known = check_once(service)
        console(f"Single pass complete — {new_count} new email(s). Total known: {total_known}")
        return

    while True:
        new_count, total_known = check_once(service)
        console(f"Checked Gmail — {new_count} new email(s). Total known: {total_known}")
        time.sleep(120)

if __name__ == "__main__":
    main()