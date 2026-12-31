"""Azure AI Services Tools."""

from mylsh.tools.azure_ai_services.document_intelligence import (
    AzureAiServicesDocumentIntelligenceTool,
)
from mylsh.tools.azure_ai_services.image_analysis import (
    AzureAiServicesImageAnalysisTool,
)
from mylsh.tools.azure_ai_services.speech_to_text import (
    AzureAiServicesSpeechToTextTool,
)
from mylsh.tools.azure_ai_services.text_analytics_for_health import (
    AzureAiServicesTextAnalyticsForHealthTool,
)
from mylsh.tools.azure_ai_services.text_to_speech import (
    AzureAiServicesTextToSpeechTool,
)

__all__ = [
    "AzureAiServicesDocumentIntelligenceTool",
    "AzureAiServicesImageAnalysisTool",
    "AzureAiServicesSpeechToTextTool",
    "AzureAiServicesTextToSpeechTool",
    "AzureAiServicesTextAnalyticsForHealthTool",
]
