# =========================================================
# INSTAGRAM DM BOT — VPS SAFE SINGLE FILE
# =========================================================

# =========================
# VPS SAFE PREFLIGHT (NO CRASH)
# =========================
import os, sys, subprocess, shutil, platform

def _sh(cmd):
    try:
        subprocess.run(
            cmd,
            shell=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            timeout=300
        )
    except Exception:
        pass

def vps_safe_boot():
    # ensure pip
    try:
        import pip  # noqa
    except Exception:
        _sh(f"{sys.executable} -m ensurepip")

    # ensure playwright
    try:
        import playwright  # noqa
    except Exception:
        _sh(f"{sys.executable} -m pip install -U playwright")

    # ensure chromium (best effort)
    _sh(f"{sys.executable} -m playwright install chromium")

    # linux deps (root only; best effort)
    if platform.system().lower() == "linux":
        try:
            is_root = (os.geteuid() == 0)
        except Exception:
            is_root = False
        if is_root and shutil.which("apt-get"):
            _sh(
                "apt-get update -y && apt-get install -y "
                "libnss3 libatk1.0-0 libatk-bridge2.0-0 libcups2 "
                "libdrm2 libxkbcommon0 libxcomposite1 libxdamage1 "
                "libxfixes3 libxrandr2 libgbm1 libasound2 "
                "libpangocairo-1.0-0 libpango-1.0-0 libcairo2 "
                "libgtk-3-0"
            )

vps_safe_boot()

# =========================
# IMPORTS
# =========================
import time
import asyncio
import logging
from typing import Optional
from urllib.parse import unquote
from playwright.async_api import async_playwright, Page, BrowserContext

# =========================
# CONFIG (AUTO-FILLED)
# =========================
SESSION_ID = "79873486751%3AgTuF7XV4Xd84Iy%3A4%3AAYjRzSGL8YhmTTa4xB7En7iMzzD_qWUEO3ZEnGg0BA"
DM_URL = "https://www.instagram.com/direct/t/26449888534598796/"
MESSAGE = """HATER RANDIPUTRA ☺️ तेरी मां यह से वहां तक की र.ण्डी  -------------------
🤽🏻९००००००००000000000🔥000000000🔥 तेरी MAA XHODNE वाला सिर्फ °° lof!! °° है KAMJOR GNDMARI MAA KE लड़के 😂  HATER RANDIPUTRA ☺️  गलत ही चुदाई होगे तेरी तो गेलचोद ------/😭/000000000🔥000000000🔥⛄>>§§§§~{HATER RANDIPUTRA ☺️ }तेरी मां यह से वहां तक की र.ण्डी  -------------------🤽🏻९००००००००000000000🔥000000000🔥 तेरी MAA XHODNE वाला सिर्फ °° lof!! °° है KAMJOR GNDMARI MAA KE लड़के 😂  HATER RANDIPUTRA ☺️  गलत ही चुदाई होगे तेरी तो गेलचोद ------/😭/000000000🔥000000000🔥⛄>>§§§§~{HATER RANDIPUTRA ☺️ }तेरी मां यह से वहां तक की र.ण्डी  -------------------🤽🏻९००००००००000000000🔥000000000🔥 तेरी MAA XHODNE वाला सिर्फ °° lof!! °° है KAMJOR GNDMARI MAA KE लड़के 😂  HATER RANDIPUTRA ☺️  गलत ही चुदाई होगे तेरी तो गेलचोद ------/😭/000000000🔥000000000🔥⛄>>§§§§~{HATER RANDIPUTRA ☺️ }तेरी मां यह से वहां तक की र.ण्डी  -------------------🤽🏻९००००००००000000000🔥00000HATER RANDIPUTRA ☺️ तेरी मां यह से वहां तक की र.ण्डी  -------------------
🤽🏻९००००००००000000000🔥000000000🔥 तेरी MAA XHODNE वाला सिर्फ °° lof!! °° है KAMJOR GNDMARI MAA KE लड़के 😂  HATER RANDIPUTRA ☺️  गलत ही चुदाई होगे तेरी तो गेलचोद ------/😭/000000000🔥000000000🔥⛄>>§§§§~{HATER RANDIPUTRA ☺️ }तेरी मां यह से वहां तक की र.ण्डी  -------------------🤽🏻९००००००००000000000🔥000000000🔥 तेरी MAA XHODNE वाला सिर्फ °° lof!! °° है KAMJOR GNDMARI MAA KE लड़के 😂  HATER RANDIPUTRA ☺️  गलत ही चुदाई होगे तेरी तो गेलचोद ------/😭/000000000🔥000000000🔥⛄>>§§§§~{HATER RANDIPUTRA ☺️ }तेरी मां यह से वहां तक की रण्डी  -------------------🤽🏻९००००००००000000000🔥000000000🔥 तेरी MAA XHODNE वाला सिर्फ °° lof!! °° है KAMJOR GNDMARI MAA KE लड़के 😂  HATER RANDIPUTRA ☺️  गलत ही चुदाई होगे तेरी तो गेलचोद ------/😭/000000000🔥000000000🔥⛄>>§§§§~{HATER RANDIPUTRA ☺️ }तेरी मां यह से वहां तक की र.ण्डी  -------------------🤽🏻९००००००००000000000🔥000000000🔥 तेरी MAA XHODNE वाला सिर्फ °° lof!! °°   -------------------🤽🏻९००००००००000000000🔥000000000🔥 तेरी MAA XHODNE वाला सिर्फ °° lof!! °° है KAMJOR GNDMARI MAA KE लड़के 😂  HATER RANDIPUTRA ☺️  गलत ही चुदाई होगे तेरी तो गेलचोद ------/😭/000000000🔥000000000🔥⛄>>§§§§~{HATER RANDIPUTRA ☺️ }तेरी मां यह से वहां तक की र.ण्डी  -------------------🤽🏻९००००००००000000000🔥000000000🔥 तेरी MAA XHODNE वाला सिर्फ °° lof!! °° है KAMJOR GNDMARI MAA KE लड़के 😂
"""

