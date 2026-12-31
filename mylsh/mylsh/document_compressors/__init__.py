import importlib
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from mylsh.document_compressors.dashscope_rerank import (
        DashScopeRerank,
    )
    from mylsh.document_compressors.flashrank_rerank import (
        FlashrankRerank,
    )
    from mylsh.document_compressors.infinity_rerank import (
        InfinityRerank,
    )
    from mylsh.document_compressors.jina_rerank import (
        JinaRerank,
    )
    from mylsh.document_compressors.llmlingua_filter import (
        LLMLinguaCompressor,
    )
    from mylsh.document_compressors.openvino_rerank import (
        OpenVINOReranker,
    )
    from mylsh.document_compressors.rankllm_rerank import (
        RankLLMRerank,
    )
    from mylsh.document_compressors.volcengine_rerank import (
        VolcengineRerank,
    )

_module_lookup = {
    "LLMLinguaCompressor": "mylsh.document_compressors.llmlingua_filter",
    "OpenVINOReranker": "mylsh.document_compressors.openvino_rerank",
    "JinaRerank": "mylsh.document_compressors.jina_rerank",
    "RankLLMRerank": "mylsh.document_compressors.rankllm_rerank",
    "FlashrankRerank": "mylsh.document_compressors.flashrank_rerank",
    "DashScopeRerank": "mylsh.document_compressors.dashscope_rerank",
    "VolcengineRerank": "mylsh.document_compressors.volcengine_rerank",
    "InfinityRerank": "mylsh.document_compressors.infinity_rerank",
}


def __getattr__(name: str) -> Any:
    if name in _module_lookup:
        module = importlib.import_module(_module_lookup[name])
        return getattr(module, name)
    raise AttributeError(f"module {__name__} has no attribute {name}")


__all__ = [
    "LLMLinguaCompressor",
    "OpenVINOReranker",
    "FlashrankRerank",
    "JinaRerank",
    "RankLLMRerank",
    "DashScopeRerank",
    "VolcengineRerank",
    "InfinityRerank",
]
