"""**Embedding models**  are wrappers around embedding models
from different APIs and services.

**Embedding models** can be LLMs or not.

**Class hierarchy:**

.. code-block::

    Embeddings --> <name>Embeddings  # Examples: OpenAIEmbeddings, HuggingFaceEmbeddings
"""

import importlib
import logging
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from mylsh.embeddings.aleph_alpha import (
        AlephAlphaAsymmetricSemanticEmbedding,
        AlephAlphaSymmetricSemanticEmbedding,
    )
    from mylsh.embeddings.anyscale import (
        AnyscaleEmbeddings,
    )
    from mylsh.embeddings.ascend import (
        AscendEmbeddings,
    )
    from mylsh.embeddings.awa import (
        AwaEmbeddings,
    )
    from mylsh.embeddings.azure_openai import (
        AzureOpenAIEmbeddings,
    )
    from mylsh.embeddings.baichuan import (
        BaichuanTextEmbeddings,
    )
    from mylsh.embeddings.baidu_qianfan_endpoint import (
        QianfanEmbeddingsEndpoint,
    )
    from mylsh.embeddings.bedrock import (
        BedrockEmbeddings,
    )
    from mylsh.embeddings.bookend import (
        BookendEmbeddings,
    )
    from mylsh.embeddings.clarifai import (
        ClarifaiEmbeddings,
    )
    from mylsh.embeddings.clova import (
        ClovaEmbeddings,
    )
    from mylsh.embeddings.cohere import (
        CohereEmbeddings,
    )
    from mylsh.embeddings.dashscope import (
        DashScopeEmbeddings,
    )
    from mylsh.embeddings.databricks import (
        DatabricksEmbeddings,
    )
    from mylsh.embeddings.deepinfra import (
        DeepInfraEmbeddings,
    )
    from mylsh.embeddings.edenai import (
        EdenAiEmbeddings,
    )
    from mylsh.embeddings.elasticsearch import (
        ElasticsearchEmbeddings,
    )
    from mylsh.embeddings.embaas import (
        EmbaasEmbeddings,
    )
    from mylsh.embeddings.ernie import (
        ErnieEmbeddings,
    )
    from mylsh.embeddings.fake import (
        DeterministicFakeEmbedding,
        FakeEmbeddings,
    )
    from mylsh.embeddings.fastembed import (
        FastEmbedEmbeddings,
    )
    from mylsh.embeddings.gigachat import (
        GigaChatEmbeddings,
    )
    from mylsh.embeddings.google_palm import (
        GooglePalmEmbeddings,
    )
    from mylsh.embeddings.gpt4all import (
        GPT4AllEmbeddings,
    )
    from mylsh.embeddings.gradient_ai import (
        GradientEmbeddings,
    )
    from mylsh.embeddings.huggingface import (
        HuggingFaceBgeEmbeddings,
        HuggingFaceEmbeddings,
        HuggingFaceInferenceAPIEmbeddings,
        HuggingFaceInstructEmbeddings,
    )
    from mylsh.embeddings.huggingface_hub import (
        HuggingFaceHubEmbeddings,
    )
    from mylsh.embeddings.hunyuan import (
        HunyuanEmbeddings,
    )
    from mylsh.embeddings.infinity import (
        InfinityEmbeddings,
    )
    from mylsh.embeddings.infinity_local import (
        InfinityEmbeddingsLocal,
    )
    from mylsh.embeddings.ipex_llm import IpexLLMBgeEmbeddings
    from mylsh.embeddings.itrex import (
        QuantizedBgeEmbeddings,
    )
    from mylsh.embeddings.javelin_ai_gateway import (
        JavelinAIGatewayEmbeddings,
    )
    from mylsh.embeddings.jina import (
        JinaEmbeddings,
    )
    from mylsh.embeddings.johnsnowlabs import (
        JohnSnowLabsEmbeddings,
    )
    from mylsh.embeddings.laser import (
        LaserEmbeddings,
    )
    from mylsh.embeddings.llamacpp import (
        LlamaCppEmbeddings,
    )
    from mylsh.embeddings.llamafile import (
        LlamafileEmbeddings,
    )
    from mylsh.embeddings.llm_rails import (
        LLMRailsEmbeddings,
    )
    from mylsh.embeddings.localai import (
        LocalAIEmbeddings,
    )
    from mylsh.embeddings.minimax import (
        MiniMaxEmbeddings,
    )
    from mylsh.embeddings.mlflow import (
        MlflowCohereEmbeddings,
        MlflowEmbeddings,
    )
    from mylsh.embeddings.mlflow_gateway import (
        MlflowAIGatewayEmbeddings,
    )
    from mylsh.embeddings.model2vec import (
        Model2vecEmbeddings,
    )
    from mylsh.embeddings.modelscope_hub import (
        ModelScopeEmbeddings,
    )
    from mylsh.embeddings.mosaicml import (
        MosaicMLInstructorEmbeddings,
    )
    from mylsh.embeddings.naver import (
        ClovaXEmbeddings,
    )
    from mylsh.embeddings.nemo import (
        NeMoEmbeddings,
    )
    from mylsh.embeddings.nlpcloud import (
        NLPCloudEmbeddings,
    )
    from mylsh.embeddings.oci_generative_ai import (
        OCIGenAIEmbeddings,
    )
    from mylsh.embeddings.octoai_embeddings import (
        OctoAIEmbeddings,
    )
    from mylsh.embeddings.ollama import (
        OllamaEmbeddings,
    )
    from mylsh.embeddings.openai import (
        OpenAIEmbeddings,
    )
    from mylsh.embeddings.openvino import (
        OpenVINOBgeEmbeddings,
        OpenVINOEmbeddings,
    )
    from mylsh.embeddings.optimum_intel import (
        QuantizedBiEncoderEmbeddings,
    )
    from mylsh.embeddings.oracleai import (
        OracleEmbeddings,
    )
    from mylsh.embeddings.ovhcloud import (
        OVHCloudEmbeddings,
    )
    from mylsh.embeddings.premai import (
        PremAIEmbeddings,
    )
    from mylsh.embeddings.sagemaker_endpoint import (
        SagemakerEndpointEmbeddings,
    )
    from mylsh.embeddings.sambanova import (
        SambaStudioEmbeddings,
    )
    from mylsh.embeddings.self_hosted import (
        SelfHostedEmbeddings,
    )
    from mylsh.embeddings.self_hosted_hugging_face import (
        SelfHostedHuggingFaceEmbeddings,
        SelfHostedHuggingFaceInstructEmbeddings,
    )
    from mylsh.embeddings.sentence_transformer import (
        SentenceTransformerEmbeddings,
    )
    from mylsh.embeddings.solar import (
        SolarEmbeddings,
    )
    from mylsh.embeddings.spacy_embeddings import (
        SpacyEmbeddings,
    )
    from mylsh.embeddings.sparkllm import (
        SparkLLMTextEmbeddings,
    )
    from mylsh.embeddings.tensorflow_hub import (
        TensorflowHubEmbeddings,
    )
    from mylsh.embeddings.textembed import (
        TextEmbedEmbeddings,
    )
    from mylsh.embeddings.titan_takeoff import (
        TitanTakeoffEmbed,
    )
    from mylsh.embeddings.vertexai import (
        VertexAIEmbeddings,
    )
    from mylsh.embeddings.volcengine import (
        VolcanoEmbeddings,
    )
    from mylsh.embeddings.voyageai import (
        VoyageEmbeddings,
    )
    from mylsh.embeddings.xinference import (
        XinferenceEmbeddings,
    )
    from mylsh.embeddings.yandex import (
        YandexGPTEmbeddings,
    )
    from mylsh.embeddings.zhipuai import (
        ZhipuAIEmbeddings,
    )

