"""**Tools** are classes that an Agent uses to interact with the world.

Each tool has a **description**. Agent uses the description to choose the right
tool for the job.

**Class hierarchy:**

.. code-block::

    ToolMetaclass --> BaseTool --> <name>Tool  # Examples: AIPluginTool, BaseGraphQLTool
                                   <name>      # Examples: BraveSearch, HumanInputRun

**Main helpers:**

.. code-block::

    CallbackManagerForToolRun, AsyncCallbackManagerForToolRun
"""

import importlib
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from langchain_core.tools import (
        BaseTool as BaseTool,
    )
    from langchain_core.tools import (
        StructuredTool as StructuredTool,
    )
    from langchain_core.tools import (
        Tool as Tool,
    )
    from langchain_core.tools.convert import tool as tool

    from mylsh.tools.ainetwork.app import (
        AINAppOps,
    )
    from mylsh.tools.ainetwork.owner import (
        AINOwnerOps,
    )
    from mylsh.tools.ainetwork.rule import (
        AINRuleOps,
    )
    from mylsh.tools.ainetwork.transfer import (
        AINTransfer,
    )
    from mylsh.tools.ainetwork.value import (
        AINValueOps,
    )
    from mylsh.tools.arxiv.tool import (
        ArxivQueryRun,
    )
    from mylsh.tools.asknews.tool import (
        AskNewsSearch,
    )
    from mylsh.tools.azure_ai_services import (
        AzureAiServicesDocumentIntelligenceTool,
        AzureAiServicesImageAnalysisTool,
        AzureAiServicesSpeechToTextTool,
        AzureAiServicesTextAnalyticsForHealthTool,
        AzureAiServicesTextToSpeechTool,
    )
    from mylsh.tools.azure_cognitive_services import (
        AzureCogsFormRecognizerTool,
        AzureCogsImageAnalysisTool,
        AzureCogsSpeech2TextTool,
        AzureCogsText2SpeechTool,
        AzureCogsTextAnalyticsHealthTool,
    )
    from mylsh.tools.bearly.tool import (
        BearlyInterpreterTool,
    )
    from mylsh.tools.bing_search.tool import (
        BingSearchResults,
        BingSearchRun,
    )
    from mylsh.tools.brave_search.tool import (
        BraveSearch,
    )
    from mylsh.tools.cassandra_database.tool import (
        GetSchemaCassandraDatabaseTool,  # noqa: F401
        GetTableDataCassandraDatabaseTool,  # noqa: F401
        QueryCassandraDatabaseTool,  # noqa: F401
    )
    from mylsh.tools.cogniswitch.tool import (
        CogniswitchKnowledgeRequest,
        CogniswitchKnowledgeSourceFile,
        CogniswitchKnowledgeSourceURL,
        CogniswitchKnowledgeStatus,
    )
    from mylsh.tools.connery import (
        ConneryAction,
    )
    from mylsh.tools.convert_to_openai import (
        format_tool_to_openai_function,
    )
    from mylsh.tools.dataherald import DataheraldTextToSQL
    from mylsh.tools.ddg_search.tool import (
        DuckDuckGoSearchResults,
        DuckDuckGoSearchRun,
    )
    from mylsh.tools.e2b_data_analysis.tool import (
        E2BDataAnalysisTool,
    )
    from mylsh.tools.edenai import (
        EdenAiExplicitImageTool,
        EdenAiObjectDetectionTool,
        EdenAiParsingIDTool,
        EdenAiParsingInvoiceTool,
        EdenAiSpeechToTextTool,
        EdenAiTextModerationTool,
        EdenAiTextToSpeechTool,
        EdenaiTool,
    )
    from mylsh.tools.eleven_labs.text2speech import (
        ElevenLabsText2SpeechTool,
    )
    from mylsh.tools.file_management import (
        CopyFileTool,
        DeleteFileTool,
        FileSearchTool,
        ListDirectoryTool,
        MoveFileTool,
        ReadFileTool,
        WriteFileTool,
    )
    from mylsh.tools.financial_datasets.balance_sheets import (
        BalanceSheets,
    )
    from mylsh.tools.financial_datasets.cash_flow_statements import (
        CashFlowStatements,
    )
    from mylsh.tools.financial_datasets.income_statements import (
        IncomeStatements,
    )
    from mylsh.tools.gmail import (
        GmailCreateDraft,
        GmailGetMessage,
        GmailGetThread,
        GmailSearch,
        GmailSendMessage,
    )
    from mylsh.tools.google_books import (
        GoogleBooksQueryRun,
    )
    from mylsh.tools.google_cloud.texttospeech import (
        GoogleCloudTextToSpeechTool,
    )
    from mylsh.tools.google_serper.tool import (
        GoogleSerperResults,
        GoogleSerperRun,
    )
    from mylsh.tools.graphql.tool import (
        BaseGraphQLTool,
    )
    from mylsh.tools.human.tool import (
        HumanInputRun,
    )
    from mylsh.tools.ifttt import (
        IFTTTWebhook,
    )
    from mylsh.tools.interaction.tool import (
        StdInInquireTool,
    )
    from mylsh.tools.jina_search.tool import JinaSearch
    from mylsh.tools.jira.tool import (
        JiraAction,
    )
    from mylsh.tools.json.tool import (
        JsonGetValueTool,
        JsonListKeysTool,
    )
    from mylsh.tools.merriam_webster.tool import (
        MerriamWebsterQueryRun,
    )
    from mylsh.tools.metaphor_search import (
        MetaphorSearchResults,
    )
    from mylsh.tools.mojeek_search.tool import (
        MojeekSearch,
    )
    from mylsh.tools.nasa.tool import (
        NasaAction,
    )
    from mylsh.tools.office365.create_draft_message import (
        O365CreateDraftMessage,
    )
    from mylsh.tools.office365.events_search import (
        O365SearchEvents,
    )
    from mylsh.tools.office365.messages_search import (
        O365SearchEmails,
    )
    from mylsh.tools.office365.send_event import (
        O365SendEvent,
    )
    from mylsh.tools.office365.send_message import (
        O365SendMessage,
    )
    from mylsh.tools.office365.utils import (
        authenticate,
    )
    from mylsh.tools.openapi.utils.api_models import (
        APIOperation,
    )
    from mylsh.tools.openapi.utils.openapi_utils import (
        OpenAPISpec,
    )
    from mylsh.tools.openweathermap.tool import (
        OpenWeatherMapQueryRun,
    )
    from mylsh.tools.playwright import (
        ClickTool,
        CurrentWebPageTool,
        ExtractHyperlinksTool,
        ExtractTextTool,
        GetElementsTool,
        NavigateBackTool,
        NavigateTool,
    )
    from mylsh.tools.plugin import (
        AIPluginTool,
    )
    from mylsh.tools.polygon.aggregates import (
        PolygonAggregates,
    )
    from mylsh.tools.polygon.financials import (
        PolygonFinancials,
    )
    from mylsh.tools.polygon.last_quote import (
        PolygonLastQuote,
    )
    from mylsh.tools.polygon.ticker_news import (
        PolygonTickerNews,
    )
    from mylsh.tools.powerbi.tool import (
        InfoPowerBITool,
        ListPowerBITool,
        QueryPowerBITool,
    )
    from mylsh.tools.pubmed.tool import (
        PubmedQueryRun,
    )
    from mylsh.tools.reddit_search.tool import (
        RedditSearchRun,
        RedditSearchSchema,
    )
    from mylsh.tools.requests.tool import (
        BaseRequestsTool,
        RequestsDeleteTool,
        RequestsGetTool,
        RequestsPatchTool,
        RequestsPostTool,
        RequestsPutTool,
    )
    from mylsh.tools.scenexplain.tool import (
        SceneXplainTool,
    )
    from mylsh.tools.searchapi.tool import (
        SearchAPIResults,
        SearchAPIRun,
    )
    from mylsh.tools.searx_search.tool import (
        SearxSearchResults,
        SearxSearchRun,
    )
    from mylsh.tools.shell.tool import (
        ShellTool,
    )
    from mylsh.tools.slack.get_channel import (
        SlackGetChannel,
    )
    from mylsh.tools.slack.get_message import (
        SlackGetMessage,
    )
    from mylsh.tools.slack.schedule_message import (
        SlackScheduleMessage,
    )
    from mylsh.tools.slack.send_message import (
        SlackSendMessage,
    )
    from mylsh.tools.sleep.tool import (
        SleepTool,
    )
    from mylsh.tools.spark_sql.tool import (
        BaseSparkSQLTool,
        InfoSparkSQLTool,
        ListSparkSQLTool,
        QueryCheckerTool,
        QuerySparkSQLTool,
    )
    from mylsh.tools.sql_database.tool import (
        BaseSQLDatabaseTool,
        InfoSQLDatabaseTool,
        ListSQLDatabaseTool,
        QuerySQLCheckerTool,
        QuerySQLDataBaseTool,
        QuerySQLDatabaseTool,
    )
    from mylsh.tools.stackexchange.tool import (
        StackExchangeTool,
    )
    from mylsh.tools.steam.tool import (
        SteamWebAPIQueryRun,
    )
    from mylsh.tools.steamship_image_generation import (
        SteamshipImageGenerationTool,
    )
    from mylsh.tools.tavily_search import (
        TavilyAnswer,
        TavilySearchResults,
    )
    from mylsh.tools.vectorstore.tool import (
        VectorStoreQATool,
        VectorStoreQAWithSourcesTool,
    )
    from mylsh.tools.wikipedia.tool import (
        WikipediaQueryRun,
    )
    from mylsh.tools.wolfram_alpha.tool import (
        WolframAlphaQueryRun,
    )
    from mylsh.tools.yahoo_finance_news import (
        YahooFinanceNewsTool,
    )
    from mylsh.tools.you.tool import (
        YouSearchTool,
    )
    from mylsh.tools.youtube.search import (
        YouTubeSearchTool,
    )
    from mylsh.tools.zapier.tool import (
        ZapierNLAListActions,
        ZapierNLARunAction,
    )
    from mylsh.tools.zenguard.tool import (
        Detector,
        ZenGuardInput,
        ZenGuardTool,
    )

