import importlib
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from mylsh.document_loaders.parsers.audio import (
        OpenAIWhisperParser,
    )
    from mylsh.document_loaders.parsers.doc_intelligence import (
        AzureAIDocumentIntelligenceParser,
    )
    from mylsh.document_loaders.parsers.docai import (
        DocAIParser,
    )
    from mylsh.document_loaders.parsers.grobid import (
        GrobidParser,
    )
    from mylsh.document_loaders.parsers.html import (
        BS4HTMLParser,
    )
    from mylsh.document_loaders.parsers.images import (
        BaseImageBlobParser,
        LLMImageBlobParser,
        RapidOCRBlobParser,
        TesseractBlobParser,
    )
    from mylsh.document_loaders.parsers.language import (
        LanguageParser,
    )
    from mylsh.document_loaders.parsers.pdf import (
        PDFMinerParser,
        PDFPlumberParser,
        PyMuPDFParser,
        PyPDFium2Parser,
        PyPDFParser,
    )
    from mylsh.document_loaders.parsers.vsdx import (
        VsdxParser,
    )


_module_lookup = {
    "AzureAIDocumentIntelligenceParser": "mylsh.document_loaders.parsers.doc_intelligence",  # noqa: E501
    "BS4HTMLParser": "mylsh.document_loaders.parsers.html",
    "BaseImageBlobParser": "mylsh.document_loaders.parsers.images",
    "DocAIParser": "mylsh.document_loaders.parsers.docai",
    "GrobidParser": "mylsh.document_loaders.parsers.grobid",
    "LanguageParser": "mylsh.document_loaders.parsers.language",
    "LLMImageBlobParser": "mylsh.document_loaders.parsers.images",
    "OpenAIWhisperParser": "mylsh.document_loaders.parsers.audio",
    "PDFMinerParser": "mylsh.document_loaders.parsers.pdf",
    "PDFPlumberParser": "mylsh.document_loaders.parsers.pdf",
    "PyMuPDFParser": "mylsh.document_loaders.parsers.pdf",
    "PyPDFParser": "mylsh.document_loaders.parsers.pdf",
    "PyPDFium2Parser": "mylsh.document_loaders.parsers.pdf",
    "RapidOCRBlobParser": "mylsh.document_loaders.parsers.images",
    "TesseractBlobParser": "mylsh.document_loaders.parsers.images",
    "VsdxParser": "mylsh.document_loaders.parsers.vsdx",
}


def __getattr__(name: str) -> Any:
    if name in _module_lookup:
        module = importlib.import_module(_module_lookup[name])
        return getattr(module, name)
    raise AttributeError(f"module {__name__} has no attribute {name}")


__all__ = [
    "AzureAIDocumentIntelligenceParser",
    "BaseImageBlobParser",
    "BS4HTMLParser",
    "DocAIParser",
    "GrobidParser",
    "LanguageParser",
    "LLMImageBlobParser",
    "OpenAIWhisperParser",
    "PDFMinerParser",
    "PDFPlumberParser",
    "PyMuPDFParser",
    "PyPDFParser",
    "PyPDFium2Parser",
    "RapidOCRBlobParser",
    "TesseractBlobParser",
    "VsdxParser",
]
