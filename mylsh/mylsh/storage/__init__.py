"""**Storage** is an implementation of key-value store.

Storage module provides implementations of various key-value stores that conform
to a simple key-value interface.

The primary goal of these storages is to support caching.


**Class hierarchy:**

.. code-block::

    BaseStore --> <name>Store  # Examples: MongoDBStore, RedisStore

"""

import importlib
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from mylsh.storage.astradb import (
        AstraDBByteStore,
        AstraDBStore,
    )
    from mylsh.storage.cassandra import (
        CassandraByteStore,
    )
    from mylsh.storage.mongodb import MongoDBByteStore, MongoDBStore
    from mylsh.storage.redis import (
        RedisStore,
    )
    from mylsh.storage.sql import (
        SQLStore,
    )
    from mylsh.storage.upstash_redis import (
        UpstashRedisByteStore,
        UpstashRedisStore,
    )

__all__ = [
    "AstraDBByteStore",
    "AstraDBStore",
    "CassandraByteStore",
    "MongoDBStore",
    "MongoDBByteStore",
    "RedisStore",
    "SQLStore",
    "UpstashRedisByteStore",
    "UpstashRedisStore",
]

_module_lookup = {
    "AstraDBByteStore": "mylsh.storage.astradb",
    "AstraDBStore": "mylsh.storage.astradb",
    "CassandraByteStore": "mylsh.storage.cassandra",
    "MongoDBStore": "mylsh.storage.mongodb",
    "MongoDBByteStore": "mylsh.storage.mongodb",
    "RedisStore": "mylsh.storage.redis",
    "SQLStore": "mylsh.storage.sql",
    "UpstashRedisByteStore": "mylsh.storage.upstash_redis",
    "UpstashRedisStore": "mylsh.storage.upstash_redis",
}


def __getattr__(name: str) -> Any:
    if name in _module_lookup:
        module = importlib.import_module(_module_lookup[name])
        return getattr(module, name)
    raise AttributeError(f"module {__name__} has no attribute {name}")