__all__ = [
    "BaseTool",
    "Tool",
    "tool",
    "StructuredTool",
    "AINAppOps",
    "AINOwnerOps",
    "AINRuleOps",
    "AINTransfer",
    "AINValueOps",
    "AIPluginTool",
    "APIOperation",
    "ArxivQueryRun",
    "AskNewsSearch",
    "AzureAiServicesDocumentIntelligenceTool",
    "AzureAiServicesImageAnalysisTool",
    "AzureAiServicesSpeechToTextTool",
    "AzureAiServicesTextAnalyticsForHealthTool",
    "AzureAiServicesTextToSpeechTool",
    "AzureCogsFormRecognizerTool",
    "AzureCogsImageAnalysisTool",
    "AzureCogsSpeech2TextTool",
    "AzureCogsText2SpeechTool",
    "AzureCogsTextAnalyticsHealthTool",
    "BalanceSheets",
    "BaseGraphQLTool",
    "BaseRequestsTool",
    "BaseSQLDatabaseTool",
    "BaseSparkSQLTool",
    "BearlyInterpreterTool",
    "BingSearchResults",
    "BingSearchRun",
    "BraveSearch",
    "CashFlowStatements",
    "ClickTool",
    "CogniswitchKnowledgeRequest",
    "CogniswitchKnowledgeSourceFile",
    "CogniswitchKnowledgeSourceURL",
    "CogniswitchKnowledgeStatus",
    "ConneryAction",
    "CopyFileTool",
    "CurrentWebPageTool",
    "DeleteFileTool",
    "DataheraldTextToSQL",
    "DuckDuckGoSearchResults",
    "DuckDuckGoSearchRun",
    "E2BDataAnalysisTool",
    "EdenAiExplicitImageTool",
    "EdenAiObjectDetectionTool",
    "EdenAiParsingIDTool",
    "EdenAiParsingInvoiceTool",
    "EdenAiSpeechToTextTool",
    "EdenAiTextModerationTool",
    "EdenAiTextToSpeechTool",
    "EdenaiTool",
    "ElevenLabsText2SpeechTool",
    "ExtractHyperlinksTool",
    "ExtractTextTool",
    "FileSearchTool",
    "GetElementsTool",
    "GmailCreateDraft",
    "GmailGetMessage",
    "GmailGetThread",
    "GmailSearch",
    "GmailSendMessage",
    "GoogleBooksQueryRun",
    "GoogleCloudTextToSpeechTool",
    "GoogleSerperResults",
    "GoogleSerperRun",
    "HumanInputRun",
    "IFTTTWebhook",
    "IncomeStatements",
    "InfoPowerBITool",
    "InfoSQLDatabaseTool",
    "InfoSparkSQLTool",
    "JiraAction",
    "JinaSearch",
    "JsonGetValueTool",
    "JsonListKeysTool",
    "ListDirectoryTool",
    "ListPowerBITool",
    "ListSQLDatabaseTool",
    "ListSparkSQLTool",
    "MerriamWebsterQueryRun",
    "MetaphorSearchResults",
    "MojeekSearch",
    "MoveFileTool",
    "NasaAction",
    "NavigateBackTool",
    "NavigateTool",
    "O365CreateDraftMessage",
    "O365SearchEmails",
    "O365SearchEvents",
    "O365SendEvent",
    "O365SendMessage",
    "OpenAPISpec",
    "OpenWeatherMapQueryRun",
    "PolygonAggregates",
    "PolygonFinancials",
    "PolygonLastQuote",
    "PolygonTickerNews",
    "PubmedQueryRun",
    "QueryCheckerTool",
    "QueryPowerBITool",
    "QuerySQLCheckerTool",
    "QuerySQLDatabaseTool",
    "QuerySQLDataBaseTool",  # Legacy, kept for backwards compatibility.
    "QuerySparkSQLTool",
    "ReadFileTool",
    "RedditSearchRun",
    "RedditSearchSchema",
    "RequestsDeleteTool",
    "RequestsGetTool",
    "RequestsPatchTool",
    "RequestsPostTool",
    "RequestsPutTool",
    "SceneXplainTool",
    "SearchAPIResults",
    "SearchAPIRun",
    "SearxSearchResults",
    "SearxSearchRun",
    "ShellTool",
    "SlackGetChannel",
    "SlackGetMessage",
    "SlackScheduleMessage",
    "SlackSendMessage",
    "SleepTool",
    "StackExchangeTool",
    "StdInInquireTool",
    "SteamWebAPIQueryRun",
    "SteamshipImageGenerationTool",
    "TavilyAnswer",
    "TavilySearchResults",
    "VectorStoreQATool",
    "VectorStoreQAWithSourcesTool",
    "WikipediaQueryRun",
    "WolframAlphaQueryRun",
    "WriteFileTool",
    "YahooFinanceNewsTool",
    "YouSearchTool",
    "YouTubeSearchTool",
    "ZapierNLAListActions",
    "ZapierNLARunAction",
    "Detector",
    "ZenGuardInput",
    "ZenGuardTool",
    "authenticate",
    "format_tool_to_openai_function",
]

