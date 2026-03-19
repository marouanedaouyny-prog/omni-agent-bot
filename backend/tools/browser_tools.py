"""Browser automation tool."""
import logging
from typing import Optional

logger = logging.getLogger(__name__)


class BrowserToolError(Exception):
    """Browser tool error."""
    pass


class BrowserTool:
    """Browser automation tool using Playwright."""
    
    def __init__(self):
        self.browser = None
        self.page = None
    
    async def init(self, headless: bool = True):
        """Initialize browser."""
        try:
            from playwright.async_api import async_playwright
            p = await async_playwright().start()
            self.browser = await p.chromium.launch(headless=headless)
            self.page = await self.browser.new_page()
            logger.info("✓ Browser initialized")
        except Exception as e:
            logger.error(f"Browser init error: {e}")
            raise BrowserToolError(str(e))
    
    async def browse(self, url: str) -> str:
        """Navigate to URL and get content."""
        try:
            await self.page.goto(url, wait_until="networkidle")
            content = await self.page.content()
            logger.info(f"✓ Browsed: {url}")
            return content
        except Exception as e:
            logger.error(f"Browse error: {e}")
            raise BrowserToolError(str(e))
    
    async def click(self, selector: str) -> bool:
        """Click element."""
        try:
            await self.page.click(selector)
            logger.info(f"✓ Clicked: {selector}")
            return True
        except Exception as e:
            logger.error(f"Click error: {e}")
            return False
    
    async def fill(self, selector: str, text: str) -> bool:
        """Fill form field."""
        try:
            await self.page.fill(selector, text)
            logger.info(f"✓ Filled: {selector}")
            return True
        except Exception as e:
            logger.error(f"Fill error: {e}")
            return False
    
    async def extract_text(self, selector: str) -> Optional[str]:
        """Extract text from element."""
        try:
            text = await self.page.text_content(selector)
            return text
        except Exception as e:
            logger.error(f"Extract error: {e}")
            return None
    
    async def screenshot(self, path: str) -> bool:
        """Take screenshot."""
        try:
            await self.page.screenshot(path=path)
            logger.info(f"✓ Screenshot: {path}")
            return True
        except Exception as e:
            logger.error(f"Screenshot error: {e}")
            return False
    
    async def close(self):
        """Close browser."""
        try:
            if self.browser:
                await self.browser.close()
            logger.info("✓ Browser closed")
        except Exception as e:
            logger.error(f"Close error: {e}")
