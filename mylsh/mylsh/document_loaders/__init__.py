"""**Document Loaders**  are classes to load Documents.

**Document Loaders** are usually used to load a lot of Documents in a single run.

**Class hierarchy:**

.. code-block::

    BaseLoader --> <name>Loader  # Examples: TextLoader, UnstructuredFileLoader

**Main helpers:**

.. code-block::

    Document, <name>TextSplitter
"""

import importlib
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from mylsh.document_loaders.acreom import (
        AcreomLoader,
    )
    from mylsh.document_loaders.airbyte import (
        AirbyteCDKLoader,
        AirbyteGongLoader,
        AirbyteHubspotLoader,
        AirbyteSalesforceLoader,
        AirbyteShopifyLoader,
        AirbyteStripeLoader,
        AirbyteTypeformLoader,
        AirbyteZendeskSupportLoader,
    )
    from mylsh.document_loaders.airbyte_json import (
        AirbyteJSONLoader,
    )
    from mylsh.document_loaders.airtable import (
        AirtableLoader,
    )
    from mylsh.document_loaders.apify_dataset import (
        ApifyDatasetLoader,
    )
    from mylsh.document_loaders.arcgis_loader import (
        ArcGISLoader,
    )
    from mylsh.document_loaders.arxiv import (
        ArxivLoader,
    )
    from mylsh.document_loaders.assemblyai import (
        AssemblyAIAudioLoaderById,
        AssemblyAIAudioTranscriptLoader,
    )
    from mylsh.document_loaders.astradb import (
        AstraDBLoader,
    )
    from mylsh.document_loaders.async_html import (
        AsyncHtmlLoader,
    )
    from mylsh.document_loaders.athena import (
        AthenaLoader,
    )
    from mylsh.document_loaders.azlyrics import (
        AZLyricsLoader,
    )
    from mylsh.document_loaders.azure_ai_data import (
        AzureAIDataLoader,
    )
    from mylsh.document_loaders.azure_blob_storage_container import (
        AzureBlobStorageContainerLoader,
    )
    from mylsh.document_loaders.azure_blob_storage_file import (
        AzureBlobStorageFileLoader,
    )
    from mylsh.document_loaders.bibtex import (
        BibtexLoader,
    )
    from mylsh.document_loaders.bigquery import (
        BigQueryLoader,
    )
    from mylsh.document_loaders.bilibili import (
        BiliBiliLoader,
    )
    from mylsh.document_loaders.blackboard import (
        BlackboardLoader,
    )
    from mylsh.document_loaders.blob_loaders import (
        Blob,
        BlobLoader,
        CloudBlobLoader,
        FileSystemBlobLoader,
        YoutubeAudioLoader,
    )
    from mylsh.document_loaders.blockchain import (
        BlockchainDocumentLoader,
    )
    from mylsh.document_loaders.brave_search import (
        BraveSearchLoader,
    )
    from mylsh.document_loaders.browserbase import (
        BrowserbaseLoader,
    )
    from mylsh.document_loaders.browserless import (
        BrowserlessLoader,
    )
    from mylsh.document_loaders.cassandra import (
        CassandraLoader,
    )
    from mylsh.document_loaders.chatgpt import (
        ChatGPTLoader,
    )
    from mylsh.document_loaders.chm import (
        UnstructuredCHMLoader,
    )
    from mylsh.document_loaders.chromium import (
        AsyncChromiumLoader,
    )
    from mylsh.document_loaders.college_confidential import (
        CollegeConfidentialLoader,
    )
    from mylsh.document_loaders.concurrent import (
        ConcurrentLoader,
    )
    from mylsh.document_loaders.confluence import (
        ConfluenceLoader,
    )
    from mylsh.document_loaders.conllu import (
        CoNLLULoader,
    )
    from mylsh.document_loaders.couchbase import (
        CouchbaseLoader,
    )
    from mylsh.document_loaders.csv_loader import (
        CSVLoader,
        UnstructuredCSVLoader,
    )
    from mylsh.document_loaders.cube_semantic import (
        CubeSemanticLoader,
    )
    from mylsh.document_loaders.datadog_logs import (
        DatadogLogsLoader,
    )
    from mylsh.document_loaders.dataframe import (
        DataFrameLoader,
    )
    from mylsh.document_loaders.dedoc import (
        DedocAPIFileLoader,
        DedocFileLoader,
    )
    from mylsh.document_loaders.diffbot import (
        DiffbotLoader,
    )
    from mylsh.document_loaders.directory import (
        DirectoryLoader,
    )
    from mylsh.document_loaders.discord import (
        DiscordChatLoader,
    )
    from mylsh.document_loaders.doc_intelligence import (
        AzureAIDocumentIntelligenceLoader,
    )
    from mylsh.document_loaders.docugami import (
        DocugamiLoader,
    )
    from mylsh.document_loaders.docusaurus import (
        DocusaurusLoader,
    )
    from mylsh.document_loaders.dropbox import (
        DropboxLoader,
    )
    from mylsh.document_loaders.duckdb_loader import (
        DuckDBLoader,
    )
    from mylsh.document_loaders.email import (
        OutlookMessageLoader,
        UnstructuredEmailLoader,
    )
    from mylsh.document_loaders.epub import (
        UnstructuredEPubLoader,
    )
    from mylsh.document_loaders.etherscan import (
        EtherscanLoader,
    )
    from mylsh.document_loaders.evernote import (
        EverNoteLoader,
    )
    from mylsh.document_loaders.excel import (
        UnstructuredExcelLoader,
    )
    from mylsh.document_loaders.facebook_chat import (
        FacebookChatLoader,
    )
    from mylsh.document_loaders.fauna import (
        FaunaLoader,
    )
    from mylsh.document_loaders.figma import (
        FigmaFileLoader,
    )
    from mylsh.document_loaders.firecrawl import (
        FireCrawlLoader,
    )
    from mylsh.document_loaders.gcs_directory import (
        GCSDirectoryLoader,
    )
    from mylsh.document_loaders.gcs_file import (
        GCSFileLoader,
    )
    from mylsh.document_loaders.geodataframe import (
        GeoDataFrameLoader,
    )
    from mylsh.document_loaders.git import (
        GitLoader,
    )
    from mylsh.document_loaders.gitbook import (
        GitbookLoader,
    )
    from mylsh.document_loaders.github import (
        GithubFileLoader,
        GitHubIssuesLoader,
    )
    from mylsh.document_loaders.glue_catalog import (
        GlueCatalogLoader,
    )
    from mylsh.document_loaders.google_speech_to_text import (
        GoogleSpeechToTextLoader,
    )
    from mylsh.document_loaders.googledrive import (
        GoogleDriveLoader,
    )
    from mylsh.document_loaders.gutenberg import (
        GutenbergLoader,
    )
    from mylsh.document_loaders.hn import (
        HNLoader,
    )
    from mylsh.document_loaders.html import (
        UnstructuredHTMLLoader,
    )
    from mylsh.document_loaders.html_bs import (
        BSHTMLLoader,
    )
    from mylsh.document_loaders.hugging_face_dataset import (
        HuggingFaceDatasetLoader,
    )
    from mylsh.document_loaders.hugging_face_model import (
        HuggingFaceModelLoader,
    )
    from mylsh.document_loaders.ifixit import (
        IFixitLoader,
    )
    from mylsh.document_loaders.image import (
        UnstructuredImageLoader,
    )
    from mylsh.document_loaders.image_captions import (
        ImageCaptionLoader,
    )
    from mylsh.document_loaders.imsdb import (
        IMSDbLoader,
    )
    from mylsh.document_loaders.iugu import (
        IuguLoader,
    )
    from mylsh.document_loaders.joplin import (
        JoplinLoader,
    )
    from mylsh.document_loaders.json_loader import (
        JSONLoader,
    )
    from mylsh.document_loaders.kinetica_loader import KineticaLoader
    from mylsh.document_loaders.lakefs import (
        LakeFSLoader,
    )
    from mylsh.document_loaders.larksuite import (
        LarkSuiteDocLoader,
    )
    from mylsh.document_loaders.llmsherpa import (
        LLMSherpaFileLoader,
    )
    from mylsh.document_loaders.markdown import (
        UnstructuredMarkdownLoader,
    )
    from mylsh.document_loaders.mastodon import (
        MastodonTootsLoader,
    )
    from mylsh.document_loaders.max_compute import (
        MaxComputeLoader,
    )
    from mylsh.document_loaders.mediawikidump import (
        MWDumpLoader,
    )
    from mylsh.document_loaders.merge import (
        MergedDataLoader,
    )
    from mylsh.document_loaders.mhtml import (
        MHTMLLoader,
    )
    from mylsh.document_loaders.modern_treasury import (
        ModernTreasuryLoader,
    )
    from mylsh.document_loaders.mongodb import (
        MongodbLoader,
    )
    from mylsh.document_loaders.needle import (
        NeedleLoader,
    )
    from mylsh.document_loaders.news import (
        NewsURLLoader,
    )
    from mylsh.document_loaders.notebook import (
        NotebookLoader,
    )
    from mylsh.document_loaders.notion import (
        NotionDirectoryLoader,
    )
    from mylsh.document_loaders.notiondb import (
        NotionDBLoader,
    )
    from mylsh.document_loaders.obs_directory import (
        OBSDirectoryLoader,
    )
    from mylsh.document_loaders.obs_file import (
        OBSFileLoader,
    )
    from mylsh.document_loaders.obsidian import (
        ObsidianLoader,
    )
    from mylsh.document_loaders.odt import (
        UnstructuredODTLoader,
    )
    from mylsh.document_loaders.onedrive import (
        OneDriveLoader,
    )
    from mylsh.document_loaders.onedrive_file import (
        OneDriveFileLoader,
    )
    from mylsh.document_loaders.open_city_data import (
        OpenCityDataLoader,
    )
    from mylsh.document_loaders.oracleadb_loader import (
        OracleAutonomousDatabaseLoader,
    )
    from mylsh.document_loaders.oracleai import (
        OracleDocLoader,
        OracleTextSplitter,
    )
    from mylsh.document_loaders.org_mode import (
        UnstructuredOrgModeLoader,
    )
    from mylsh.document_loaders.pdf import (
        AmazonTextractPDFLoader,
        DedocPDFLoader,
        MathpixPDFLoader,
        OnlinePDFLoader,
        PagedPDFSplitter,
        PDFMinerLoader,
        PDFMinerPDFasHTMLLoader,
        PDFPlumberLoader,
        PyMuPDFLoader,
        PyPDFDirectoryLoader,
        PyPDFium2Loader,
        PyPDFLoader,
        UnstructuredPDFLoader,
    )
    from mylsh.document_loaders.pebblo import (
        PebbloSafeLoader,
        PebbloTextLoader,
    )
    from mylsh.document_loaders.polars_dataframe import (
        PolarsDataFrameLoader,
    )
    from mylsh.document_loaders.powerpoint import (
        UnstructuredPowerPointLoader,
    )
    from mylsh.document_loaders.psychic import (
        PsychicLoader,
    )
    from mylsh.document_loaders.pubmed import (
        PubMedLoader,
    )
    from mylsh.document_loaders.pyspark_dataframe import (
        PySparkDataFrameLoader,
    )
    from mylsh.document_loaders.python import (
        PythonLoader,
    )
    from mylsh.document_loaders.readthedocs import (
        ReadTheDocsLoader,
    )
    from mylsh.document_loaders.recursive_url_loader import (
        RecursiveUrlLoader,
    )
    from mylsh.document_loaders.reddit import (
        RedditPostsLoader,
    )
    from mylsh.document_loaders.roam import (
        RoamLoader,
    )
    from mylsh.document_loaders.rocksetdb import (
        RocksetLoader,
    )
    from mylsh.document_loaders.rss import (
        RSSFeedLoader,
    )
    from mylsh.document_loaders.rst import (
        UnstructuredRSTLoader,
    )
    from mylsh.document_loaders.rtf import (
        UnstructuredRTFLoader,
    )
    from mylsh.document_loaders.s3_directory import (
        S3DirectoryLoader,
    )
    from mylsh.document_loaders.s3_file import (
        S3FileLoader,
    )
    from mylsh.document_loaders.scrapfly import (
        ScrapflyLoader,
    )
    from mylsh.document_loaders.scrapingant import (
        ScrapingAntLoader,
    )
    from mylsh.document_loaders.sharepoint import (
        SharePointLoader,
    )
    from mylsh.document_loaders.sitemap import (
        SitemapLoader,
    )
    from mylsh.document_loaders.slack_directory import (
        SlackDirectoryLoader,
    )
    from mylsh.document_loaders.snowflake_loader import (
        SnowflakeLoader,
    )
    from mylsh.document_loaders.spider import (
        SpiderLoader,
    )
    from mylsh.document_loaders.spreedly import (
        SpreedlyLoader,
    )
    from mylsh.document_loaders.sql_database import (
        SQLDatabaseLoader,
    )
    from mylsh.document_loaders.srt import (
        SRTLoader,
    )
    from mylsh.document_loaders.stripe import (
        StripeLoader,
    )
    from mylsh.document_loaders.surrealdb import (
        SurrealDBLoader,
    )
    from mylsh.document_loaders.telegram import (
        TelegramChatApiLoader,
        TelegramChatFileLoader,
        TelegramChatLoader,
    )
    from mylsh.document_loaders.tencent_cos_directory import (
        TencentCOSDirectoryLoader,
    )
    from mylsh.document_loaders.tencent_cos_file import (
        TencentCOSFileLoader,
    )
    from mylsh.document_loaders.tensorflow_datasets import (
        TensorflowDatasetLoader,
    )
    from mylsh.document_loaders.text import (
        TextLoader,
    )
    from mylsh.document_loaders.tidb import (
        TiDBLoader,
    )
    from mylsh.document_loaders.tomarkdown import (
        ToMarkdownLoader,
    )
    from mylsh.document_loaders.toml import (
        TomlLoader,
    )
    from mylsh.document_loaders.trello import (
        TrelloLoader,
    )
    from mylsh.document_loaders.tsv import (
        UnstructuredTSVLoader,
    )
    from mylsh.document_loaders.twitter import (
        TwitterTweetLoader,
    )
    from mylsh.document_loaders.unstructured import (
        UnstructuredAPIFileIOLoader,
        UnstructuredAPIFileLoader,
        UnstructuredFileIOLoader,
        UnstructuredFileLoader,
    )
    from mylsh.document_loaders.url import (
        UnstructuredURLLoader,
    )
    from mylsh.document_loaders.url_playwright import (
        PlaywrightURLLoader,
    )
    from mylsh.document_loaders.url_selenium import (
        SeleniumURLLoader,
    )
    from mylsh.document_loaders.vsdx import (
        VsdxLoader,
    )
    from mylsh.document_loaders.weather import (
        WeatherDataLoader,
    )
    from mylsh.document_loaders.web_base import (
        WebBaseLoader,
    )
    from mylsh.document_loaders.whatsapp_chat import (
        WhatsAppChatLoader,
    )
    from mylsh.document_loaders.wikipedia import (
        WikipediaLoader,
    )
    from mylsh.document_loaders.word_document import (
        Docx2txtLoader,
        UnstructuredWordDocumentLoader,
    )
    from mylsh.document_loaders.xml import (
        UnstructuredXMLLoader,
    )
    from mylsh.document_loaders.xorbits import (
        XorbitsLoader,
    )
    from mylsh.document_loaders.youtube import (
        GoogleApiClient,
        GoogleApiYoutubeLoader,
        YoutubeLoader,
    )
    from mylsh.document_loaders.yuque import (
        YuqueLoader,
    )


