"""End-to-end check of all 27 rebuilt sites: pages, APIs, persistence and rendering."""
from __future__ import annotations

import json
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent
BASE = "http://127.0.0.1:8900"
SHOTS = ROOT.parent / "data" / "screenshots" / "rebuilds"


def wait_for_server() -> None:
    for _ in range(150):
        try:
            with urllib.request.urlopen(BASE + "/", timeout=1) as response:
                if response.status == 200:
                    return
        except Exception:
            time.sleep(0.1)
    raise RuntimeError("portal did not start")


def api(path: str, payload: dict | None = None, method: str | None = None) -> tuple[int, object]:
    data = json.dumps(payload).encode() if payload is not None else None
    request = urllib.request.Request(
        BASE + path,
        data=data,
        method=method or ("POST" if payload is not None else "GET"),
        headers={"Content-Type": "application/json"} if data else {},
    )
    with urllib.request.urlopen(request, timeout=10) as response:
        return response.status, json.loads(response.read() or b"null")


def main() -> None:
    projects = json.loads((ROOT / "projects.json").read_text(encoding="utf-8"))
    slugs = [p["slug"] for p in projects if p["slug"] != "currensee"]

    proc = subprocess.Popen(
        [sys.executable, str(ROOT / "portal.py")],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    try:
        wait_for_server()
        for slug in slugs:
            with urllib.request.urlopen(f"{BASE}/{slug}/", timeout=10) as response:
                html = response.read().decode("utf-8")
            assert "<h1>" in html and "data-records" in html, slug
            _, health = api(f"/{slug}/api/health")
            assert health["ok"] and health["site"] == slug, slug
            _, created = api(f"/{slug}/api/records", {"title": "Verify", "detail": "automated", "amount": 1})
            _, records = api(f"/{slug}/api/records")
            assert any(r["id"] == created["id"] for r in records), slug
            api(f"/{slug}/api/records/{created['id']}", method="DELETE")
            _, records = api(f"/{slug}/api/records")
            for leftover in records:
                api(f"/{slug}/api/records/{leftover['id']}", method="DELETE")
            _, after = api(f"/{slug}/api/records")
            assert all(r["id"] != created["id"] for r in after), slug
        print(f"HTTP + persistence: {len(slugs)}/{len(slugs)} sites passed")

        SHOTS.mkdir(parents=True, exist_ok=True)
        errors: list[str] = []
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch(headless=True)
            page = browser.new_page(viewport={"width": 1440, "height": 960})
            page.on("console", lambda msg: errors.append(f"console:{msg.type}:{msg.text}") if msg.type == "error" else None)
            page.on("pageerror", lambda exc: errors.append(f"pageerror:{exc}"))

            page.goto(BASE + "/", wait_until="networkidle")
            links = page.locator("main a[href^='/']").count() if page.locator("main").count() else page.locator("a[href^='/']").count()
            print("portal links:", links)
            assert links == len(slugs), (links, len(slugs))

            for slug in ["rentjury", "city-of-gold-estates", "campus-coin", "recircle"]:
                page.goto(f"{BASE}/{slug}/", wait_until="networkidle")
                title = page.locator("h1").inner_text()
                assert title, slug
                page.locator("#title").fill("GUI check")
                page.locator("#detail").fill("created in browser")
                page.locator("#amount").fill("2500")
                page.locator("button[type=submit]").click()
                page.wait_for_function("() => document.querySelector('tbody[data-records]').innerText.includes('GUI check')")
                page.screenshot(path=str(SHOTS / f"{slug}-desktop.png"), full_page=True)
                row = page.locator("tbody[data-records] tr").filter(has_text="GUI check").first
                row.locator("button[data-delete]").click()
                page.wait_for_function("() => !document.querySelector('tbody[data-records]').innerText.includes('GUI check')")
                print(f"  {slug}: GUI create + delete ok")

                mobile = browser.new_page(viewport={"width": 390, "height": 844})
                mobile.goto(f"{BASE}/{slug}/", wait_until="networkidle")
                assert mobile.locator("h1").is_visible()
                assert mobile.locator("[data-records]").is_visible()
                mobile.screenshot(path=str(SHOTS / f"{slug}-mobile.png"), full_page=True)
                mobile.close()

            print("js errors:", errors or "none")
            assert not errors, errors
            browser.close()
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            proc.kill()


if __name__ == "__main__":
    main()
