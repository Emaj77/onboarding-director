#!/usr/bin/env python3
"""Check a rendered onboarding preview and save frames for visual review."""

import argparse
import re
from pathlib import Path


def check(ok, message):
    if not ok:
        raise SystemExit("FAIL — " + message)


def verify(browser, preview, out):
    page = browser.new_page(
        viewport={"width": 390, "height": 844}, reduced_motion="no-preference"
    )
    errors, external = [], []
    page.on("pageerror", lambda ex: errors.append(str(ex)))

    def only_local(route):
        url = route.request.url
        if url.startswith(("file:", "data:", "blob:")):
            route.continue_()
        else:
            external.append(url.split(":", 1)[0])
            route.abort()

    page.route("**/*", only_local)
    page.set_default_timeout(5000)
    page.goto(preview.as_uri())
    stage, next_button = page.locator("#stage"), page.locator("#next")
    dots = page.locator("#dots button")
    check(dots.count() == 3, "Expected three pages and the preview control IDs")

    def at(index):
        page.wait_for_function(
            """i => {
              const s=document.getElementById('stage');
              const b=document.querySelectorAll('#dots button')[i];
              return !s.hidden && Math.abs(Number(s.dataset.progress)-i)<0.00001 &&
                b.getAttribute('aria-current')==='step';
            }""",
            arg=index,
        )
        page.wait_for_timeout(90)
        check(
            len(page.locator('#titles [aria-hidden="false"] h1').all_inner_texts())
            == 1,
            "Expected one current heading",
        )
        check(next_button.inner_text().strip(), "Missing button text")

    def controls():
        return page.evaluate("""() => ['skip','next'].every(id=>{
          const el=document.getElementById(id),r=el.getBoundingClientRect();
          return r.height>=44 && r.width>=44 && r.left>=0 && r.right<=innerWidth+1
            && r.top>=0 && r.bottom<=innerHeight+1 &&
            el.contains(document.elementFromPoint(r.x+r.width/2,r.y+r.height/2));
        }) && document.documentElement.scrollWidth<=innerWidth+1""")

    def shot(name):
        if out:
            page.screenshot(path=str(out / (name + ".png")))

    def progress():
        return float(stage.get_attribute("data-progress"))

    def reversible(i):
        pos = stage.bounding_box()
        x, y = pos["x"] + 0.78 * pos["width"], pos["y"] + 0.44 * pos["height"]

        def drag(t):
            page.mouse.move(x - t * pos["width"], y, steps=6)
            page.wait_for_timeout(70)

        page.mouse.move(x, y)
        page.mouse.down()
        drag(0.5)
        check(abs(progress() - i - 0.5) < 0.025, "Drag did not track the pointer")
        drawing = page.locator("#art").inner_html()
        shot(f"{i + 1}-half")
        page.wait_for_timeout(140)
        check(
            page.locator("#art").inner_html() == drawing,
            "Illustration kept moving during hold",
        )
        drag(0.74)
        check(
            page.locator("#art").inner_html() != drawing,
            "Illustration does not follow progress",
        )
        drag(0.5)
        check(
            page.locator("#art").inner_html() == drawing,
            "Same position did not restore the same drawing",
        )
        drag(0)
        page.mouse.up()
        at(i)

    for i in range(3):
        at(i)
        check(controls(), "Controls obscured at rest")
        shot(str(i + 1))
        if i < 2:
            reversible(i)
            next_button.dblclick(delay=20)
            page.wait_for_function(
                "i=>{let n=Number(document.querySelector('#stage').dataset.progress);return n>i+.1 && n<i+.95}",
                arg=i,
            )
    next_button.click()
    check(page.locator("#destination").is_visible(), "Missing destination")
    page.locator("#replay").click()
    at(0)
    dots.nth(2).click()
    at(2)
    page.keyboard.press("ArrowLeft")
    at(1)
    page.locator("#skip").click()
    check(page.locator("#destination").is_visible(), "Skip did not exit")
    page.locator("#replay").click()
    page.emulate_media(reduced_motion="reduce")
    page.set_viewport_size({"width": 320, "height": 568})
    page.evaluate("document.documentElement.style.fontSize='200%'")
    for i in range(3):
        at(i)
        check(controls(), "Controls obscured on 320 × 568 with large text")
        check(
            page.evaluate("""()=>{const s=document.getElementById('stage');
              return s.scrollWidth<=s.clientWidth+1}"""),
            "Story overflows horizontally",
        )
        if i < 2:
            next_button.click()
            check(progress() == i + 1, "Reduced motion should jump to a whole page")
    shot("compact-large-type")
    check(not errors, "Browser errors " + str(errors))
    check(not external, "The preview requested a network resource")
    page.close()
    print(
        "PASS — reversible swipes, stable holds, controls, exits, reduced motion and small screen"
    )
    if out:
        print("Inspect the stills and handoffs in", out)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("preview", type=Path)
    parser.add_argument("--out", type=Path)
    parser.add_argument(
        "--engine", choices=["chromium", "webkit", "firefox"], default="chromium"
    )
    parser.add_argument(
        "--executable",
        type=Path,
        help="Optional path to an installed compatible browser",
    )
    args = parser.parse_args()
    check(args.preview.is_file(), "Preview not found")
    unresolved = re.findall(
        r"\{\{(?:NAME|ACCENT|ART|STORY|MOTION|END)\}\}",
        args.preview.read_text(encoding="utf-8"),
    )
    check(not unresolved, "Unfilled preview slots: " + ", ".join(sorted(set(unresolved))))
    if args.out:
        args.out.mkdir(parents=True, exist_ok=True)
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        raise SystemExit(
            "Missing Python Playwright. Check the preview manually or install Playwright with a browser."
        )
    with sync_playwright() as pw:
        browser = getattr(pw, args.engine).launch(
            executable_path=str(args.executable) if args.executable else None
        )
        try:
            verify(browser, args.preview.resolve(), args.out)
        finally:
            browser.close()


if __name__ == "__main__":
    main()