_module_lookup = {
    "AZLyricsLoader": "mylsh.document_loaders.azlyrics",
    "AcreomLoader": "mylsh.document_loaders.acreom",
    "AirbyteCDKLoader": "mylsh.document_loaders.airbyte",
    "AirbyteGongLoader": "mylsh.document_loaders.airbyte",
    "AirbyteHubspotLoader": "mylsh.document_loaders.airbyte",
    "AirbyteJSONLoader": "mylsh.document_loaders.airbyte_json",
    "AirbyteSalesforceLoader": "mylsh.document_loaders.airbyte",
    "AirbyteShopifyLoader": "mylsh.document_loaders.airbyte",
    "AirbyteStripeLoader": "mylsh.document_loaders.airbyte",
    "AirbyteTypeformLoader": "mylsh.document_loaders.airbyte",
    "AirbyteZendeskSupportLoader": "mylsh.document_loaders.airbyte",
    "AirtableLoader": "mylsh.document_loaders.airtable",
    "AmazonTextractPDFLoader": "mylsh.document_loaders.pdf",
    "ApifyDatasetLoader": "mylsh.document_loaders.apify_dataset",
    "ArcGISLoader": "mylsh.document_loaders.arcgis_loader",
    "ArxivLoader": "mylsh.document_loaders.arxiv",
    "AssemblyAIAudioLoaderById": "mylsh.document_loaders.assemblyai",
    "AssemblyAIAudioTranscriptLoader": "mylsh.document_loaders.assemblyai",  # noqa: E501
    "AstraDBLoader": "mylsh.document_loaders.astradb",
    "AsyncChromiumLoader": "mylsh.document_loaders.chromium",
    "AsyncHtmlLoader": "mylsh.document_loaders.async_html",
    "AthenaLoader": "mylsh.document_loaders.athena",
    "AzureAIDataLoader": "mylsh.document_loaders.azure_ai_data",
    "AzureAIDocumentIntelligenceLoader": "mylsh.document_loaders.doc_intelligence",  # noqa: E501
    "AzureBlobStorageContainerLoader": "mylsh.document_loaders.azure_blob_storage_container",  # noqa: E501
    "AzureBlobStorageFileLoader": "mylsh.document_loaders.azure_blob_storage_file",  # noqa: E501
    "BSHTMLLoader": "mylsh.document_loaders.html_bs",
    "BibtexLoader": "mylsh.document_loaders.bibtex",
    "BigQueryLoader": "mylsh.document_loaders.bigquery",
    "BiliBiliLoader": "mylsh.document_loaders.bilibili",
    "BlackboardLoader": "mylsh.document_loaders.blackboard",
    "Blob": "mylsh.document_loaders.blob_loaders",
    "BlobLoader": "mylsh.document_loaders.blob_loaders",
    "BlockchainDocumentLoader": "mylsh.document_loaders.blockchain",
    "BraveSearchLoader": "mylsh.document_loaders.brave_search",
    "BrowserbaseLoader": "mylsh.document_loaders.browserbase",
    "BrowserlessLoader": "mylsh.document_loaders.browserless",
    "CSVLoader": "mylsh.document_loaders.csv_loader",
    "CassandraLoader": "mylsh.document_loaders.cassandra",
    "ChatGPTLoader": "mylsh.document_loaders.chatgpt",
    "CloudBlobLoader": "mylsh.document_loaders.blob_loaders",
    "CoNLLULoader": "mylsh.document_loaders.conllu",
    "CollegeConfidentialLoader": "mylsh.document_loaders.college_confidential",  # noqa: E501
    "ConcurrentLoader": "mylsh.document_loaders.concurrent",
    "ConfluenceLoader": "mylsh.document_loaders.confluence",
    "CouchbaseLoader": "mylsh.document_loaders.couchbase",
    "CubeSemanticLoader": "mylsh.document_loaders.cube_semantic",
    "DataFrameLoader": "mylsh.document_loaders.dataframe",
    "DatadogLogsLoader": "mylsh.document_loaders.datadog_logs",
    "DedocAPIFileLoader": "mylsh.document_loaders.dedoc",
    "DedocFileLoader": "mylsh.document_loaders.dedoc",
    "DedocPDFLoader": "mylsh.document_loaders.pdf",
    "DiffbotLoader": "mylsh.document_loaders.diffbot",
    "DirectoryLoader": "mylsh.document_loaders.directory",
    "DiscordChatLoader": "mylsh.document_loaders.discord",
    "DocugamiLoader": "mylsh.document_loaders.docugami",
    "DocusaurusLoader": "mylsh.document_loaders.docusaurus",
    "Docx2txtLoader": "mylsh.document_loaders.word_document",
    "DropboxLoader": "mylsh.document_loaders.dropbox",
    "DuckDBLoader": "mylsh.document_loaders.duckdb_loader",
    "EtherscanLoader": "mylsh.document_loaders.etherscan",
    "EverNoteLoader": "mylsh.document_loaders.evernote",
    "FacebookChatLoader": "mylsh.document_loaders.facebook_chat",
    "FaunaLoader": "mylsh.document_loaders.fauna",
    "FigmaFileLoader": "mylsh.document_loaders.figma",
    "FireCrawlLoader": "mylsh.document_loaders.firecrawl",
    "FileSystemBlobLoader": "mylsh.document_loaders.blob_loaders",
    "GCSDirectoryLoader": "mylsh.document_loaders.gcs_directory",
    "GCSFileLoader": "mylsh.document_loaders.gcs_file",
    "GeoDataFrameLoader": "mylsh.document_loaders.geodataframe",
    "GitHubIssuesLoader": "mylsh.document_loaders.github",
    "GitLoader": "mylsh.document_loaders.git",
    "GitbookLoader": "mylsh.document_loaders.gitbook",
    "GithubFileLoader": "mylsh.document_loaders.github",
    "GlueCatalogLoader": "mylsh.document_loaders.glue_catalog",
    "GoogleApiClient": "mylsh.document_loaders.youtube",
    "GoogleApiYoutubeLoader": "mylsh.document_loaders.youtube",
    "GoogleDriveLoader": "mylsh.document_loaders.googledrive",
    "GoogleSpeechToTextLoader": "mylsh.document_loaders.google_speech_to_text",  # noqa: E501
    "GutenbergLoader": "mylsh.document_loaders.gutenberg",
    "HNLoader": "mylsh.document_loaders.hn",
    "HuggingFaceDatasetLoader": "mylsh.document_loaders.hugging_face_dataset",  # noqa: E501
    "HuggingFaceModelLoader": "mylsh.document_loaders.hugging_face_model",
    "IFixitLoader": "mylsh.document_loaders.ifixit",
    "IMSDbLoader": "mylsh.document_loaders.imsdb",
    "ImageCaptionLoader": "mylsh.document_loaders.image_captions",
    "IuguLoader": "mylsh.document_loaders.iugu",
    "JSONLoader": "mylsh.document_loaders.json_loader",
    "JoplinLoader": "mylsh.document_loaders.joplin",
    "KineticaLoader": "mylsh.document_loaders.kinetica_loader",
    "LakeFSLoader": "mylsh.document_loaders.lakefs",
    "LarkSuiteDocLoader": "mylsh.document_loaders.larksuite",
    "LLMSherpaFileLoader": "mylsh.document_loaders.llmsherpa",
    "MHTMLLoader": "mylsh.document_loaders.mhtml",
    "MWDumpLoader": "mylsh.document_loaders.mediawikidump",
    "MastodonTootsLoader": "mylsh.document_loaders.mastodon",
    "MathpixPDFLoader": "mylsh.document_loaders.pdf",
    "MaxComputeLoader": "mylsh.document_loaders.max_compute",
    "MergedDataLoader": "mylsh.document_loaders.merge",
    "ModernTreasuryLoader": "mylsh.document_loaders.modern_treasury",
    "MongodbLoader": "mylsh.document_loaders.mongodb",
    "NeedleLoader": "mylsh.document_loaders.needle",
    "NewsURLLoader": "mylsh.document_loaders.news",
    "NotebookLoader": "mylsh.document_loaders.notebook",
    "NotionDBLoader": "mylsh.document_loaders.notiondb",
    "NotionDirectoryLoader": "mylsh.document_loaders.notion",
    "OBSDirectoryLoader": "mylsh.document_loaders.obs_directory",
    "OBSFileLoader": "mylsh.document_loaders.obs_file",
    "ObsidianLoader": "mylsh.document_loaders.obsidian",
    "OneDriveFileLoader": "mylsh.document_loaders.onedrive_file",
    "OneDriveLoader": "mylsh.document_loaders.onedrive",
    "OnlinePDFLoader": "mylsh.document_loaders.pdf",
    "OpenCityDataLoader": "mylsh.document_loaders.open_city_data",
    "OracleAutonomousDatabaseLoader": "mylsh.document_loaders.oracleadb_loader",  # noqa: E501
    "OracleDocLoader": "mylsh.document_loaders.oracleai",
    "OracleTextSplitter": "mylsh.document_loaders.oracleai",
    "OutlookMessageLoader": "mylsh.document_loaders.email",
    "PDFMinerLoader": "mylsh.document_loaders.pdf",
    "PDFMinerPDFasHTMLLoader": "mylsh.document_loaders.pdf",
    "PDFPlumberLoader": "mylsh.document_loaders.pdf",
    "PagedPDFSplitter": "mylsh.document_loaders.pdf",
    "PebbloSafeLoader": "mylsh.document_loaders.pebblo",
    "PebbloTextLoader": "mylsh.document_loaders.pebblo",
    "PlaywrightURLLoader": "mylsh.document_loaders.url_playwright",
    "PolarsDataFrameLoader": "mylsh.document_loaders.polars_dataframe",
    "PsychicLoader": "mylsh.document_loaders.psychic",
    "PubMedLoader": "mylsh.document_loaders.pubmed",
    "PyMuPDFLoader": "mylsh.document_loaders.pdf",
    "PyPDFDirectoryLoader": "mylsh.document_loaders.pdf",
    "PyPDFLoader": "mylsh.document_loaders.pdf",
    "PyPDFium2Loader": "mylsh.document_loaders.pdf",
    "PySparkDataFrameLoader": "mylsh.document_loaders.pyspark_dataframe",
    "PythonLoader": "mylsh.document_loaders.python",
    "RSSFeedLoader": "mylsh.document_loaders.rss",
    "ReadTheDocsLoader": "mylsh.document_loaders.readthedocs",
    "RecursiveUrlLoader": "mylsh.document_loaders.recursive_url_loader",
    "RedditPostsLoader": "mylsh.document_loaders.reddit",
    "RoamLoader": "mylsh.document_loaders.roam",
    "RocksetLoader": "mylsh.document_loaders.rocksetdb",
    "S3DirectoryLoader": "mylsh.document_loaders.s3_directory",
    "S3FileLoader": "mylsh.document_loaders.s3_file",
    "ScrapflyLoader": "mylsh.document_loaders.scrapfly",
    "ScrapingAntLoader": "mylsh.document_loaders.scrapingant",
    "SQLDatabaseLoader": "mylsh.document_loaders.sql_database",
    "SRTLoader": "mylsh.document_loaders.srt",
    "SeleniumURLLoader": "mylsh.document_loaders.url_selenium",
    "SharePointLoader": "mylsh.document_loaders.sharepoint",
    "SitemapLoader": "mylsh.document_loaders.sitemap",
    "SlackDirectoryLoader": "mylsh.document_loaders.slack_directory",
    "SnowflakeLoader": "mylsh.document_loaders.snowflake_loader",
    "SpiderLoader": "mylsh.document_loaders.spider",
    "SpreedlyLoader": "mylsh.document_loaders.spreedly",
    "StripeLoader": "mylsh.document_loaders.stripe",
    "SurrealDBLoader": "mylsh.document_loaders.surrealdb",
    "TelegramChatApiLoader": "mylsh.document_loaders.telegram",
    "TelegramChatFileLoader": "mylsh.document_loaders.telegram",
    "TelegramChatLoader": "mylsh.document_loaders.telegram",
    "TencentCOSDirectoryLoader": "mylsh.document_loaders.tencent_cos_directory",  # noqa: E501
    "TencentCOSFileLoader": "mylsh.document_loaders.tencent_cos_file",
    "TensorflowDatasetLoader": "mylsh.document_loaders.tensorflow_datasets",  # noqa: E501
    "TextLoader": "mylsh.document_loaders.text",
    "TiDBLoader": "mylsh.document_loaders.tidb",
    "ToMarkdownLoader": "mylsh.document_loaders.tomarkdown",
    "TomlLoader": "mylsh.document_loaders.toml",
    "TrelloLoader": "mylsh.document_loaders.trello",
    "TwitterTweetLoader": "mylsh.document_loaders.twitter",
    "UnstructuredAPIFileIOLoader": "mylsh.document_loaders.unstructured",
    "UnstructuredAPIFileLoader": "mylsh.document_loaders.unstructured",
    "UnstructuredCHMLoader": "mylsh.document_loaders.chm",
    "UnstructuredCSVLoader": "mylsh.document_loaders.csv_loader",
    "UnstructuredEPubLoader": "mylsh.document_loaders.epub",
    "UnstructuredEmailLoader": "mylsh.document_loaders.email",
    "UnstructuredExcelLoader": "mylsh.document_loaders.excel",
    "UnstructuredFileIOLoader": "mylsh.document_loaders.unstructured",
    "UnstructuredFileLoader": "mylsh.document_loaders.unstructured",
    "UnstructuredHTMLLoader": "mylsh.document_loaders.html",
    "UnstructuredImageLoader": "mylsh.document_loaders.image",
    "UnstructuredMarkdownLoader": "mylsh.document_loaders.markdown",
    "UnstructuredODTLoader": "mylsh.document_loaders.odt",
    "UnstructuredOrgModeLoader": "mylsh.document_loaders.org_mode",
    "UnstructuredPDFLoader": "mylsh.document_loaders.pdf",
    "UnstructuredPowerPointLoader": "mylsh.document_loaders.powerpoint",
    "UnstructuredRSTLoader": "mylsh.document_loaders.rst",
    "UnstructuredRTFLoader": "mylsh.document_loaders.rtf",
    "UnstructuredTSVLoader": "mylsh.document_loaders.tsv",
    "UnstructuredURLLoader": "mylsh.document_loaders.url",
    "UnstructuredWordDocumentLoader": "mylsh.document_loaders.word_document",  # noqa: E501
    "UnstructuredXMLLoader": "mylsh.document_loaders.xml",
    "VsdxLoader": "mylsh.document_loaders.vsdx",
    "WeatherDataLoader": "mylsh.document_loaders.weather",
    "WebBaseLoader": "mylsh.document_loaders.web_base",
    "WhatsAppChatLoader": "mylsh.document_loaders.whatsapp_chat",
    "WikipediaLoader": "mylsh.document_loaders.wikipedia",
    "XorbitsLoader": "mylsh.document_loaders.xorbits",
    "YoutubeAudioLoader": "mylsh.document_loaders.blob_loaders",
    "YoutubeLoader": "mylsh.document_loaders.youtube",
    "YuqueLoader": "mylsh.document_loaders.yuque",
}


