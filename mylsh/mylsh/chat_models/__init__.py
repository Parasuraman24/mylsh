"""**Chat Models** are a variation on language models.

While Chat Models use language models under the hood, the interface they expose is a bit
different. Rather than expose a "text in, text out" API, they expose an interface where
"chat messages" are the inputs and outputs.
"""

import importlib
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from mylsh.chat_models.anyscale import (
        ChatAnyscale,
    )
    from mylsh.chat_models.baichuan import (
        ChatBaichuan,
    )
    from mylsh.chat_models.baidu_qianfan_endpoint import (
        QianfanChatEndpoint,
    )
    from mylsh.chat_models.coze import (
        ChatCoze,
    )
    from mylsh.chat_models.deepinfra import (
        ChatDeepInfra,
    )
    from mylsh.chat_models.edenai import ChatEdenAI
    from mylsh.chat_models.ernie import (
        ErnieBotChat,
    )
    from mylsh.chat_models.everlyai import (
        ChatEverlyAI,
    )
    from mylsh.chat_models.fake import (
        FakeListChatModel,
    )
    from mylsh.chat_models.friendli import (
        ChatFriendli,
    )
    from mylsh.chat_models.google_palm import (
        ChatGooglePalm,
    )
    from mylsh.chat_models.gpt_router import (
        GPTRouter,
    )
    from mylsh.chat_models.human import (
        HumanInputChatModel,
    )
    from mylsh.chat_models.hunyuan import (
        ChatHunyuan,
    )
    from mylsh.chat_models.javelin_ai_gateway import (
        ChatJavelinAIGateway,
    )
    from mylsh.chat_models.jinachat import (
        JinaChat,
    )
    from mylsh.chat_models.kinetica import (
        ChatKinetica,
    )
    from mylsh.chat_models.konko import (
        ChatKonko,
    )
    from mylsh.chat_models.llama_edge import (
        LlamaEdgeChatService,
    )
    from mylsh.chat_models.llamacpp import ChatLlamaCpp
    from mylsh.chat_models.maritalk import (
        ChatMaritalk,
    )
    from mylsh.chat_models.minimax import (
        MiniMaxChat,
    )
    from mylsh.chat_models.mlflow import (
        ChatMlflow,
    )
    from mylsh.chat_models.mlflow_ai_gateway import (
        ChatMLflowAIGateway,
    )
    from mylsh.chat_models.mlx import (
        ChatMLX,
    )
    from mylsh.chat_models.moonshot import (
        MoonshotChat,
    )
    from mylsh.chat_models.naver import (
        ChatClovaX,
    )
    from mylsh.chat_models.oci_data_science import (
        ChatOCIModelDeployment,
        ChatOCIModelDeploymentTGI,
        ChatOCIModelDeploymentVLLM,
    )
    from mylsh.chat_models.oci_generative_ai import (
        ChatOCIGenAI,  # noqa: F401
    )
    from mylsh.chat_models.octoai import ChatOctoAI
    from mylsh.chat_models.outlines import ChatOutlines
    from mylsh.chat_models.pai_eas_endpoint import (
        PaiEasChatEndpoint,
    )
    from mylsh.chat_models.premai import (
        ChatPremAI,
    )
    from mylsh.chat_models.promptlayer_openai import (
        PromptLayerChatOpenAI,
    )
    from mylsh.chat_models.reka import (
        ChatReka,
    )
    from mylsh.chat_models.snowflake import (
        ChatSnowflakeCortex,
    )
    from mylsh.chat_models.sparkllm import (
        ChatSparkLLM,
    )
    from mylsh.chat_models.symblai_nebula import ChatNebula
    from mylsh.chat_models.tongyi import (
        ChatTongyi,
    )
    from mylsh.chat_models.volcengine_maas import (
        VolcEngineMaasChat,
    )
    from mylsh.chat_models.yandex import (
        ChatYandexGPT,
    )
    from mylsh.chat_models.yi import (
        ChatYi,
    )
    from mylsh.chat_models.yuan2 import (
        ChatYuan2,
    )
    from mylsh.chat_models.zhipuai import (
        ChatZhipuAI,
    )
