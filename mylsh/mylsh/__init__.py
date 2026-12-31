"""mylsh: community integrations for LangChain, with a built-in help browser.

Derived from langchain-community 0.4.2 (MIT, Copyright (c) 2024 LangChain).
Run ``mylsh.man()`` to open the graphical manual.
"""

from importlib import metadata

try:
    __version__ = metadata.version(__package__)
except metadata.PackageNotFoundError:
    # Case where package metadata is not available.
    __version__ = ""
del metadata  # optional, avoids polluting the results of dir(__package__)

__author__ = "PARASURAMAN E"
__email__ = "g63909731@gmail.com"


def man(topic: str = "") -> None:
    """Open the pop-up manual. ``topic`` is an optional path such as ``"llms"``."""
    from mylsh._man import show

    show(topic)
