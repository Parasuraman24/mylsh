"""Browser tools and toolkit."""

from mylsh.tools.playwright.click import ClickTool
from mylsh.tools.playwright.current_page import CurrentWebPageTool
from mylsh.tools.playwright.extract_hyperlinks import (
    ExtractHyperlinksTool,
)
from mylsh.tools.playwright.extract_text import ExtractTextTool
from mylsh.tools.playwright.get_elements import GetElementsTool
from mylsh.tools.playwright.navigate import NavigateTool
from mylsh.tools.playwright.navigate_back import NavigateBackTool

__all__ = [
    "NavigateTool",
    "NavigateBackTool",
    "ExtractTextTool",
    "ExtractHyperlinksTool",
    "GetElementsTool",
    "ClickTool",
    "CurrentWebPageTool",
]
