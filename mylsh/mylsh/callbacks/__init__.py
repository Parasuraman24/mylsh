"""**Callback handlers** allow listening to events in LangChain.

**Class hierarchy:**

.. code-block::

    BaseCallbackHandler --> <name>CallbackHandler  # Example: AimCallbackHandler
"""

import importlib
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from mylsh.callbacks.aim_callback import (
        AimCallbackHandler,
    )
    from mylsh.callbacks.argilla_callback import (
        ArgillaCallbackHandler,
    )
    from mylsh.callbacks.arize_callback import (
        ArizeCallbackHandler,
    )
    from mylsh.callbacks.arthur_callback import (
        ArthurCallbackHandler,
    )
    from mylsh.callbacks.clearml_callback import (
        ClearMLCallbackHandler,
    )
    from mylsh.callbacks.comet_ml_callback import (
        CometCallbackHandler,
    )
    from mylsh.callbacks.context_callback import (
        ContextCallbackHandler,
    )
    from mylsh.callbacks.fiddler_callback import (
        FiddlerCallbackHandler,
    )
    from mylsh.callbacks.flyte_callback import (
        FlyteCallbackHandler,
    )
    from mylsh.callbacks.human import (
        HumanApprovalCallbackHandler,
    )
    from mylsh.callbacks.infino_callback import (
        InfinoCallbackHandler,
    )
    from mylsh.callbacks.labelstudio_callback import (
        LabelStudioCallbackHandler,
    )
    from mylsh.callbacks.llmonitor_callback import (
        LLMonitorCallbackHandler,
    )
    from mylsh.callbacks.manager import (
        get_openai_callback,
        wandb_tracing_enabled,
    )
    from mylsh.callbacks.mlflow_callback import (
        MlflowCallbackHandler,
    )
    from mylsh.callbacks.openai_info import (
        OpenAICallbackHandler,
    )
    from mylsh.callbacks.promptlayer_callback import (
        PromptLayerCallbackHandler,
    )
    from mylsh.callbacks.sagemaker_callback import (
        SageMakerCallbackHandler,
    )
    from mylsh.callbacks.streamlit import (
        LLMThoughtLabeler,
        StreamlitCallbackHandler,
    )
    from mylsh.callbacks.trubrics_callback import (
        TrubricsCallbackHandler,
    )
    from mylsh.callbacks.upstash_ratelimit_callback import (
        UpstashRatelimitError,
        UpstashRatelimitHandler,  # noqa: F401
    )
    from mylsh.callbacks.uptrain_callback import (
        UpTrainCallbackHandler,
    )
    from mylsh.callbacks.wandb_callback import (
        WandbCallbackHandler,
    )
    from mylsh.callbacks.whylabs_callback import (
        WhyLabsCallbackHandler,
    )


_module_lookup = {
    "AimCallbackHandler": "mylsh.callbacks.aim_callback",
    "ArgillaCallbackHandler": "mylsh.callbacks.argilla_callback",
    "ArizeCallbackHandler": "mylsh.callbacks.arize_callback",
    "ArthurCallbackHandler": "mylsh.callbacks.arthur_callback",
    "ClearMLCallbackHandler": "mylsh.callbacks.clearml_callback",
    "CometCallbackHandler": "mylsh.callbacks.comet_ml_callback",
    "ContextCallbackHandler": "mylsh.callbacks.context_callback",
    "FiddlerCallbackHandler": "mylsh.callbacks.fiddler_callback",
    "FlyteCallbackHandler": "mylsh.callbacks.flyte_callback",
    "HumanApprovalCallbackHandler": "mylsh.callbacks.human",
    "InfinoCallbackHandler": "mylsh.callbacks.infino_callback",
    "LLMThoughtLabeler": "mylsh.callbacks.streamlit",
    "LLMonitorCallbackHandler": "mylsh.callbacks.llmonitor_callback",
    "LabelStudioCallbackHandler": "mylsh.callbacks.labelstudio_callback",
    "MlflowCallbackHandler": "mylsh.callbacks.mlflow_callback",
    "OpenAICallbackHandler": "mylsh.callbacks.openai_info",
    "PromptLayerCallbackHandler": "mylsh.callbacks.promptlayer_callback",
    "SageMakerCallbackHandler": "mylsh.callbacks.sagemaker_callback",
    "StreamlitCallbackHandler": "mylsh.callbacks.streamlit",
    "TrubricsCallbackHandler": "mylsh.callbacks.trubrics_callback",
    "UpstashRatelimitError": "mylsh.callbacks.upstash_ratelimit_callback",
    "UpstashRatelimitHandler": "mylsh.callbacks.upstash_ratelimit_callback",  # noqa
    "UpTrainCallbackHandler": "mylsh.callbacks.uptrain_callback",
    "WandbCallbackHandler": "mylsh.callbacks.wandb_callback",
    "WhyLabsCallbackHandler": "mylsh.callbacks.whylabs_callback",
    "get_openai_callback": "mylsh.callbacks.manager",
    "wandb_tracing_enabled": "mylsh.callbacks.manager",
}


def __getattr__(name: str) -> Any:
    if name in _module_lookup:
        module = importlib.import_module(_module_lookup[name])
        return getattr(module, name)
    raise AttributeError(f"module {__name__} has no attribute {name}")


__all__ = [
    "AimCallbackHandler",
    "ArgillaCallbackHandler",
    "ArizeCallbackHandler",
    "ArthurCallbackHandler",
    "ClearMLCallbackHandler",
    "CometCallbackHandler",
    "ContextCallbackHandler",
    "FiddlerCallbackHandler",
    "FlyteCallbackHandler",
    "HumanApprovalCallbackHandler",
    "InfinoCallbackHandler",
    "LLMThoughtLabeler",
    "LLMonitorCallbackHandler",
    "LabelStudioCallbackHandler",
    "MlflowCallbackHandler",
    "OpenAICallbackHandler",
    "PromptLayerCallbackHandler",
    "SageMakerCallbackHandler",
    "StreamlitCallbackHandler",
    "TrubricsCallbackHandler",
    "UpstashRatelimitError",
    "UpstashRatelimitHandler",
    "UpTrainCallbackHandler",
    "WandbCallbackHandler",
    "WhyLabsCallbackHandler",
    "get_openai_callback",
    "wandb_tracing_enabled",
]
