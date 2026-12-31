"""**Chat message history** stores a history of the message interactions in a chat.


**Class hierarchy:**

.. code-block::

    BaseChatMessageHistory --> <name>ChatMessageHistory  # Examples: FileChatMessageHistory, PostgresChatMessageHistory

**Main helpers:**

.. code-block::

    AIMessage, HumanMessage, BaseMessage

"""  # noqa: E501

import importlib
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from mylsh.chat_message_histories.cassandra import (
        CassandraChatMessageHistory,
    )
    from mylsh.chat_message_histories.cosmos_db import (
        CosmosDBChatMessageHistory,
    )
    from mylsh.chat_message_histories.dynamodb import (
        DynamoDBChatMessageHistory,
    )
    from mylsh.chat_message_histories.elasticsearch import (
        ElasticsearchChatMessageHistory,
    )
    from mylsh.chat_message_histories.file import (
        FileChatMessageHistory,
    )
    from mylsh.chat_message_histories.firestore import (
        FirestoreChatMessageHistory,
    )
    from mylsh.chat_message_histories.in_memory import (
        ChatMessageHistory,
    )
    from mylsh.chat_message_histories.kafka import (
        KafkaChatMessageHistory,
    )
    from mylsh.chat_message_histories.momento import (
        MomentoChatMessageHistory,
    )
    from mylsh.chat_message_histories.postgres import (
        PostgresChatMessageHistory,
    )
    from mylsh.chat_message_histories.redis import (
        RedisChatMessageHistory,
    )
    from mylsh.chat_message_histories.rocksetdb import (
        RocksetChatMessageHistory,
    )
    from mylsh.chat_message_histories.singlestoredb import (
        SingleStoreDBChatMessageHistory,
    )
    from mylsh.chat_message_histories.sql import (
        SQLChatMessageHistory,
    )
    from mylsh.chat_message_histories.streamlit import (
        StreamlitChatMessageHistory,
    )
    from mylsh.chat_message_histories.tidb import (
        TiDBChatMessageHistory,
    )
    from mylsh.chat_message_histories.upstash_redis import (
        UpstashRedisChatMessageHistory,
    )
    from mylsh.chat_message_histories.xata import (
        XataChatMessageHistory,
    )
    from mylsh.chat_message_histories.zep import (
        ZepChatMessageHistory,
    )
    from mylsh.chat_message_histories.zep_cloud import (
        ZepCloudChatMessageHistory,
    )

__all__ = [
    "CassandraChatMessageHistory",
    "ChatMessageHistory",
    "CosmosDBChatMessageHistory",
    "DynamoDBChatMessageHistory",
    "ElasticsearchChatMessageHistory",
    "FileChatMessageHistory",
    "FirestoreChatMessageHistory",
    "MomentoChatMessageHistory",
    "PostgresChatMessageHistory",
    "RedisChatMessageHistory",
    "RocksetChatMessageHistory",
    "SQLChatMessageHistory",
    "SingleStoreDBChatMessageHistory",
    "StreamlitChatMessageHistory",
    "TiDBChatMessageHistory",
    "UpstashRedisChatMessageHistory",
    "XataChatMessageHistory",
    "ZepChatMessageHistory",
    "ZepCloudChatMessageHistory",
    "KafkaChatMessageHistory",
]

_module_lookup = {
    "CassandraChatMessageHistory": "mylsh.chat_message_histories.cassandra",  # noqa: E501
    "ChatMessageHistory": "mylsh.chat_message_histories.in_memory",
    "CosmosDBChatMessageHistory": "mylsh.chat_message_histories.cosmos_db",  # noqa: E501
    "DynamoDBChatMessageHistory": "mylsh.chat_message_histories.dynamodb",
    "ElasticsearchChatMessageHistory": "mylsh.chat_message_histories.elasticsearch",  # noqa: E501
    "FileChatMessageHistory": "mylsh.chat_message_histories.file",
    "FirestoreChatMessageHistory": "mylsh.chat_message_histories.firestore",  # noqa: E501
    "MomentoChatMessageHistory": "mylsh.chat_message_histories.momento",
    "PostgresChatMessageHistory": "mylsh.chat_message_histories.postgres",
    "RedisChatMessageHistory": "mylsh.chat_message_histories.redis",
    "RocksetChatMessageHistory": "mylsh.chat_message_histories.rocksetdb",
    "SQLChatMessageHistory": "mylsh.chat_message_histories.sql",
    "SingleStoreDBChatMessageHistory": "mylsh.chat_message_histories.singlestoredb",  # noqa: E501
    "StreamlitChatMessageHistory": "mylsh.chat_message_histories.streamlit",  # noqa: E501
    "TiDBChatMessageHistory": "mylsh.chat_message_histories.tidb",
    "UpstashRedisChatMessageHistory": "mylsh.chat_message_histories.upstash_redis",  # noqa: E501
    "XataChatMessageHistory": "mylsh.chat_message_histories.xata",
    "ZepChatMessageHistory": "mylsh.chat_message_histories.zep",
    "ZepCloudChatMessageHistory": "mylsh.chat_message_histories.zep_cloud",  # noqa: E501
    "KafkaChatMessageHistory": "mylsh.chat_message_histories.kafka",
}


def __getattr__(name: str) -> Any:
    if name in _module_lookup:
        module = importlib.import_module(_module_lookup[name])
        return getattr(module, name)
    raise AttributeError(f"module {__name__} has no attribute {name}")
