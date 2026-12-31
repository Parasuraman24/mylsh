"""**Retriever** class returns Documents given a text **query**.

It is more general than a vector store. A retriever does not need to be able to
store documents, only to return (or retrieve) it. Vector stores can be used as
the backbone of a retriever, but there are other types of retrievers as well.

**Class hierarchy:**

.. code-block::

    BaseRetriever --> <name>Retriever  # Examples: ArxivRetriever, MergerRetriever

**Main helpers:**

.. code-block::

    Document, Serializable, Callbacks,
    CallbackManagerForRetrieverRun, AsyncCallbackManagerForRetrieverRun
"""

import importlib
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from mylsh.retrievers.arcee import (
        ArceeRetriever,
    )
    from mylsh.retrievers.arxiv import (
        ArxivRetriever,
    )
    from mylsh.retrievers.asknews import (
        AskNewsRetriever,
    )
    from mylsh.retrievers.azure_ai_search import (
        AzureAISearchRetriever,
        AzureCognitiveSearchRetriever,
    )
    from mylsh.retrievers.bedrock import (
        AmazonKnowledgeBasesRetriever,
    )
    from mylsh.retrievers.bm25 import (
        BM25Retriever,
    )
    from mylsh.retrievers.breebs import (
        BreebsRetriever,
    )
    from mylsh.retrievers.chaindesk import (
        ChaindeskRetriever,
    )
    from mylsh.retrievers.chatgpt_plugin_retriever import (
        ChatGPTPluginRetriever,
    )
    from mylsh.retrievers.cohere_rag_retriever import (
        CohereRagRetriever,
    )
    from mylsh.retrievers.docarray import (
        DocArrayRetriever,
    )
    from mylsh.retrievers.dria_index import (
        DriaRetriever,
    )
    from mylsh.retrievers.elastic_search_bm25 import (
        ElasticSearchBM25Retriever,
    )
    from mylsh.retrievers.embedchain import (
        EmbedchainRetriever,
    )
    from mylsh.retrievers.google_cloud_documentai_warehouse import (
        GoogleDocumentAIWarehouseRetriever,
    )
    from mylsh.retrievers.google_vertex_ai_search import (
        GoogleCloudEnterpriseSearchRetriever,
        GoogleVertexAIMultiTurnSearchRetriever,
        GoogleVertexAISearchRetriever,
    )
    from mylsh.retrievers.kay import (
        KayAiRetriever,
    )
    from mylsh.retrievers.kendra import (
        AmazonKendraRetriever,
    )
    from mylsh.retrievers.knn import (
        KNNRetriever,
    )
    from mylsh.retrievers.llama_index import (
        LlamaIndexGraphRetriever,
        LlamaIndexRetriever,
    )
    from mylsh.retrievers.metal import (
        MetalRetriever,
    )
    from mylsh.retrievers.milvus import (
        MilvusRetriever,
    )
    from mylsh.retrievers.nanopq import NanoPQRetriever
    from mylsh.retrievers.needle import NeedleRetriever
    from mylsh.retrievers.outline import (
        OutlineRetriever,
    )
    from mylsh.retrievers.pinecone_hybrid_search import (
        PineconeHybridSearchRetriever,
    )
    from mylsh.retrievers.pubmed import (
        PubMedRetriever,
    )
    from mylsh.retrievers.rememberizer import (
        RememberizerRetriever,
    )
    from mylsh.retrievers.remote_retriever import (
        RemoteLangChainRetriever,
    )
    from mylsh.retrievers.svm import (
        SVMRetriever,
    )
    from mylsh.retrievers.tavily_search_api import (
        TavilySearchAPIRetriever,
    )
    from mylsh.retrievers.tfidf import (
        TFIDFRetriever,
    )
    from mylsh.retrievers.thirdai_neuraldb import NeuralDBRetriever
    from mylsh.retrievers.vespa_retriever import (
        VespaRetriever,
    )
    from mylsh.retrievers.weaviate_hybrid_search import (
        WeaviateHybridSearchRetriever,
    )
    from mylsh.retrievers.web_research import WebResearchRetriever
    from mylsh.retrievers.wikipedia import (
        WikipediaRetriever,
    )
    from mylsh.retrievers.you import (
        YouRetriever,
    )
    from mylsh.retrievers.zep import (
        ZepRetriever,
    )
    from mylsh.retrievers.zep_cloud import (
        ZepCloudRetriever,
    )
    from mylsh.retrievers.zilliz import (
        ZillizRetriever,
    )


