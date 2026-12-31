"""**Utilities** are the integrations with third-party systems and packages.

Other LangChain classes use **Utilities** to interact with third-party systems and
packages.
"""

import importlib
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from mylsh.utilities.alpha_vantage import (
        AlphaVantageAPIWrapper,
    )
    from mylsh.utilities.apify import (
        ApifyWrapper,
    )
    from mylsh.utilities.arcee import (
        ArceeWrapper,
    )
    from mylsh.utilities.arxiv import (
        ArxivAPIWrapper,
    )
    from mylsh.utilities.asknews import (
        AskNewsAPIWrapper,
    )
    from mylsh.utilities.awslambda import (
        LambdaWrapper,
    )
    from mylsh.utilities.bibtex import (
        BibtexparserWrapper,
    )
    from mylsh.utilities.bing_search import (
        BingSearchAPIWrapper,
    )
    from mylsh.utilities.brave_search import (
        BraveSearchWrapper,
    )
    from mylsh.utilities.dataherald import DataheraldAPIWrapper
    from mylsh.utilities.dria_index import (
        DriaAPIWrapper,
    )
    from mylsh.utilities.duckduckgo_search import (
        DuckDuckGoSearchAPIWrapper,
    )
    from mylsh.utilities.golden_query import (
        GoldenQueryAPIWrapper,
    )
    from mylsh.utilities.google_books import (
        GoogleBooksAPIWrapper,
    )
    from mylsh.utilities.google_finance import (
        GoogleFinanceAPIWrapper,
    )
    from mylsh.utilities.google_jobs import (
        GoogleJobsAPIWrapper,
    )
    from mylsh.utilities.google_lens import (
        GoogleLensAPIWrapper,
    )
    from mylsh.utilities.google_scholar import (
        GoogleScholarAPIWrapper,
    )
    from mylsh.utilities.google_serper import (
        GoogleSerperAPIWrapper,
    )
    from mylsh.utilities.google_trends import (
        GoogleTrendsAPIWrapper,
    )
    from mylsh.utilities.graphql import (
        GraphQLAPIWrapper,
    )
    from mylsh.utilities.infobip import (
        InfobipAPIWrapper,
    )
    from mylsh.utilities.jira import (
        JiraAPIWrapper,
    )
    from mylsh.utilities.max_compute import (
        MaxComputeAPIWrapper,
    )
    from mylsh.utilities.merriam_webster import (
        MerriamWebsterAPIWrapper,
    )
    from mylsh.utilities.metaphor_search import (
        MetaphorSearchAPIWrapper,
    )
    from mylsh.utilities.mojeek_search import (
        MojeekSearchAPIWrapper,
    )
    from mylsh.utilities.nasa import (
        NasaAPIWrapper,
    )
    from mylsh.utilities.nvidia_riva import (
        AudioStream,
        NVIDIARivaASR,
        NVIDIARivaStream,
        NVIDIARivaTTS,
        RivaASR,
        RivaTTS,
    )
    from mylsh.utilities.openweathermap import (
        OpenWeatherMapAPIWrapper,
    )
    from mylsh.utilities.outline import (
        OutlineAPIWrapper,
    )
    from mylsh.utilities.passio_nutrition_ai import (
        NutritionAIAPI,
    )
    from mylsh.utilities.portkey import (
        Portkey,
    )
    from mylsh.utilities.powerbi import (
        PowerBIDataset,
    )
    from mylsh.utilities.pubmed import (
        PubMedAPIWrapper,
    )
    from mylsh.utilities.rememberizer import RememberizerAPIWrapper
    from mylsh.utilities.requests import (
        Requests,
        RequestsWrapper,
        TextRequestsWrapper,
    )
    from mylsh.utilities.scenexplain import (
        SceneXplainAPIWrapper,
    )
    from mylsh.utilities.searchapi import (
        SearchApiAPIWrapper,
    )
    from mylsh.utilities.searx_search import (
        SearxSearchWrapper,
    )
    from mylsh.utilities.serpapi import (
        SerpAPIWrapper,
    )
    from mylsh.utilities.spark_sql import (
        SparkSQL,
    )
    from mylsh.utilities.sql_database import (
        SQLDatabase,
    )
    from mylsh.utilities.stackexchange import (
        StackExchangeAPIWrapper,
    )
    from mylsh.utilities.steam import (
        SteamWebAPIWrapper,
    )
    from mylsh.utilities.tensorflow_datasets import (
        TensorflowDatasets,
    )
    from mylsh.utilities.twilio import (
        TwilioAPIWrapper,
    )
    from mylsh.utilities.wikipedia import (
        WikipediaAPIWrapper,
    )
    from mylsh.utilities.wolfram_alpha import (
        WolframAlphaAPIWrapper,
    )
    from mylsh.utilities.you import (
        YouSearchAPIWrapper,
    )
    from mylsh.utilities.zapier import (
        ZapierNLAWrapper,
    )

