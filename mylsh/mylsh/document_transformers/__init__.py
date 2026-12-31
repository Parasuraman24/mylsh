"""**Document Transformers** are classes to transform Documents.

**Document Transformers** usually used to transform a lot of Documents in a single run.

**Class hierarchy:**

.. code-block::

    BaseDocumentTransformer --> <name>  # Examples: DoctranQATransformer, DoctranTextTranslator

**Main helpers:**

.. code-block::

    Document
"""  # noqa: E501

import importlib
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from mylsh.document_transformers.beautiful_soup_transformer import (
        BeautifulSoupTransformer,
    )
    from mylsh.document_transformers.doctran_text_extract import (
        DoctranPropertyExtractor,
    )
    from mylsh.document_transformers.doctran_text_qa import (
        DoctranQATransformer,
    )
    from mylsh.document_transformers.doctran_text_translate import (
        DoctranTextTranslator,
    )
    from mylsh.document_transformers.embeddings_redundant_filter import (
        EmbeddingsClusteringFilter,
        EmbeddingsRedundantFilter,
        get_stateful_documents,
    )
    from mylsh.document_transformers.google_translate import (
        GoogleTranslateTransformer,
    )
    from mylsh.document_transformers.html2text import (
        Html2TextTransformer,
    )
    from mylsh.document_transformers.long_context_reorder import (
        LongContextReorder,
    )
    from mylsh.document_transformers.markdownify import (
        MarkdownifyTransformer,
    )
    from mylsh.document_transformers.nuclia_text_transform import (
        NucliaTextTransformer,
    )
    from mylsh.document_transformers.openai_functions import (
        OpenAIMetadataTagger,
    )

__all__ = [
    "BeautifulSoupTransformer",
    "DoctranPropertyExtractor",
    "DoctranQATransformer",
    "DoctranTextTranslator",
    "EmbeddingsClusteringFilter",
    "EmbeddingsRedundantFilter",
    "GoogleTranslateTransformer",
    "Html2TextTransformer",
    "LongContextReorder",
    "MarkdownifyTransformer",
    "NucliaTextTransformer",
    "OpenAIMetadataTagger",
    "get_stateful_documents",
]

_module_lookup = {
    "BeautifulSoupTransformer": "mylsh.document_transformers.beautiful_soup_transformer",  # noqa: E501
    "DoctranPropertyExtractor": "mylsh.document_transformers.doctran_text_extract",  # noqa: E501
    "DoctranQATransformer": "mylsh.document_transformers.doctran_text_qa",
    "DoctranTextTranslator": "mylsh.document_transformers.doctran_text_translate",  # noqa: E501
    "EmbeddingsClusteringFilter": "mylsh.document_transformers.embeddings_redundant_filter",  # noqa: E501
    "EmbeddingsRedundantFilter": "mylsh.document_transformers.embeddings_redundant_filter",  # noqa: E501
    "GoogleTranslateTransformer": "mylsh.document_transformers.google_translate",  # noqa: E501
    "Html2TextTransformer": "mylsh.document_transformers.html2text",
    "LongContextReorder": "mylsh.document_transformers.long_context_reorder",  # noqa: E501
    "MarkdownifyTransformer": "mylsh.document_transformers.markdownify",
    "NucliaTextTransformer": "mylsh.document_transformers.nuclia_text_transform",  # noqa: E501
    "OpenAIMetadataTagger": "mylsh.document_transformers.openai_functions",  # noqa: E501
    "get_stateful_documents": "mylsh.document_transformers.embeddings_redundant_filter",  # noqa: E501
}


def __getattr__(name: str) -> Any:
    if name in _module_lookup:
        module = importlib.import_module(_module_lookup[name])
        return getattr(module, name)
    raise AttributeError(f"module {__name__} has no attribute {name}")