__all__ = [
    "ChatAnyscale",
    "ChatBaichuan",
    "ChatClovaX",
    "ChatCoze",
    "ChatOctoAI",
    "ChatDeepInfra",
    "ChatEdenAI",
    "ChatEverlyAI",
    "ChatFriendli",
    "ChatGooglePalm",
    "ChatHunyuan",
    "ChatJavelinAIGateway",
    "ChatKinetica",
    "ChatKonko",
    "ChatMLX",
    "ChatMLflowAIGateway",
    "ChatMaritalk",
    "ChatMlflow",
    "ChatNebula",
    "ChatOCIGenAI",
    "ChatOCIModelDeployment",
    "ChatOCIModelDeploymentVLLM",
    "ChatOCIModelDeploymentTGI",
    "ChatOutlines",
    "ChatReka",
    "ChatPremAI",
    "ChatSparkLLM",
    "ChatSnowflakeCortex",
    "ChatTongyi",
    "ChatYandexGPT",
    "ChatYuan2",
    "ChatZhipuAI",
    "ChatLlamaCpp",
    "ErnieBotChat",
    "FakeListChatModel",
    "GPTRouter",
    "HumanInputChatModel",
    "JinaChat",
    "LlamaEdgeChatService",
    "MiniMaxChat",
    "MoonshotChat",
    "PaiEasChatEndpoint",
    "PromptLayerChatOpenAI",
    "QianfanChatEndpoint",
    "VolcEngineMaasChat",
    "ChatYi",
]


_module_lookup = {
    "ChatAnyscale": "mylsh.chat_models.anyscale",
    "ChatBaichuan": "mylsh.chat_models.baichuan",
    "ChatClovaX": "mylsh.chat_models.naver",
    "ChatCoze": "mylsh.chat_models.coze",
    "ChatDeepInfra": "mylsh.chat_models.deepinfra",
    "ChatEverlyAI": "mylsh.chat_models.everlyai",
    "ChatEdenAI": "mylsh.chat_models.edenai",
    "ChatFriendli": "mylsh.chat_models.friendli",
    "ChatGooglePalm": "mylsh.chat_models.google_palm",
    "ChatHunyuan": "mylsh.chat_models.hunyuan",
    "ChatJavelinAIGateway": "mylsh.chat_models.javelin_ai_gateway",
    "ChatKinetica": "mylsh.chat_models.kinetica",
    "ChatKonko": "mylsh.chat_models.konko",
    "ChatMLflowAIGateway": "mylsh.chat_models.mlflow_ai_gateway",
    "ChatMLX": "mylsh.chat_models.mlx",
    "ChatMaritalk": "mylsh.chat_models.maritalk",
    "ChatMlflow": "mylsh.chat_models.mlflow",
    "ChatNebula": "mylsh.chat_models.symblai_nebula",
    "ChatOctoAI": "mylsh.chat_models.octoai",
    "ChatOCIGenAI": "mylsh.chat_models.oci_generative_ai",
    "ChatOCIModelDeployment": "mylsh.chat_models.oci_data_science",
    "ChatOCIModelDeploymentVLLM": "mylsh.chat_models.oci_data_science",
    "ChatOCIModelDeploymentTGI": "mylsh.chat_models.oci_data_science",
    "ChatOutlines": "mylsh.chat_models.outlines",
    "ChatReka": "mylsh.chat_models.reka",
    "ChatSnowflakeCortex": "mylsh.chat_models.snowflake",
    "ChatSparkLLM": "mylsh.chat_models.sparkllm",
    "ChatTongyi": "mylsh.chat_models.tongyi",
    "ChatYandexGPT": "mylsh.chat_models.yandex",
    "ChatYuan2": "mylsh.chat_models.yuan2",
    "ChatZhipuAI": "mylsh.chat_models.zhipuai",
    "ErnieBotChat": "mylsh.chat_models.ernie",
    "FakeListChatModel": "mylsh.chat_models.fake",
    "GPTRouter": "mylsh.chat_models.gpt_router",
    "HumanInputChatModel": "mylsh.chat_models.human",
    "JinaChat": "mylsh.chat_models.jinachat",
    "LlamaEdgeChatService": "mylsh.chat_models.llama_edge",
    "MiniMaxChat": "mylsh.chat_models.minimax",
    "MoonshotChat": "mylsh.chat_models.moonshot",
    "PaiEasChatEndpoint": "mylsh.chat_models.pai_eas_endpoint",
    "PromptLayerChatOpenAI": "mylsh.chat_models.promptlayer_openai",
    "QianfanChatEndpoint": "mylsh.chat_models.baidu_qianfan_endpoint",
    "VolcEngineMaasChat": "mylsh.chat_models.volcengine_maas",
    "ChatPremAI": "mylsh.chat_models.premai",
    "ChatLlamaCpp": "mylsh.chat_models.llamacpp",
    "ChatYi": "mylsh.chat_models.yi",
}


def __getattr__(name: str) -> Any:
    if name in _module_lookup:
        module = importlib.import_module(_module_lookup[name])
        return getattr(module, name)
    raise AttributeError(f"module {__name__} has no attribute {name}")