__all__ = [
    "AlphaVantageAPIWrapper",
    "ApifyWrapper",
    "ArceeWrapper",
    "ArxivAPIWrapper",
    "AskNewsAPIWrapper",
    "AudioStream",
    "BibtexparserWrapper",
    "BingSearchAPIWrapper",
    "BraveSearchWrapper",
    "DataheraldAPIWrapper",
    "DriaAPIWrapper",
    "DuckDuckGoSearchAPIWrapper",
    "GoldenQueryAPIWrapper",
    "GoogleBooksAPIWrapper",
    "GoogleFinanceAPIWrapper",
    "GoogleJobsAPIWrapper",
    "GoogleLensAPIWrapper",
    "GoogleScholarAPIWrapper",
    "GoogleSerperAPIWrapper",
    "GoogleTrendsAPIWrapper",
    "GraphQLAPIWrapper",
    "InfobipAPIWrapper",
    "JiraAPIWrapper",
    "LambdaWrapper",
    "MaxComputeAPIWrapper",
    "MerriamWebsterAPIWrapper",
    "MetaphorSearchAPIWrapper",
    "MojeekSearchAPIWrapper",
    "NVIDIARivaASR",
    "NVIDIARivaStream",
    "NVIDIARivaTTS",
    "NasaAPIWrapper",
    "NutritionAIAPI",
    "OpenWeatherMapAPIWrapper",
    "OutlineAPIWrapper",
    "Portkey",
    "PowerBIDataset",
    "PubMedAPIWrapper",
    "RememberizerAPIWrapper",
    "Requests",
    "RequestsWrapper",
    "RivaASR",
    "RivaTTS",
    "SceneXplainAPIWrapper",
    "SearchApiAPIWrapper",
    "SQLDatabase",
    "SearxSearchWrapper",
    "SerpAPIWrapper",
    "SparkSQL",
    "StackExchangeAPIWrapper",
    "SteamWebAPIWrapper",
    "TensorflowDatasets",
    "TextRequestsWrapper",
    "TwilioAPIWrapper",
    "WikipediaAPIWrapper",
    "WolframAlphaAPIWrapper",
    "YouSearchAPIWrapper",
    "ZapierNLAWrapper",
]

