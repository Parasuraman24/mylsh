"""**Vector store** stores embedded data and performs vector search.

One of the most common ways to store and search over unstructured data is to
embed it and store the resulting embedding vectors, and then query the store
and retrieve the data that are 'most similar' to the embedded query.
"""  # noqa: E501

import importlib
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from langchain_core.vectorstores import (
        VectorStore,
    )

    from mylsh.vectorstores.aerospike import (
        Aerospike,
    )
    from mylsh.vectorstores.alibabacloud_opensearch import (
        AlibabaCloudOpenSearch,
        AlibabaCloudOpenSearchSettings,
    )
    from mylsh.vectorstores.analyticdb import (
        AnalyticDB,
    )
    from mylsh.vectorstores.annoy import (
        Annoy,
    )
    from mylsh.vectorstores.apache_doris import (
        ApacheDoris,
    )
    from mylsh.vectorstores.aperturedb import (
        ApertureDB,
    )
    from mylsh.vectorstores.astradb import (
        AstraDB,
    )
    from mylsh.vectorstores.atlas import (
        AtlasDB,
    )
    from mylsh.vectorstores.awadb import (
        AwaDB,
    )
    from mylsh.vectorstores.azure_cosmos_db import (
        AzureCosmosDBVectorSearch,
    )
    from mylsh.vectorstores.azure_cosmos_db_no_sql import (
        AzureCosmosDBNoSqlVectorSearch,
    )
    from mylsh.vectorstores.azuresearch import (
        AzureSearch,
    )
    from mylsh.vectorstores.bagel import (
        Bagel,
    )
    from mylsh.vectorstores.baiducloud_vector_search import (
        BESVectorStore,
    )
    from mylsh.vectorstores.baiduvectordb import (
        BaiduVectorDB,
    )
    from mylsh.vectorstores.bigquery_vector_search import (
        BigQueryVectorSearch,
    )
    from mylsh.vectorstores.cassandra import (
        Cassandra,
    )
    from mylsh.vectorstores.chroma import (
        Chroma,
    )
    from mylsh.vectorstores.clarifai import (
        Clarifai,
    )
    from mylsh.vectorstores.clickhouse import (
        Clickhouse,
        ClickhouseSettings,
    )
    from mylsh.vectorstores.couchbase import (
        CouchbaseVectorStore,
    )
    from mylsh.vectorstores.dashvector import (
        DashVector,
    )
    from mylsh.vectorstores.dingo import (
        Dingo,
    )
    from mylsh.vectorstores.docarray import (
        DocArrayHnswSearch,
        DocArrayInMemorySearch,
    )
    from mylsh.vectorstores.documentdb import (
        DocumentDBVectorSearch,
    )
    from mylsh.vectorstores.duckdb import (
        DuckDB,
    )
    from mylsh.vectorstores.ecloud_vector_search import (
        EcloudESVectorStore,
    )
    from mylsh.vectorstores.elastic_vector_search import (
        ElasticKnnSearch,
        ElasticVectorSearch,
    )
    from mylsh.vectorstores.elasticsearch import (
        ElasticsearchStore,
    )
    from mylsh.vectorstores.epsilla import (
        Epsilla,
    )
    from mylsh.vectorstores.faiss import (
        FAISS,
    )
    from mylsh.vectorstores.hologres import (
        Hologres,
    )
    from mylsh.vectorstores.infinispanvs import (
        InfinispanVS,
    )
    from mylsh.vectorstores.inmemory import (
        InMemoryVectorStore,
    )
    from mylsh.vectorstores.kdbai import (
        KDBAI,
    )
    from mylsh.vectorstores.kinetica import (
        DistanceStrategy,
        Kinetica,
        KineticaSettings,
    )
    from mylsh.vectorstores.lancedb import (
        LanceDB,
    )
    from mylsh.vectorstores.lantern import (
        Lantern,
    )
    from mylsh.vectorstores.llm_rails import (
        LLMRails,
    )
    from mylsh.vectorstores.manticore_search import (
        ManticoreSearch,
        ManticoreSearchSettings,
    )
    from mylsh.vectorstores.marqo import (
        Marqo,
    )
    from mylsh.vectorstores.meilisearch import (
        Meilisearch,
    )
    from mylsh.vectorstores.momento_vector_index import (
        MomentoVectorIndex,
    )
    from mylsh.vectorstores.myscale import (
        MyScale,
        MyScaleSettings,
    )
    from mylsh.vectorstores.opensearch_vector_search import (
        OpenSearchVectorSearch,
    )
    from mylsh.vectorstores.pathway import (
        PathwayVectorClient,
    )
    from mylsh.vectorstores.pgembedding import (
        PGEmbedding,
    )
    from mylsh.vectorstores.pgvector import (
        PGVector,
    )
    from mylsh.vectorstores.redis import (
        Redis,
    )
    from mylsh.vectorstores.relyt import (
        Relyt,
    )
    from mylsh.vectorstores.rocksetdb import (
        Rockset,
    )
    from mylsh.vectorstores.scann import (
        ScaNN,
    )
    from mylsh.vectorstores.semadb import (
        SemaDB,
    )
    from mylsh.vectorstores.singlestoredb import (
        SingleStoreDB,
    )
    from mylsh.vectorstores.sklearn import (
        SKLearnVectorStore,
    )
    from mylsh.vectorstores.sqlitevec import (
        SQLiteVec,
    )
    from mylsh.vectorstores.sqlitevss import (
        SQLiteVSS,
    )
    from mylsh.vectorstores.starrocks import (
        StarRocks,
    )
    from mylsh.vectorstores.supabase import (
        SupabaseVectorStore,
    )
    from mylsh.vectorstores.surrealdb import (
        SurrealDBStore,
    )
    from mylsh.vectorstores.tablestore import (
        TablestoreVectorStore,
    )
    from mylsh.vectorstores.tair import (
        Tair,
    )
    from mylsh.vectorstores.tencentvectordb import (
        TencentVectorDB,
    )
    from mylsh.vectorstores.thirdai_neuraldb import (
        NeuralDBClientVectorStore,
        NeuralDBVectorStore,
    )
    from mylsh.vectorstores.tidb_vector import (
        TiDBVectorStore,
    )
    from mylsh.vectorstores.tiledb import (
        TileDB,
    )
    from mylsh.vectorstores.timescalevector import (
        TimescaleVector,
    )
    from mylsh.vectorstores.typesense import (
        Typesense,
    )
    from mylsh.vectorstores.upstash import (
        UpstashVectorStore,
    )
    from mylsh.vectorstores.usearch import (
        USearch,
    )
    from mylsh.vectorstores.vald import (
        Vald,
    )
    from mylsh.vectorstores.vearch import (
        Vearch,
    )
    from mylsh.vectorstores.vectara import (
        Vectara,
    )
    from mylsh.vectorstores.vespa import (
        VespaStore,
    )
    from mylsh.vectorstores.vlite import (
        VLite,
    )
    from mylsh.vectorstores.yellowbrick import (
        Yellowbrick,
    )
    from mylsh.vectorstores.zep import (
        ZepVectorStore,
    )
    from mylsh.vectorstores.zep_cloud import (
        ZepCloudVectorStore,
    )
    from mylsh.vectorstores.zilliz import (
        Zilliz,
    )

