"""**Chat Loaders** load chat messages from common communications platforms.

Load chat messages from various
communications platforms such as Facebook Messenger, Telegram, and
WhatsApp. The loaded chat messages can be used for fine-tuning models.

**Class hierarchy:**

.. code-block::

    BaseChatLoader --> <name>ChatLoader  # Examples: WhatsAppChatLoader, IMessageChatLoader

**Main helpers:**

.. code-block::

    ChatSession

"""  # noqa: E501

import importlib
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from mylsh.chat_loaders.base import (
        BaseChatLoader,
    )
    from mylsh.chat_loaders.facebook_messenger import (
        FolderFacebookMessengerChatLoader,
        SingleFileFacebookMessengerChatLoader,
    )
    from mylsh.chat_loaders.imessage import (
        IMessageChatLoader,
    )
    from mylsh.chat_loaders.langsmith import (
        LangSmithDatasetChatLoader,
        LangSmithRunChatLoader,
    )
    from mylsh.chat_loaders.slack import (
        SlackChatLoader,
    )
    from mylsh.chat_loaders.telegram import (
        TelegramChatLoader,
    )
    from mylsh.chat_loaders.whatsapp import (
        WhatsAppChatLoader,
    )

__all__ = [
    "BaseChatLoader",
    "FolderFacebookMessengerChatLoader",
    "IMessageChatLoader",
    "LangSmithDatasetChatLoader",
    "LangSmithRunChatLoader",
    "SingleFileFacebookMessengerChatLoader",
    "SlackChatLoader",
    "TelegramChatLoader",
    "WhatsAppChatLoader",
]

_module_lookup = {
    "BaseChatLoader": "langchain_core.chat_loaders",
    "FolderFacebookMessengerChatLoader": "mylsh.chat_loaders.facebook_messenger",  # noqa: E501
    "IMessageChatLoader": "mylsh.chat_loaders.imessage",
    "LangSmithDatasetChatLoader": "mylsh.chat_loaders.langsmith",
    "LangSmithRunChatLoader": "mylsh.chat_loaders.langsmith",
    "SingleFileFacebookMessengerChatLoader": "mylsh.chat_loaders.facebook_messenger",  # noqa: E501
    "SlackChatLoader": "mylsh.chat_loaders.slack",
    "TelegramChatLoader": "mylsh.chat_loaders.telegram",
    "WhatsAppChatLoader": "mylsh.chat_loaders.whatsapp",
}


def __getattr__(name: str) -> Any:
    if name in _module_lookup:
        module = importlib.import_module(_module_lookup[name])
        return getattr(module, name)
    raise AttributeError(f"module {__name__} has no attribute {name}")