THREADS = 4          # fixed threads
MAX_MESSAGES = 0     # 0 = infinite

# =========================
# TUNING
# =========================
BASE_DELAY = 0.07
BURST = 5
RECYCLE_AFTER = 100
RECYCLE_COOLDOWN = 1.0
ERROR_BACKOFF = 1.0
VERIFY_SETTLE_MS = 30

# =========================
# LOGGING
# =========================
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

# =========================
# STATS
# =========================
class Stats:
    def __init__(self):
        self.sent = 0
        self.failed = 0
        self.lock = asyncio.Lock()

    async def inc_sent(self, n=1):
        async with self.lock:
            self.sent += n

    async def inc_failed(self, n=1):
        async with self.lock:
            self.failed += n

STATS = Stats()

# =========================
# HELPERS
# =========================
async def prepare_context(pw) -> BrowserContext:
    browser = await pw.chromium.launch(
        headless=True,  # change to False only for visual testing
        args=["--no-sandbox", "--disable-dev-shm-usage"]
    )
    context = await browser.new_context(locale="en-US", viewport=None)
    await context.add_cookies([{
        "name": "sessionid",
        "value": unquote(SESSION_ID),
        "domain": ".instagram.com",
        "path": "/",
        "secure": True,
        "httpOnly": True,
        "sameSite": "None"
    }])
    return context

async def open_chat_page(context: BrowserContext) -> Page:
    page = await context.new_page()
    await page.goto(DM_URL, wait_until="domcontentloaded", timeout=120000)
    await page.wait_for_selector(
        'textarea[placeholder="Message..."], div[role="textbox"][contenteditable="true"]',
        timeout=120000
    )
    return page

async def send_once(page: Page) -> bool:
    box = page.locator(
        'textarea[placeholder="Message..."], div[role="textbox"][contenteditable="true"]'
    ).first
    await box.fill(MESSAGE)
    await box.press("Enter")
    await page.wait_for_timeout(VERIFY_SETTLE_MS)
    return True

# =========================
# WORKER
# =========================
async def worker(context: BrowserContext, tid: int):
    sent_local = 0
    page: Optional[Page] = None

    async def recycle():
        nonlocal page
        try:
            if page:
                await page.close()
        except Exception:
            pass
        page = await open_chat_page(context)

    await recycle()

    while True:
        if MAX_MESSAGES and sent_local >= MAX_MESSAGES:
            break

        try:
            for _ in range(BURST):
                if MAX_MESSAGES and sent_local >= MAX_MESSAGES:
                    break
                ok = await send_once(page)
                if ok:
                    sent_local += 1
                    await STATS.inc_sent(1)
                else:
                    await STATS.inc_failed(1)

            if sent_local > 0 and sent_local % RECYCLE_AFTER == 0:
                await asyncio.sleep(RECYCLE_COOLDOWN)
                await recycle()

            await asyncio.sleep(BASE_DELAY)

        except Exception:
            logging.warning(f"Thread {tid} transient error; backing off")
            await STATS.inc_failed(1)
            await asyncio.sleep(ERROR_BACKOFF)

# =========================
# LIVE DASHBOARD
# =========================
async def dashboard(start_ts: float):
    while True:
        try:
            os.system("cls" if os.name == "nt" else "clear")
        except Exception:
            pass
        elapsed = max(1, int(time.time() - start_ts))
        rate = STATS.sent / elapsed
        print("INSTAGRAM DM SENDER — VPS SAFE")
        print("-" * 40)
        print(f"Threads     : {THREADS}")
        print(f"Delay/Burst : {BASE_DELAY}s / {BURST}")
        print(f"Recycle     : {RECYCLE_AFTER}")
        print(f"Sent        : {STATS.sent}")
        print(f"Failed      : {STATS.failed}")
        print(f"Avg rate    : {rate:.2f} msg/s")
        print("CTRL+C to stop")
        await asyncio.sleep(2)

# =========================
# MAIN
# =========================
async def main():
    start_ts = time.time()
    async with async_playwright() as pw:
        context = await prepare_context(pw)
        tasks = [asyncio.create_task(worker(context, i)) for i in range(THREADS)]
        tasks.append(asyncio.create_task(dashboard(start_ts)))
        await asyncio.gather(*tasks)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        pass
    except Exception:
        # hard fail-safe: no traceback spam
        time.sleep(2)
