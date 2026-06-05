import logging
import os

from playwright.async_api import async_playwright, Playwright


class BrowserContextManager:
    def __init__(self):
        self.pw_ctx = async_playwright()

    async def __aenter__(self):
        opt = {}
        if os.environ.get('PW_BROWSER_PATH'):
            opt['executable_path'] = os.environ.get('PW_BROWSER_PATH')
        if os.environ.get('PW_HEADLESS', '').lower() == 'false':
            opt['headless'] = False

        logging.debug(f'opt = {opt}')

        pw = await self.pw_ctx.__aenter__()
        return await pw.chromium.launch(
            **opt,
            # executable_path='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
            # headless=False,
        )

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        return await self.pw_ctx.__aexit__(exc_type, exc_val, exc_tb)


def open_browser() -> BrowserContextManager:
    return BrowserContextManager()