_module_lookup = {
    "AlphaVantageAPIWrapper": "mylsh.utilities.alpha_vantage",
    "ApifyWrapper": "mylsh.utilities.apify",
    "ArceeWrapper": "mylsh.utilities.arcee",
    "ArxivAPIWrapper": "mylsh.utilities.arxiv",
    "AskNewsAPIWrapper": "mylsh.utilities.asknews",
    "AudioStream": "mylsh.utilities.nvidia_riva",
    "BibtexparserWrapper": "mylsh.utilities.bibtex",
    "BingSearchAPIWrapper": "mylsh.utilities.bing_search",
    "BraveSearchWrapper": "mylsh.utilities.brave_search",
    "DataheraldAPIWrapper": "mylsh.utilities.dataherald",
    "DriaAPIWrapper": "mylsh.utilities.dria_index",
    "DuckDuckGoSearchAPIWrapper": "mylsh.utilities.duckduckgo_search",
    "GoldenQueryAPIWrapper": "mylsh.utilities.golden_query",
    "GoogleBooksAPIWrapper": "mylsh.utilities.google_books",
    "GoogleFinanceAPIWrapper": "mylsh.utilities.google_finance",
    "GoogleJobsAPIWrapper": "mylsh.utilities.google_jobs",
    "GoogleLensAPIWrapper": "mylsh.utilities.google_lens",
    "GoogleScholarAPIWrapper": "mylsh.utilities.google_scholar",
    "GoogleSerperAPIWrapper": "mylsh.utilities.google_serper",
    "GoogleTrendsAPIWrapper": "mylsh.utilities.google_trends",
    "GraphQLAPIWrapper": "mylsh.utilities.graphql",
    "InfobipAPIWrapper": "mylsh.utilities.infobip",
    "JiraAPIWrapper": "mylsh.utilities.jira",
    "LambdaWrapper": "mylsh.utilities.awslambda",
    "MaxComputeAPIWrapper": "mylsh.utilities.max_compute",
    "MerriamWebsterAPIWrapper": "mylsh.utilities.merriam_webster",
    "MetaphorSearchAPIWrapper": "mylsh.utilities.metaphor_search",
    "MojeekSearchAPIWrapper": "mylsh.utilities.mojeek_search",
    "NVIDIARivaASR": "mylsh.utilities.nvidia_riva",
    "NVIDIARivaStream": "mylsh.utilities.nvidia_riva",
    "NVIDIARivaTTS": "mylsh.utilities.nvidia_riva",
    "NasaAPIWrapper": "mylsh.utilities.nasa",
    "NutritionAIAPI": "mylsh.utilities.passio_nutrition_ai",
    "OpenWeatherMapAPIWrapper": "mylsh.utilities.openweathermap",
    "OutlineAPIWrapper": "mylsh.utilities.outline",
    "Portkey": "mylsh.utilities.portkey",
    "PowerBIDataset": "mylsh.utilities.powerbi",
    "PubMedAPIWrapper": "mylsh.utilities.pubmed",
    "RememberizerAPIWrapper": "mylsh.utilities.rememberizer",
    "Requests": "mylsh.utilities.requests",
    "RequestsWrapper": "mylsh.utilities.requests",
    "RivaASR": "mylsh.utilities.nvidia_riva",
    "RivaTTS": "mylsh.utilities.nvidia_riva",
    "SQLDatabase": "mylsh.utilities.sql_database",
    "SceneXplainAPIWrapper": "mylsh.utilities.scenexplain",
    "SearchApiAPIWrapper": "mylsh.utilities.searchapi",
    "SearxSearchWrapper": "mylsh.utilities.searx_search",
    "SerpAPIWrapper": "mylsh.utilities.serpapi",
    "SparkSQL": "mylsh.utilities.spark_sql",
    "StackExchangeAPIWrapper": "mylsh.utilities.stackexchange",
    "SteamWebAPIWrapper": "mylsh.utilities.steam",
    "TensorflowDatasets": "mylsh.utilities.tensorflow_datasets",
    "TextRequestsWrapper": "mylsh.utilities.requests",
    "TwilioAPIWrapper": "mylsh.utilities.twilio",
    "WikipediaAPIWrapper": "mylsh.utilities.wikipedia",
    "WolframAlphaAPIWrapper": "mylsh.utilities.wolfram_alpha",
    "YouSearchAPIWrapper": "mylsh.utilities.you",
    "ZapierNLAWrapper": "mylsh.utilities.zapier",
}

REMOVED = {
    "PythonREPL": (
        "PythonREPL has been deprecated from mylsh "
        "due to being flagged by security scanners. See: "
        "https://github.com/langchain-ai/langchain/issues/14345 "
        "If you need to use it, please use the version "
        "from langchain_experimental. "
        "from langchain_experimental.utilities.python import PythonREPL."
    )
}


def __getattr__(name: str) -> Any:
    if name in REMOVED:
        raise AssertionError(REMOVED[name])
    if name in _module_lookup:
        module = importlib.import_module(_module_lookup[name])
        return getattr(module, name)
    raise AttributeError(f"module {__name__} has no attribute {name}")
