"""Azure Cognitive Services Tools."""

from mylsh.tools.azure_cognitive_services.form_recognizer import (
    AzureCogsFormRecognizerTool,
)
from mylsh.tools.azure_cognitive_services.image_analysis import (
    AzureCogsImageAnalysisTool,
)
from mylsh.tools.azure_cognitive_services.speech2text import (
    AzureCogsSpeech2TextTool,
)
from mylsh.tools.azure_cognitive_services.text2speech import (
    AzureCogsText2SpeechTool,
)
from mylsh.tools.azure_cognitive_services.text_analytics_health import (
    AzureCogsTextAnalyticsHealthTool,
)

__all__ = [
    "AzureCogsImageAnalysisTool",
    "AzureCogsFormRecognizerTool",
    "AzureCogsSpeech2TextTool",
    "AzureCogsText2SpeechTool",
    "AzureCogsTextAnalyticsHealthTool",
]
