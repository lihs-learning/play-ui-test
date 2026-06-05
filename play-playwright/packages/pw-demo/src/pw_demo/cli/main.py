import asyncio
import logging
import time

import pw_helper


async def run():
    async with pw_helper.open_browser() as browser:
        logging.info(f'browser version: {browser.version}')
        page = await browser.new_page()
        await page.add_init_script("delete Object.getPrototypeOf(navigator).webdriver")
        await page.goto("https://webtool.lihs.me/")
        is_webdriver = await page.evaluate('() => window.navigator.webdriver')
        logging.info(f'is_webdriver: {is_webdriver}')
        time.sleep(3)
        await browser.close()

def main():
    logging.getLogger().setLevel(logging.INFO)
    asyncio.run(run())

if __name__ == '__main__':
    main()
