"""Headless Chromium (Playwright) photographs HTML pages as PNG."""

from pathlib import Path
from types import TracebackType
from typing import Self

from playwright.sync_api import Page, sync_playwright


class Renderer:
    """One browser for a whole build; use it as a context manager so it always closes."""

    def __init__(self) -> None:
        self._playwright = sync_playwright().start()
        self._browser = self._playwright.chromium.launch()
        self._pages: dict[float, Page] = {}

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        self._browser.close()
        self._playwright.stop()

    def html_to_png(self, html: str, out: Path, width: int, height: int, scale: float) -> None:
        """Photograph html at width by height CSS pixels and scale device pixels per CSS pixel.
        What the page leaves transparent stays transparent, such as a card's rounded corners."""
        page = self._page(scale)
        page.set_viewport_size({"width": width, "height": height})
        page.set_content(html, wait_until="load")
        page.evaluate("document.fonts.ready")
        # editor.js sets this once every editor, snippet and preview is drawn.
        page.wait_for_function("window.__ready === true", timeout=15000)
        png = page.screenshot(
            clip={"x": 0, "y": 0, "width": width, "height": height}, omit_background=True
        )
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_bytes(png)

    def _page(self, scale: float) -> Page:
        if scale not in self._pages:
            self._pages[scale] = self._browser.new_context(device_scale_factor=scale).new_page()
        return self._pages[scale]
