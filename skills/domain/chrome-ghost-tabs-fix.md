# Chrome Ghost Tabs Fix (native/host/wrapper/script)

## Problem

When opening HTML files in Chrome, 4 blank tabs automatically open:
- `native/` → ERR_CONNECTION_REFUSED
- `host/` → ERR_CONNECTION_REFUSED
- `wrapper/` → ERR_CONNECTION_REFUSED
- `script/` → ERR_CONNECTION_REFUSED

These appear on Chrome startup AND when opening local HTML files.

## Root Cause

**Claude AI Chrome Extension** opens these 4 tabs via `chrome-native-host.exe` located at:
```
%APPDATA%\Claude\ChromeNativeHost\chrome-native-host.exe
```

This native messaging host attempts to establish communication channels (native/host/wrapper/script) but fails on `file://` protocol, producing ERR_CONNECTION_REFUSED errors as visible tabs.

## Investigation Timeline (2026-03-08)

| Step | Hypothesis | Result |
|------|-----------|--------|
| 1. Read HTML source | Bug in HTML? | Clean — no scripts/links opening tabs |
| 2. Playwright test (no extensions) | Extension issue? | Only 1 tab — confirmed extension is the cause |
| 3. Disabled Manus AI | Manus is culprit? | Still 4 tabs — Manus is innocent |
| 4. Disabled Antigravity | Antigravity is culprit? | Still 4 tabs — Antigravity is innocent |
| 5. Disabled ALL extensions | Which one? | 4 tabs disappeared |
| 6. Found `chrome-native-host.exe` | Claude process? | Path: `AppData\Roaming\Claude\ChromeNativeHost\` |
| 7. Enabled Claude AI only | Claude AI? | **4 tabs returned — GUILTY** |

## Solution

**Delete the Claude AI Chrome Extension.**

If you use Claude Code CLI or Antigravity IDE, you do NOT need the Chrome extension. They are independent.

### How to Remove

1. Open `chrome://extensions`
2. Find "Claude AI" (クロードAIを解放：知的な対話、即時の知識...)
3. Click "削除" (Remove)
4. Restart Chrome
5. Verify: open any HTML file — no ghost tabs

## Prevention: Diagnostic Steps for Future Ghost Tab Issues

If mysterious tabs appear in Chrome again, follow this protocol:

### Step 1: Verify HTML is clean
```python
# Use Playwright to open the HTML with NO extensions
from playwright.async_api import async_playwright
async with async_playwright() as p:
    browser = await p.chromium.launch(headless=False)
    page = await browser.new_page()
    await page.goto(html_path.as_uri())
    # Check: only 1 tab? → HTML is clean, extension is the cause
    print(f"Tabs: {len(browser.contexts[0].pages)}")
```

### Step 2: Identify the extension
1. `chrome://extensions` → disable ALL extensions
2. Restart Chrome → ghost tabs gone? → Extension confirmed
3. Enable extensions ONE BY ONE, restart Chrome each time
4. When ghost tabs return → that extension is the culprit

### Step 3: Check native messaging hosts
```bash
# List registered native messaging hosts
reg query "HKCU\Software\Google\Chrome\NativeMessagingHosts"

# Find the executable
tasklist | grep -i "native-host\|chrome-native"
```

### Step 4: Check Chrome policies
```bash
reg query "HKLM\Software\Policies\Google\Chrome" 2>/dev/null
```

## Key Lesson

- Chrome extensions with native messaging can open tabs even when `file://` access is disabled
- `chrome-native-host.exe` runs as a separate process, not controlled by extension on/off toggle alone
- Always test with Playwright (zero extensions) first to rule out the HTML file
- The culprit may be an extension you trust (Claude AI in this case)

## Related

- `/html-to-pdf` — Use Playwright to generate PDFs (avoids Chrome print dialog issues)
- `/html-chrome` — Open HTML in Chrome for preview

---
Created: 2026-03-08
Purpose: Document the ghost tabs problem and systematic debugging protocol for all JPR members and AI agents