__all__ = [
    "AlephAlphaAsymmetricSemanticEmbedding",
    "AlephAlphaSymmetricSemanticEmbedding",
    "AnyscaleEmbeddings",
    "AscendEmbeddings",
    "AwaEmbeddings",
    "AzureOpenAIEmbeddings",
    "BaichuanTextEmbeddings",
    "BedrockEmbeddings",
    "BookendEmbeddings",
    "ClarifaiEmbeddings",
    "ClovaEmbeddings",
    "ClovaXEmbeddings",
    "CohereEmbeddings",
    "DashScopeEmbeddings",
    "DatabricksEmbeddings",
    "DeepInfraEmbeddings",
    "DeterministicFakeEmbedding",
    "EdenAiEmbeddings",
    "ElasticsearchEmbeddings",
    "EmbaasEmbeddings",
    "ErnieEmbeddings",
    "FakeEmbeddings",
    "FastEmbedEmbeddings",
    "GPT4AllEmbeddings",
    "GigaChatEmbeddings",
    "GooglePalmEmbeddings",
    "GradientEmbeddings",
    "HuggingFaceBgeEmbeddings",
    "HuggingFaceEmbeddings",
    "HuggingFaceHubEmbeddings",
    "HuggingFaceInferenceAPIEmbeddings",
    "HuggingFaceInstructEmbeddings",
    "InfinityEmbeddings",
    "InfinityEmbeddingsLocal",
    "IpexLLMBgeEmbeddings",
    "JavelinAIGatewayEmbeddings",
    "JinaEmbeddings",
    "JohnSnowLabsEmbeddings",
    "LLMRailsEmbeddings",
    "LaserEmbeddings",
    "LlamaCppEmbeddings",
    "LlamafileEmbeddings",
    "LocalAIEmbeddings",
    "MiniMaxEmbeddings",
    "MlflowAIGatewayEmbeddings",
    "MlflowCohereEmbeddings",
    "MlflowEmbeddings",
    "Model2vecEmbeddings",
    "ModelScopeEmbeddings",
    "MosaicMLInstructorEmbeddings",
    "NLPCloudEmbeddings",
    "NeMoEmbeddings",
    "OCIGenAIEmbeddings",
    "OctoAIEmbeddings",
    "OllamaEmbeddings",
    "OpenAIEmbeddings",
    "OpenVINOBgeEmbeddings",
    "OpenVINOEmbeddings",
    "OracleEmbeddings",
    "OVHCloudEmbeddings",
    "PremAIEmbeddings",
    "QianfanEmbeddingsEndpoint",
    "QuantizedBgeEmbeddings",
    "QuantizedBiEncoderEmbeddings",
    "SagemakerEndpointEmbeddings",
    "SambaStudioEmbeddings",
    "SelfHostedEmbeddings",
    "SelfHostedHuggingFaceEmbeddings",
    "SelfHostedHuggingFaceInstructEmbeddings",
    "SentenceTransformerEmbeddings",
    "SolarEmbeddings",
    "SpacyEmbeddings",
    "SparkLLMTextEmbeddings",
    "TensorflowHubEmbeddings",
    "TextEmbedEmbeddings",
    "TitanTakeoffEmbed",
    "VertexAIEmbeddings",
    "VolcanoEmbeddings",
    "VoyageEmbeddings",
    "XinferenceEmbeddings",
    "YandexGPTEmbeddings",
    "ZhipuAIEmbeddings",
    "HunyuanEmbeddings",
]