_module_lookup = {
    "AmazonKendraRetriever": "mylsh.retrievers.kendra",
    "AmazonKnowledgeBasesRetriever": "mylsh.retrievers.bedrock",
    "ArceeRetriever": "mylsh.retrievers.arcee",
    "ArxivRetriever": "mylsh.retrievers.arxiv",
    "AskNewsRetriever": "mylsh.retrievers.asknews",
    "AzureAISearchRetriever": "mylsh.retrievers.azure_ai_search",
    "AzureCognitiveSearchRetriever": "mylsh.retrievers.azure_ai_search",
    "BM25Retriever": "mylsh.retrievers.bm25",
    "BreebsRetriever": "mylsh.retrievers.breebs",
    "ChaindeskRetriever": "mylsh.retrievers.chaindesk",
    "ChatGPTPluginRetriever": "mylsh.retrievers.chatgpt_plugin_retriever",
    "CohereRagRetriever": "mylsh.retrievers.cohere_rag_retriever",
    "DocArrayRetriever": "mylsh.retrievers.docarray",
    "DriaRetriever": "mylsh.retrievers.dria_index",
    "ElasticSearchBM25Retriever": "mylsh.retrievers.elastic_search_bm25",
    "EmbedchainRetriever": "mylsh.retrievers.embedchain",
    "GoogleCloudEnterpriseSearchRetriever": "mylsh.retrievers.google_vertex_ai_search",  # noqa: E501
    "GoogleDocumentAIWarehouseRetriever": "mylsh.retrievers.google_cloud_documentai_warehouse",  # noqa: E501
    "GoogleVertexAIMultiTurnSearchRetriever": "mylsh.retrievers.google_vertex_ai_search",  # noqa: E501
    "GoogleVertexAISearchRetriever": "mylsh.retrievers.google_vertex_ai_search",  # noqa: E501
    "KNNRetriever": "mylsh.retrievers.knn",
    "KayAiRetriever": "mylsh.retrievers.kay",
    "LlamaIndexGraphRetriever": "mylsh.retrievers.llama_index",
    "LlamaIndexRetriever": "mylsh.retrievers.llama_index",
    "MetalRetriever": "mylsh.retrievers.metal",
    "MilvusRetriever": "mylsh.retrievers.milvus",
    "NanoPQRetriever": "mylsh.retrievers.nanopq",
    "NeedleRetriever": "mylsh.retrievers.needle",
    "OutlineRetriever": "mylsh.retrievers.outline",
    "PineconeHybridSearchRetriever": "mylsh.retrievers.pinecone_hybrid_search",  # noqa: E501
    "PubMedRetriever": "mylsh.retrievers.pubmed",
    "RememberizerRetriever": "mylsh.retrievers.rememberizer",
    "RemoteLangChainRetriever": "mylsh.retrievers.remote_retriever",
    "SVMRetriever": "mylsh.retrievers.svm",
    "TFIDFRetriever": "mylsh.retrievers.tfidf",
    "TavilySearchAPIRetriever": "mylsh.retrievers.tavily_search_api",
    "VespaRetriever": "mylsh.retrievers.vespa_retriever",
    "WeaviateHybridSearchRetriever": "mylsh.retrievers.weaviate_hybrid_search",  # noqa: E501
    "WebResearchRetriever": "mylsh.retrievers.web_research",
    "WikipediaRetriever": "mylsh.retrievers.wikipedia",
    "YouRetriever": "mylsh.retrievers.you",
    "ZepRetriever": "mylsh.retrievers.zep",
    "ZepCloudRetriever": "mylsh.retrievers.zep_cloud",
    "ZillizRetriever": "mylsh.retrievers.zilliz",
    "NeuralDBRetriever": "mylsh.retrievers.thirdai_neuraldb",
}


def __getattr__(name: str) -> Any:
    if name in _module_lookup:
        module = importlib.import_module(_module_lookup[name])
        return getattr(module, name)
    raise AttributeError(f"module {__name__} has no attribute {name}")


__all__ = [
    "AmazonKendraRetriever",
    "AmazonKnowledgeBasesRetriever",
    "ArceeRetriever",
    "ArxivRetriever",
    "AskNewsRetriever",
    "AzureAISearchRetriever",
    "AzureCognitiveSearchRetriever",
    "BM25Retriever",
    "BreebsRetriever",
    "ChaindeskRetriever",
    "ChatGPTPluginRetriever",
    "CohereRagRetriever",
    "DocArrayRetriever",
    "DriaRetriever",
    "ElasticSearchBM25Retriever",
    "EmbedchainRetriever",
    "GoogleCloudEnterpriseSearchRetriever",
    "GoogleDocumentAIWarehouseRetriever",
    "GoogleVertexAIMultiTurnSearchRetriever",
    "GoogleVertexAISearchRetriever",
    "KayAiRetriever",
    "KNNRetriever",
    "LlamaIndexGraphRetriever",
    "LlamaIndexRetriever",
    "MetalRetriever",
    "MilvusRetriever",
    "NanoPQRetriever",
    "NeedleRetriever",
    "NeuralDBRetriever",
    "OutlineRetriever",
    "PineconeHybridSearchRetriever",
    "PubMedRetriever",
    "RememberizerRetriever",
    "RemoteLangChainRetriever",
    "SVMRetriever",
    "TavilySearchAPIRetriever",
    "TFIDFRetriever",
    "VespaRetriever",
    "WeaviateHybridSearchRetriever",
    "WebResearchRetriever",
    "WikipediaRetriever",
    "YouRetriever",
    "ZepRetriever",
    "ZepCloudRetriever",
    "ZillizRetriever",
]