# Used for internal purposes
_DEPRECATED_TOOLS = {"PythonAstREPLTool", "PythonREPLTool"}

_module_lookup = {
    "AINAppOps": "mylsh.tools.ainetwork.app",
    "AINOwnerOps": "mylsh.tools.ainetwork.owner",
    "AINRuleOps": "mylsh.tools.ainetwork.rule",
    "AINTransfer": "mylsh.tools.ainetwork.transfer",
    "AINValueOps": "mylsh.tools.ainetwork.value",
    "AIPluginTool": "mylsh.tools.plugin",
    "APIOperation": "mylsh.tools.openapi.utils.api_models",
    "ArxivQueryRun": "mylsh.tools.arxiv.tool",
    "AskNewsSearch": "mylsh.tools.asknews.tool",
    "AzureAiServicesDocumentIntelligenceTool": "mylsh.tools.azure_ai_services",  # noqa: E501
    "AzureAiServicesImageAnalysisTool": "mylsh.tools.azure_ai_services",
    "AzureAiServicesSpeechToTextTool": "mylsh.tools.azure_ai_services",
    "AzureAiServicesTextToSpeechTool": "mylsh.tools.azure_ai_services",
    "AzureAiServicesTextAnalyticsForHealthTool": "mylsh.tools.azure_ai_services",  # noqa: E501
    "AzureCogsFormRecognizerTool": "mylsh.tools.azure_cognitive_services",
    "AzureCogsImageAnalysisTool": "mylsh.tools.azure_cognitive_services",
    "AzureCogsSpeech2TextTool": "mylsh.tools.azure_cognitive_services",
    "AzureCogsText2SpeechTool": "mylsh.tools.azure_cognitive_services",
    "AzureCogsTextAnalyticsHealthTool": "mylsh.tools.azure_cognitive_services",  # noqa: E501
    "BalanceSheets": "mylsh.tools.financial_datasets.balance_sheets",
    "BaseGraphQLTool": "mylsh.tools.graphql.tool",
    "BaseRequestsTool": "mylsh.tools.requests.tool",
    "BaseSQLDatabaseTool": "mylsh.tools.sql_database.tool",
    "BaseSparkSQLTool": "mylsh.tools.spark_sql.tool",
    "BaseTool": "langchain_core.tools",
    "BearlyInterpreterTool": "mylsh.tools.bearly.tool",
    "BingSearchResults": "mylsh.tools.bing_search.tool",
    "BingSearchRun": "mylsh.tools.bing_search.tool",
    "BraveSearch": "mylsh.tools.brave_search.tool",
    "CashFlowStatements": "mylsh.tools.financial_datasets.cash_flow_statements",  # noqa: E501
    "ClickTool": "mylsh.tools.playwright",
    "CogniswitchKnowledgeRequest": "mylsh.tools.cogniswitch.tool",
    "CogniswitchKnowledgeSourceFile": "mylsh.tools.cogniswitch.tool",
    "CogniswitchKnowledgeSourceURL": "mylsh.tools.cogniswitch.tool",
    "CogniswitchKnowledgeStatus": "mylsh.tools.cogniswitch.tool",
    "ConneryAction": "mylsh.tools.connery",
    "CopyFileTool": "mylsh.tools.file_management",
    "CurrentWebPageTool": "mylsh.tools.playwright",
    "DataheraldTextToSQL": "mylsh.tools.dataherald.tool",
    "DeleteFileTool": "mylsh.tools.file_management",
    "Detector": "mylsh.tools.zenguard.tool",
    "DuckDuckGoSearchResults": "mylsh.tools.ddg_search.tool",
    "DuckDuckGoSearchRun": "mylsh.tools.ddg_search.tool",
    "E2BDataAnalysisTool": "mylsh.tools.e2b_data_analysis.tool",
    "EdenAiExplicitImageTool": "mylsh.tools.edenai",
    "EdenAiObjectDetectionTool": "mylsh.tools.edenai",
    "EdenAiParsingIDTool": "mylsh.tools.edenai",
    "EdenAiParsingInvoiceTool": "mylsh.tools.edenai",
    "EdenAiSpeechToTextTool": "mylsh.tools.edenai",
    "EdenAiTextModerationTool": "mylsh.tools.edenai",
    "EdenAiTextToSpeechTool": "mylsh.tools.edenai",
    "EdenaiTool": "mylsh.tools.edenai",
    "ElevenLabsText2SpeechTool": "mylsh.tools.eleven_labs.text2speech",
    "ExtractHyperlinksTool": "mylsh.tools.playwright",
    "ExtractTextTool": "mylsh.tools.playwright",
    "FileSearchTool": "mylsh.tools.file_management",
    "GetElementsTool": "mylsh.tools.playwright",
    "GmailCreateDraft": "mylsh.tools.gmail",
    "GmailGetMessage": "mylsh.tools.gmail",
    "GmailGetThread": "mylsh.tools.gmail",
    "GmailSearch": "mylsh.tools.gmail",
    "GmailSendMessage": "mylsh.tools.gmail",
    "GoogleBooksQueryRun": "mylsh.tools.google_books",
    "GoogleCloudTextToSpeechTool": "mylsh.tools.google_cloud.texttospeech",  # noqa: E501
    "GoogleSerperResults": "mylsh.tools.google_serper.tool",
    "GoogleSerperRun": "mylsh.tools.google_serper.tool",
    "HumanInputRun": "mylsh.tools.human.tool",
    "IFTTTWebhook": "mylsh.tools.ifttt",
    "IncomeStatements": "mylsh.tools.financial_datasets.income_statements",  # noqa: E501
    "InfoPowerBITool": "mylsh.tools.powerbi.tool",
    "InfoSQLDatabaseTool": "mylsh.tools.sql_database.tool",
    "InfoSparkSQLTool": "mylsh.tools.spark_sql.tool",
    "JiraAction": "mylsh.tools.jira.tool",
    "JinaSearch": "mylsh.tools.jina_search.tool",
    "JsonGetValueTool": "mylsh.tools.json.tool",
    "JsonListKeysTool": "mylsh.tools.json.tool",
    "ListDirectoryTool": "mylsh.tools.file_management",
    "ListPowerBITool": "mylsh.tools.powerbi.tool",
    "ListSQLDatabaseTool": "mylsh.tools.sql_database.tool",
    "ListSparkSQLTool": "mylsh.tools.spark_sql.tool",
    "MerriamWebsterQueryRun": "mylsh.tools.merriam_webster.tool",
    "MetaphorSearchResults": "mylsh.tools.metaphor_search",
    "MojeekSearch": "mylsh.tools.mojeek_search.tool",
    "MoveFileTool": "mylsh.tools.file_management",
    "NasaAction": "mylsh.tools.nasa.tool",
    "NavigateBackTool": "mylsh.tools.playwright",
    "NavigateTool": "mylsh.tools.playwright",
    "O365CreateDraftMessage": "mylsh.tools.office365.create_draft_message",  # noqa: E501
    "O365SearchEmails": "mylsh.tools.office365.messages_search",
    "O365SearchEvents": "mylsh.tools.office365.events_search",
    "O365SendEvent": "mylsh.tools.office365.send_event",
    "O365SendMessage": "mylsh.tools.office365.send_message",
    "OpenAPISpec": "mylsh.tools.openapi.utils.openapi_utils",
    "OpenWeatherMapQueryRun": "mylsh.tools.openweathermap.tool",
    "PolygonAggregates": "mylsh.tools.polygon.aggregates",
    "PolygonFinancials": "mylsh.tools.polygon.financials",
    "PolygonLastQuote": "mylsh.tools.polygon.last_quote",
    "PolygonTickerNews": "mylsh.tools.polygon.ticker_news",
    "PubmedQueryRun": "mylsh.tools.pubmed.tool",
    "QueryCheckerTool": "mylsh.tools.spark_sql.tool",
    "QueryPowerBITool": "mylsh.tools.powerbi.tool",
    "QuerySQLCheckerTool": "mylsh.tools.sql_database.tool",
    "QuerySQLDatabaseTool": "mylsh.tools.sql_database.tool",
    # Legacy, kept for backwards compatibility.
    "QuerySQLDataBaseTool": "mylsh.tools.sql_database.tool",
    "QuerySparkSQLTool": "mylsh.tools.spark_sql.tool",
    "ReadFileTool": "mylsh.tools.file_management",
    "RedditSearchRun": "mylsh.tools.reddit_search.tool",
    "RedditSearchSchema": "mylsh.tools.reddit_search.tool",
    "RequestsDeleteTool": "mylsh.tools.requests.tool",
    "RequestsGetTool": "mylsh.tools.requests.tool",
    "RequestsPatchTool": "mylsh.tools.requests.tool",
    "RequestsPostTool": "mylsh.tools.requests.tool",
    "RequestsPutTool": "mylsh.tools.requests.tool",
    "SceneXplainTool": "mylsh.tools.scenexplain.tool",
    "SearchAPIResults": "mylsh.tools.searchapi.tool",
    "SearchAPIRun": "mylsh.tools.searchapi.tool",
    "SearxSearchResults": "mylsh.tools.searx_search.tool",
    "SearxSearchRun": "mylsh.tools.searx_search.tool",
    "ShellTool": "mylsh.tools.shell.tool",
    "SlackGetChannel": "mylsh.tools.slack.get_channel",
    "SlackGetMessage": "mylsh.tools.slack.get_message",
    "SlackScheduleMessage": "mylsh.tools.slack.schedule_message",
    "SlackSendMessage": "mylsh.tools.slack.send_message",
    "SleepTool": "mylsh.tools.sleep.tool",
    "StackExchangeTool": "mylsh.tools.stackexchange.tool",
    "StdInInquireTool": "mylsh.tools.interaction.tool",
    "SteamWebAPIQueryRun": "mylsh.tools.steam.tool",
    "SteamshipImageGenerationTool": "mylsh.tools.steamship_image_generation",  # noqa: E501
    "StructuredTool": "langchain_core.tools",
    "TavilyAnswer": "mylsh.tools.tavily_search",
    "TavilySearchResults": "mylsh.tools.tavily_search",
    "Tool": "langchain_core.tools",
    "VectorStoreQATool": "mylsh.tools.vectorstore.tool",
    "VectorStoreQAWithSourcesTool": "mylsh.tools.vectorstore.tool",
    "WikipediaQueryRun": "mylsh.tools.wikipedia.tool",
    "WolframAlphaQueryRun": "mylsh.tools.wolfram_alpha.tool",
    "WriteFileTool": "mylsh.tools.file_management",
    "YahooFinanceNewsTool": "mylsh.tools.yahoo_finance_news",
    "YouSearchTool": "mylsh.tools.you.tool",
    "YouTubeSearchTool": "mylsh.tools.youtube.search",
    "ZapierNLAListActions": "mylsh.tools.zapier.tool",
    "ZapierNLARunAction": "mylsh.tools.zapier.tool",
    "ZenGuardInput": "mylsh.tools.zenguard.tool",
    "ZenGuardTool": "mylsh.tools.zenguard.tool",
    "authenticate": "mylsh.tools.office365.utils",
    "format_tool_to_openai_function": "mylsh.tools.convert_to_openai",
    "tool": "langchain_core.tools",
}


def __getattr__(name: str) -> Any:
    if name in _module_lookup:
        module = importlib.import_module(_module_lookup[name])
        return getattr(module, name)
    raise AttributeError(f"module {__name__} has no attribute {name}")