_module_lookup = {
    "AlephAlphaAsymmetricSemanticEmbedding": "mylsh.embeddings.aleph_alpha",  # noqa: E501
    "AlephAlphaSymmetricSemanticEmbedding": "mylsh.embeddings.aleph_alpha",  # noqa: E501
    "AnyscaleEmbeddings": "mylsh.embeddings.anyscale",
    "AwaEmbeddings": "mylsh.embeddings.awa",
    "AzureOpenAIEmbeddings": "mylsh.embeddings.azure_openai",
    "BaichuanTextEmbeddings": "mylsh.embeddings.baichuan",
    "BedrockEmbeddings": "mylsh.embeddings.bedrock",
    "BookendEmbeddings": "mylsh.embeddings.bookend",
    "ClarifaiEmbeddings": "mylsh.embeddings.clarifai",
    "ClovaEmbeddings": "mylsh.embeddings.clova",
    "ClovaXEmbeddings": "mylsh.embeddings.naver",
    "CohereEmbeddings": "mylsh.embeddings.cohere",
    "DashScopeEmbeddings": "mylsh.embeddings.dashscope",
    "DatabricksEmbeddings": "mylsh.embeddings.databricks",
    "DeepInfraEmbeddings": "mylsh.embeddings.deepinfra",
    "DeterministicFakeEmbedding": "mylsh.embeddings.fake",
    "EdenAiEmbeddings": "mylsh.embeddings.edenai",
    "ElasticsearchEmbeddings": "mylsh.embeddings.elasticsearch",
    "EmbaasEmbeddings": "mylsh.embeddings.embaas",
    "ErnieEmbeddings": "mylsh.embeddings.ernie",
    "FakeEmbeddings": "mylsh.embeddings.fake",
    "FastEmbedEmbeddings": "mylsh.embeddings.fastembed",
    "GPT4AllEmbeddings": "mylsh.embeddings.gpt4all",
    "GooglePalmEmbeddings": "mylsh.embeddings.google_palm",
    "GradientEmbeddings": "mylsh.embeddings.gradient_ai",
    "GigaChatEmbeddings": "mylsh.embeddings.gigachat",
    "HuggingFaceBgeEmbeddings": "mylsh.embeddings.huggingface",
    "HuggingFaceEmbeddings": "mylsh.embeddings.huggingface",
    "HuggingFaceHubEmbeddings": "mylsh.embeddings.huggingface_hub",
    "HuggingFaceInferenceAPIEmbeddings": "mylsh.embeddings.huggingface",
    "HuggingFaceInstructEmbeddings": "mylsh.embeddings.huggingface",
    "InfinityEmbeddings": "mylsh.embeddings.infinity",
    "InfinityEmbeddingsLocal": "mylsh.embeddings.infinity_local",
    "IpexLLMBgeEmbeddings": "mylsh.embeddings.ipex_llm",
    "JavelinAIGatewayEmbeddings": "mylsh.embeddings.javelin_ai_gateway",
    "JinaEmbeddings": "mylsh.embeddings.jina",
    "JohnSnowLabsEmbeddings": "mylsh.embeddings.johnsnowlabs",
    "LLMRailsEmbeddings": "mylsh.embeddings.llm_rails",
    "LaserEmbeddings": "mylsh.embeddings.laser",
    "LlamaCppEmbeddings": "mylsh.embeddings.llamacpp",
    "LlamafileEmbeddings": "mylsh.embeddings.llamafile",
    "LocalAIEmbeddings": "mylsh.embeddings.localai",
    "MiniMaxEmbeddings": "mylsh.embeddings.minimax",
    "MlflowAIGatewayEmbeddings": "mylsh.embeddings.mlflow_gateway",
    "MlflowCohereEmbeddings": "mylsh.embeddings.mlflow",
    "MlflowEmbeddings": "mylsh.embeddings.mlflow",
    "Model2vecEmbeddings": "mylsh.embeddings.model2vec",
    "ModelScopeEmbeddings": "mylsh.embeddings.modelscope_hub",
    "MosaicMLInstructorEmbeddings": "mylsh.embeddings.mosaicml",
    "NLPCloudEmbeddings": "mylsh.embeddings.nlpcloud",
    "NeMoEmbeddings": "mylsh.embeddings.nemo",
    "OCIGenAIEmbeddings": "mylsh.embeddings.oci_generative_ai",
    "OctoAIEmbeddings": "mylsh.embeddings.octoai_embeddings",
    "OllamaEmbeddings": "mylsh.embeddings.ollama",
    "OpenAIEmbeddings": "mylsh.embeddings.openai",
    "OpenVINOEmbeddings": "mylsh.embeddings.openvino",
    "OpenVINOBgeEmbeddings": "mylsh.embeddings.openvino",
    "QianfanEmbeddingsEndpoint": "mylsh.embeddings.baidu_qianfan_endpoint",  # noqa: E501
    "QuantizedBgeEmbeddings": "mylsh.embeddings.itrex",
    "QuantizedBiEncoderEmbeddings": "mylsh.embeddings.optimum_intel",
    "OracleEmbeddings": "mylsh.embeddings.oracleai",
    "OVHCloudEmbeddings": "mylsh.embeddings.ovhcloud",
    "SagemakerEndpointEmbeddings": "mylsh.embeddings.sagemaker_endpoint",
    "SambaStudioEmbeddings": "mylsh.embeddings.sambanova",
    "SelfHostedEmbeddings": "mylsh.embeddings.self_hosted",
    "SelfHostedHuggingFaceEmbeddings": "mylsh.embeddings.self_hosted_hugging_face",  # noqa: E501
    "SelfHostedHuggingFaceInstructEmbeddings": "mylsh.embeddings.self_hosted_hugging_face",  # noqa: E501
    "SentenceTransformerEmbeddings": "mylsh.embeddings.sentence_transformer",  # noqa: E501
    "SolarEmbeddings": "mylsh.embeddings.solar",
    "SpacyEmbeddings": "mylsh.embeddings.spacy_embeddings",
    "SparkLLMTextEmbeddings": "mylsh.embeddings.sparkllm",
    "TensorflowHubEmbeddings": "mylsh.embeddings.tensorflow_hub",
    "VertexAIEmbeddings": "mylsh.embeddings.vertexai",
    "VolcanoEmbeddings": "mylsh.embeddings.volcengine",
    "VoyageEmbeddings": "mylsh.embeddings.voyageai",
    "XinferenceEmbeddings": "mylsh.embeddings.xinference",
    "TextEmbedEmbeddings": "mylsh.embeddings.textembed",
    "TitanTakeoffEmbed": "mylsh.embeddings.titan_takeoff",
    "PremAIEmbeddings": "mylsh.embeddings.premai",
    "YandexGPTEmbeddings": "mylsh.embeddings.yandex",
    "AscendEmbeddings": "mylsh.embeddings.ascend",
    "ZhipuAIEmbeddings": "mylsh.embeddings.zhipuai",
    "HunyuanEmbeddings": "mylsh.embeddings.hunyuan",
}


def __getattr__(name: str) -> Any:
    if name in _module_lookup:
        module = importlib.import_module(_module_lookup[name])
        return getattr(module, name)
    raise AttributeError(f"module {__name__} has no attribute {name}")


logger = logging.getLogger(__name__)


# TODO: this is in here to maintain backwards compatibility
class HypotheticalDocumentEmbedder:
    def __init__(self, *args: Any, **kwargs: Any):
        logger.warning(
            "Using a deprecated class. Please use "
            "`from langchain_classic.chains import HypotheticalDocumentEmbedder` "
            "instead"
        )
        from langchain_classic.chains.hyde.base import HypotheticalDocumentEmbedder as H

        return H(*args, **kwargs)  # type: ignore[return-value]

    @classmethod
    def from_llm(cls, *args: Any, **kwargs: Any) -> Any:
        logger.warning(
            "Using a deprecated class. Please use "
            "`from langchain_classic.chains import HypotheticalDocumentEmbedder` "
            "instead"
        )
        from langchain_classic.chains.hyde.base import HypotheticalDocumentEmbedder as H

        return H.from_llm(*args, **kwargs)