__all__ = [
    "Aerospike",
    "AlibabaCloudOpenSearch",
    "AlibabaCloudOpenSearchSettings",
    "AnalyticDB",
    "Annoy",
    "ApacheDoris",
    "ApertureDB",
    "AstraDB",
    "AtlasDB",
    "AwaDB",
    "AzureCosmosDBNoSqlVectorSearch",
    "AzureCosmosDBVectorSearch",
    "AzureSearch",
    "BESVectorStore",
    "Bagel",
    "BaiduVectorDB",
    "BigQueryVectorSearch",
    "Cassandra",
    "Chroma",
    "Clarifai",
    "Clickhouse",
    "ClickhouseSettings",
    "CouchbaseVectorStore",
    "DashVector",
    "Dingo",
    "DistanceStrategy",
    "DocArrayHnswSearch",
    "DocArrayInMemorySearch",
    "DocumentDBVectorSearch",
    "DuckDB",
    "EcloudESVectorStore",
    "ElasticKnnSearch",
    "ElasticVectorSearch",
    "ElasticsearchStore",
    "Epsilla",
    "FAISS",
    "Hologres",
    "InMemoryVectorStore",
    "InfinispanVS",
    "KDBAI",
    "Kinetica",
    "KineticaSettings",
    "LLMRails",
    "LanceDB",
    "Lantern",
    "ManticoreSearch",
    "ManticoreSearchSettings",
    "Marqo",
    "Meilisearch",
    "MomentoVectorIndex",
    "MyScale",
    "MyScaleSettings",
    "NeuralDBClientVectorStore",
    "NeuralDBVectorStore",
    "OpenSearchVectorSearch",
    "PGEmbedding",
    "PGVector",
    "PathwayVectorClient",
    "Redis",
    "Relyt",
    "Rockset",
    "SKLearnVectorStore",
    "SQLiteVec",
    "SQLiteVSS",
    "ScaNN",
    "SemaDB",
    "SingleStoreDB",
    "StarRocks",
    "SupabaseVectorStore",
    "SurrealDBStore",
    "TablestoreVectorStore",
    "Tair",
    "TencentVectorDB",
    "TiDBVectorStore",
    "TileDB",
    "TimescaleVector",
    "Typesense",
    "UpstashVectorStore",
    "USearch",
    "Vald",
    "Vearch",
    "Vectara",
    "VectorStore",
    "VespaStore",
    "VLite",
    "Yellowbrick",
    "ZepVectorStore",
    "ZepCloudVectorStore",
    "Zilliz",
]