def __getattr__(name: str) -> Any:
    if name in _module_lookup:
        module = importlib.import_module(_module_lookup[name])
        return getattr(module, name)
    raise AttributeError(f"module {__name__} has no attribute {name}")


__all__ = [
    "AZLyricsLoader",
    "AcreomLoader",
    "AirbyteCDKLoader",
    "AirbyteGongLoader",
    "AirbyteHubspotLoader",
    "AirbyteJSONLoader",
    "AirbyteSalesforceLoader",
    "AirbyteShopifyLoader",
    "AirbyteStripeLoader",
    "AirbyteTypeformLoader",
    "AirbyteZendeskSupportLoader",
    "AirtableLoader",
    "AmazonTextractPDFLoader",
    "ApifyDatasetLoader",
    "ArcGISLoader",
    "ArxivLoader",
    "AssemblyAIAudioLoaderById",
    "AssemblyAIAudioTranscriptLoader",
    "AstraDBLoader",
    "AsyncChromiumLoader",
    "AsyncHtmlLoader",
    "AthenaLoader",
    "AzureAIDataLoader",
    "AzureAIDocumentIntelligenceLoader",
    "AzureBlobStorageContainerLoader",
    "AzureBlobStorageFileLoader",
    "BSHTMLLoader",
    "BibtexLoader",
    "BigQueryLoader",
    "BiliBiliLoader",
    "BlackboardLoader",
    "Blob",
    "BlobLoader",
    "BlockchainDocumentLoader",
    "BraveSearchLoader",
    "BrowserbaseLoader",
    "BrowserlessLoader",
    "CSVLoader",
    "CassandraLoader",
    "ChatGPTLoader",
    "CloudBlobLoader",
    "CoNLLULoader",
    "CollegeConfidentialLoader",
    "ConcurrentLoader",
    "ConfluenceLoader",
    "CouchbaseLoader",
    "CubeSemanticLoader",
    "DataFrameLoader",
    "DatadogLogsLoader",
    "DedocAPIFileLoader",
    "DedocFileLoader",
    "DedocPDFLoader",
    "DiffbotLoader",
    "DirectoryLoader",
    "DiscordChatLoader",
    "DocugamiLoader",
    "DocusaurusLoader",
    "Docx2txtLoader",
    "DropboxLoader",
    "DuckDBLoader",
    "EtherscanLoader",
    "EverNoteLoader",
    "FacebookChatLoader",
    "FaunaLoader",
    "FigmaFileLoader",
    "FireCrawlLoader",
    "FileSystemBlobLoader",
    "GCSDirectoryLoader",
    "GlueCatalogLoader",
    "GCSFileLoader",
    "GeoDataFrameLoader",
    "GitHubIssuesLoader",
    "GitLoader",
    "GitbookLoader",
    "GithubFileLoader",
    "GoogleApiClient",
    "GoogleApiYoutubeLoader",
    "GoogleDriveLoader",
    "GoogleSpeechToTextLoader",
    "GutenbergLoader",
    "HNLoader",
    "HuggingFaceDatasetLoader",
    "HuggingFaceModelLoader",
    "IFixitLoader",
    "ImageCaptionLoader",
    "IMSDbLoader",
    "IuguLoader",
    "JoplinLoader",
    "JSONLoader",
    "KineticaLoader",
    "LakeFSLoader",
    "LarkSuiteDocLoader",
    "LLMSherpaFileLoader",
    "MastodonTootsLoader",
    "MHTMLLoader",
    "MWDumpLoader",
    "MathpixPDFLoader",
    "MaxComputeLoader",
    "MergedDataLoader",
    "ModernTreasuryLoader",
    "MongodbLoader",
    "NeedleLoader",
    "NewsURLLoader",
    "NotebookLoader",
    "NotionDBLoader",
    "NotionDirectoryLoader",
    "OBSDirectoryLoader",
    "OBSFileLoader",
    "ObsidianLoader",
    "OneDriveFileLoader",
    "OneDriveLoader",
    "OnlinePDFLoader",
    "OpenCityDataLoader",
    "OracleAutonomousDatabaseLoader",
    "OracleDocLoader",
    "OracleTextSplitter",
    "OutlookMessageLoader",
    "PDFMinerLoader",
    "PDFMinerPDFasHTMLLoader",
    "PDFPlumberLoader",
    "PagedPDFSplitter",
    "PebbloSafeLoader",
    "PebbloTextLoader",
    "PlaywrightURLLoader",
    "PolarsDataFrameLoader",
    "PsychicLoader",
    "PubMedLoader",
    "PyMuPDFLoader",
    "PyPDFDirectoryLoader",
    "PyPDFLoader",
    "PyPDFium2Loader",
    "PySparkDataFrameLoader",
    "PythonLoader",
    "RSSFeedLoader",
    "ReadTheDocsLoader",
    "RecursiveUrlLoader",
    "RedditPostsLoader",
    "RoamLoader",
    "RocksetLoader",
    "S3DirectoryLoader",
    "S3FileLoader",
    "ScrapflyLoader",
    "ScrapingAntLoader",
    "SQLDatabaseLoader",
    "SRTLoader",
    "SeleniumURLLoader",
    "SharePointLoader",
    "SitemapLoader",
    "SlackDirectoryLoader",
    "SnowflakeLoader",
    "SpiderLoader",
    "SpreedlyLoader",
    "StripeLoader",
    "SurrealDBLoader",
    "TelegramChatApiLoader",
    "TelegramChatFileLoader",
    "TelegramChatLoader",
    "TencentCOSDirectoryLoader",
    "TencentCOSFileLoader",
    "TensorflowDatasetLoader",
    "TextLoader",
    "TiDBLoader",
    "ToMarkdownLoader",
    "TomlLoader",
    "TrelloLoader",
    "TwitterTweetLoader",
    "UnstructuredAPIFileIOLoader",
    "UnstructuredAPIFileLoader",
    "UnstructuredCHMLoader",
    "UnstructuredCSVLoader",
    "UnstructuredEPubLoader",
    "UnstructuredEmailLoader",
    "UnstructuredExcelLoader",
    "UnstructuredFileIOLoader",
    "UnstructuredFileLoader",
    "UnstructuredHTMLLoader",
    "UnstructuredImageLoader",
    "UnstructuredMarkdownLoader",
    "UnstructuredODTLoader",
    "UnstructuredOrgModeLoader",
    "UnstructuredPDFLoader",
    "UnstructuredPowerPointLoader",
    "UnstructuredRSTLoader",
    "UnstructuredRTFLoader",
    "UnstructuredTSVLoader",
    "UnstructuredURLLoader",
    "UnstructuredWordDocumentLoader",
    "UnstructuredXMLLoader",
    "VsdxLoader",
    "WeatherDataLoader",
    "WebBaseLoader",
    "WhatsAppChatLoader",
    "WikipediaLoader",
    "XorbitsLoader",
    "YoutubeAudioLoader",
    "YoutubeLoader",
    "YuqueLoader",
]
