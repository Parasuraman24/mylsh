"""**Toolkits** are sets of tools that can be used to interact with
various services and APIs.
"""

import importlib
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from mylsh.agent_toolkits.ainetwork.toolkit import (
        AINetworkToolkit,
    )
    from mylsh.agent_toolkits.amadeus.toolkit import (
        AmadeusToolkit,
    )
    from mylsh.agent_toolkits.azure_ai_services import (
        AzureAiServicesToolkit,
    )
    from mylsh.agent_toolkits.azure_cognitive_services import (
        AzureCognitiveServicesToolkit,
    )
    from mylsh.agent_toolkits.cassandra_database.toolkit import (
        CassandraDatabaseToolkit,  # noqa: F401
    )
    from mylsh.agent_toolkits.cogniswitch.toolkit import (
        CogniswitchToolkit,
    )
    from mylsh.agent_toolkits.connery import (
        ConneryToolkit,
    )
    from mylsh.agent_toolkits.file_management.toolkit import (
        FileManagementToolkit,
    )
    from mylsh.agent_toolkits.gmail.toolkit import (
        GmailToolkit,
    )
    from mylsh.agent_toolkits.jira.toolkit import (
        JiraToolkit,
    )
    from mylsh.agent_toolkits.json.base import (
        create_json_agent,
    )
    from mylsh.agent_toolkits.json.toolkit import (
        JsonToolkit,
    )
    from mylsh.agent_toolkits.multion.toolkit import (
        MultionToolkit,
    )
    from mylsh.agent_toolkits.nasa.toolkit import (
        NasaToolkit,
    )
    from mylsh.agent_toolkits.nla.toolkit import (
        NLAToolkit,
    )
    from mylsh.agent_toolkits.office365.toolkit import (
        O365Toolkit,
    )
    from mylsh.agent_toolkits.openapi.base import (
        create_openapi_agent,
    )
    from mylsh.agent_toolkits.openapi.toolkit import (
        OpenAPIToolkit,
    )
    from mylsh.agent_toolkits.playwright.toolkit import (
        PlayWrightBrowserToolkit,
    )
    from mylsh.agent_toolkits.polygon.toolkit import (
        PolygonToolkit,
    )
    from mylsh.agent_toolkits.powerbi.base import (
        create_pbi_agent,
    )
    from mylsh.agent_toolkits.powerbi.chat_base import (
        create_pbi_chat_agent,
    )
    from mylsh.agent_toolkits.powerbi.toolkit import (
        PowerBIToolkit,
    )
    from mylsh.agent_toolkits.slack.toolkit import (
        SlackToolkit,
    )
    from mylsh.agent_toolkits.spark_sql.base import (
        create_spark_sql_agent,
    )
    from mylsh.agent_toolkits.spark_sql.toolkit import (
        SparkSQLToolkit,
    )
    from mylsh.agent_toolkits.sql.base import (
        create_sql_agent,
    )
    from mylsh.agent_toolkits.sql.toolkit import (
        SQLDatabaseToolkit,
    )
    from mylsh.agent_toolkits.steam.toolkit import (
        SteamToolkit,
    )
    from mylsh.agent_toolkits.zapier.toolkit import (
        ZapierToolkit,
    )

__all__ = [
    "AINetworkToolkit",
    "AmadeusToolkit",
    "AzureAiServicesToolkit",
    "AzureCognitiveServicesToolkit",
    "CogniswitchToolkit",
    "ConneryToolkit",
    "FileManagementToolkit",
    "GmailToolkit",
    "JiraToolkit",
    "JsonToolkit",
    "MultionToolkit",
    "NLAToolkit",
    "NasaToolkit",
    "O365Toolkit",
    "OpenAPIToolkit",
    "PlayWrightBrowserToolkit",
    "PolygonToolkit",
    "PowerBIToolkit",
    "SQLDatabaseToolkit",
    "SlackToolkit",
    "SparkSQLToolkit",
    "SteamToolkit",
    "ZapierToolkit",
    "create_json_agent",
    "create_openapi_agent",
    "create_pbi_agent",
    "create_pbi_chat_agent",
    "create_spark_sql_agent",
    "create_sql_agent",
]


_module_lookup = {
    "AINetworkToolkit": "mylsh.agent_toolkits.ainetwork.toolkit",
    "AmadeusToolkit": "mylsh.agent_toolkits.amadeus.toolkit",
    "AzureAiServicesToolkit": "mylsh.agent_toolkits.azure_ai_services",
    "AzureCognitiveServicesToolkit": "mylsh.agent_toolkits.azure_cognitive_services",  # noqa: E501
    "CogniswitchToolkit": "mylsh.agent_toolkits.cogniswitch.toolkit",
    "ConneryToolkit": "mylsh.agent_toolkits.connery",
    "FileManagementToolkit": "mylsh.agent_toolkits.file_management.toolkit",  # noqa: E501
    "GmailToolkit": "mylsh.agent_toolkits.gmail.toolkit",
    "JiraToolkit": "mylsh.agent_toolkits.jira.toolkit",
    "JsonToolkit": "mylsh.agent_toolkits.json.toolkit",
    "MultionToolkit": "mylsh.agent_toolkits.multion.toolkit",
    "NLAToolkit": "mylsh.agent_toolkits.nla.toolkit",
    "NasaToolkit": "mylsh.agent_toolkits.nasa.toolkit",
    "O365Toolkit": "mylsh.agent_toolkits.office365.toolkit",
    "OpenAPIToolkit": "mylsh.agent_toolkits.openapi.toolkit",
    "PlayWrightBrowserToolkit": "mylsh.agent_toolkits.playwright.toolkit",
    "PolygonToolkit": "mylsh.agent_toolkits.polygon.toolkit",
    "PowerBIToolkit": "mylsh.agent_toolkits.powerbi.toolkit",
    "SQLDatabaseToolkit": "mylsh.agent_toolkits.sql.toolkit",
    "SlackToolkit": "mylsh.agent_toolkits.slack.toolkit",
    "SparkSQLToolkit": "mylsh.agent_toolkits.spark_sql.toolkit",
    "SteamToolkit": "mylsh.agent_toolkits.steam.toolkit",
    "ZapierToolkit": "mylsh.agent_toolkits.zapier.toolkit",
    "create_json_agent": "mylsh.agent_toolkits.json.base",
    "create_openapi_agent": "mylsh.agent_toolkits.openapi.base",
    "create_pbi_agent": "mylsh.agent_toolkits.powerbi.base",
    "create_pbi_chat_agent": "mylsh.agent_toolkits.powerbi.chat_base",
    "create_spark_sql_agent": "mylsh.agent_toolkits.spark_sql.base",
    "create_sql_agent": "mylsh.agent_toolkits.sql.base",
}


def __getattr__(name: str) -> Any:
    if name in _module_lookup:
        module = importlib.import_module(_module_lookup[name])
        return getattr(module, name)
    raise AttributeError(f"module {__name__} has no attribute {name}")