_module_lookup = {
    "Aerospike": "mylsh.vectorstores.aerospike",
    "AlibabaCloudOpenSearch": "mylsh.vectorstores.alibabacloud_opensearch",  # noqa: E501
    "AlibabaCloudOpenSearchSettings": "mylsh.vectorstores.alibabacloud_opensearch",  # noqa: E501
    "AnalyticDB": "mylsh.vectorstores.analyticdb",
    "Annoy": "mylsh.vectorstores.annoy",
    "ApacheDoris": "mylsh.vectorstores.apache_doris",
    "ApertureDB": "mylsh.vectorstores.aperturedb",
    "AstraDB": "mylsh.vectorstores.astradb",
    "AtlasDB": "mylsh.vectorstores.atlas",
    "AwaDB": "mylsh.vectorstores.awadb",
    "AzureCosmosDBNoSqlVectorSearch": "mylsh.vectorstores.azure_cosmos_db_no_sql",  # noqa: E501
    "AzureCosmosDBVectorSearch": "mylsh.vectorstores.azure_cosmos_db",  # noqa: E501
    "AzureSearch": "mylsh.vectorstores.azuresearch",
    "BaiduVectorDB": "mylsh.vectorstores.baiduvectordb",
    "BESVectorStore": "mylsh.vectorstores.baiducloud_vector_search",
    "Bagel": "mylsh.vectorstores.bageldb",
    "BigQueryVectorSearch": "mylsh.vectorstores.bigquery_vector_search",
    "Cassandra": "mylsh.vectorstores.cassandra",
    "Chroma": "mylsh.vectorstores.chroma",
    "Clarifai": "mylsh.vectorstores.clarifai",
    "Clickhouse": "mylsh.vectorstores.clickhouse",
    "ClickhouseSettings": "mylsh.vectorstores.clickhouse",
    "CouchbaseVectorStore": "mylsh.vectorstores.couchbase",
    "DashVector": "mylsh.vectorstores.dashvector",
    "Dingo": "mylsh.vectorstores.dingo",
    "DistanceStrategy": "mylsh.vectorstores.kinetica",
    "DocArrayHnswSearch": "mylsh.vectorstores.docarray",
    "DocArrayInMemorySearch": "mylsh.vectorstores.docarray",
    "DocumentDBVectorSearch": "mylsh.vectorstores.documentdb",
    "DuckDB": "mylsh.vectorstores.duckdb",
    "EcloudESVectorStore": "mylsh.vectorstores.ecloud_vector_search",
    "ElasticKnnSearch": "mylsh.vectorstores.elastic_vector_search",
    "ElasticVectorSearch": "mylsh.vectorstores.elastic_vector_search",
    "ElasticsearchStore": "mylsh.vectorstores.elasticsearch",
    "Epsilla": "mylsh.vectorstores.epsilla",
    "FAISS": "mylsh.vectorstores.faiss",
    "Hologres": "mylsh.vectorstores.hologres",
    "InfinispanVS": "mylsh.vectorstores.infinispanvs",
    "InMemoryVectorStore": "mylsh.vectorstores.inmemory",
    "KDBAI": "mylsh.vectorstores.kdbai",
    "Kinetica": "mylsh.vectorstores.kinetica",
    "KineticaSettings": "mylsh.vectorstores.kinetica",
    "LLMRails": "mylsh.vectorstores.llm_rails",
    "LanceDB": "mylsh.vectorstores.lancedb",
    "Lantern": "mylsh.vectorstores.lantern",
    "ManticoreSearch": "mylsh.vectorstores.manticore_search",
    "ManticoreSearchSettings": "mylsh.vectorstores.manticore_search",
    "Marqo": "mylsh.vectorstores.marqo",
    "Meilisearch": "mylsh.vectorstores.meilisearch",
    "MomentoVectorIndex": "mylsh.vectorstores.momento_vector_index",
    "MyScale": "mylsh.vectorstores.myscale",
    "MyScaleSettings": "mylsh.vectorstores.myscale",
    "NeuralDBClientVectorStore": "mylsh.vectorstores.thirdai_neuraldb",
    "NeuralDBVectorStore": "mylsh.vectorstores.thirdai_neuraldb",
    "OpenSearchVectorSearch": "mylsh.vectorstores.opensearch_vector_search",  # noqa: E501
    "PathwayVectorClient": "mylsh.vectorstores.pathway",
    "PGEmbedding": "mylsh.vectorstores.pgembedding",
    "PGVector": "mylsh.vectorstores.pgvector",
    "Redis": "mylsh.vectorstores.redis",
    "Relyt": "mylsh.vectorstores.relyt",
    "Rockset": "mylsh.vectorstores.rocksetdb",
    "SKLearnVectorStore": "mylsh.vectorstores.sklearn",
    "SQLiteVec": "mylsh.vectorstores.sqlitevec",
    "SQLiteVSS": "mylsh.vectorstores.sqlitevss",
    "ScaNN": "mylsh.vectorstores.scann",
    "SemaDB": "mylsh.vectorstores.semadb",
    "SingleStoreDB": "mylsh.vectorstores.singlestoredb",
    "StarRocks": "mylsh.vectorstores.starrocks",
    "SupabaseVectorStore": "mylsh.vectorstores.supabase",
    "SurrealDBStore": "mylsh.vectorstores.surrealdb",
    "TablestoreVectorStore": "mylsh.vectorstores.tablestore",
    "Tair": "mylsh.vectorstores.tair",
    "TencentVectorDB": "mylsh.vectorstores.tencentvectordb",
    "TiDBVectorStore": "mylsh.vectorstores.tidb_vector",
    "TileDB": "mylsh.vectorstores.tiledb",
    "TimescaleVector": "mylsh.vectorstores.timescalevector",
    "Typesense": "mylsh.vectorstores.typesense",
    "UpstashVectorStore": "mylsh.vectorstores.upstash",
    "USearch": "mylsh.vectorstores.usearch",
    "Vald": "mylsh.vectorstores.vald",
    "Vearch": "mylsh.vectorstores.vearch",
    "Vectara": "mylsh.vectorstores.vectara",
    "VectorStore": "langchain_core.vectorstores",
    "VespaStore": "mylsh.vectorstores.vespa",
    "VLite": "mylsh.vectorstores.vlite",
    "Yellowbrick": "mylsh.vectorstores.yellowbrick",
    "ZepVectorStore": "mylsh.vectorstores.zep",
    "ZepCloudVectorStore": "mylsh.vectorstores.zep_cloud",
    "Zilliz": "mylsh.vectorstores.zilliz",
}


def __getattr__(name: str) -> Any:
    if name in _module_lookup:
        module = importlib.import_module(_module_lookup[name])
        return getattr(module, name)
    raise AttributeError(f"module {__name__} has no attribute {name}")
