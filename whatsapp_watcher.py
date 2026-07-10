# whatsapp_watcher.py
import time
from pathlib import Path
from datetime import datetime
from playwright.sync_api import sync_playwright

VAULT = Path(__file__).parent
NEEDS_ACTION = VAULT / "Needs_Action"
SESSION_DIR = Path(__file__).parent / "whatsapp_session"

KEYWORDS = ['urgent', 'asap', 'invoice', 'payment', 'help', 'quote', 'pricing']

def check_whatsapp(page, processed_chats):
    page.wait_for_selector('[data-testid="chat-list"]', timeout=30000)
    chat_rows = page.query_selector_all('[data-testid="cell-frame-container"]')

    for row in chat_rows:
        try:
            has_unread = row.query_selector('[data-testid="icon-unread-count"]')
            if not has_unread:
                continue

            text = row.inner_text()
            chat_id = text[:50]

            if chat_id in processed_chats:
                continue

            if any(kw in text.lower() for kw in KEYWORDS):
                filename = f"WHATSAPP_{int(time.time())}.md"
                content = f"""---
type: whatsapp
received: {datetime.now().isoformat()}
priority: medium
status: pending
---

## Message Preview
{text}

## Suggested Actions
- [ ] Read full conversation
- [ ] Draft a reply
- [ ] Send via WhatsApp (REQUIRES APPROVAL)
"""
                (NEEDS_ACTION / filename).write_text(content)
                print(f"Logged WhatsApp message: {text[:60]}")

            processed_chats.add(chat_id)
        except Exception as e:
            print(f"Error processing a chat: {e}")

if __name__ == "__main__":
    processed = set()
    with sync_playwright() as p:
        context = p.chromium.launch_persistent_context(
            str(SESSION_DIR), headless=False
        )
        page = context.pages[0] if context.pages else context.new_page()
        page.goto("https://web.whatsapp.com")

        print("If this is your first run, scan the QR code in the browser window now.")
        input("Press Enter once you can see your chat list loaded in THIS window...")

        print("Watching WhatsApp for keyword messages... (Ctrl+C to stop)")

        try:
            while True:
                try:
                    check_whatsapp(page, processed)
                except Exception as e:
                    print(f"Error during check: {e}")
                    page.screenshot(path="whatsapp_debug.png", full_page=True)
                    print("Saved whatsapp_debug.png for inspection")
                time.sleep(30)
        except KeyboardInterrupt:
            pass
        finally:
            context.close()