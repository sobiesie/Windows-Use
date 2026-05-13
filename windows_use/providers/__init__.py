"""Provider interfaces and lazy provider exports.

The core package should import without every optional provider SDK installed.
Concrete providers are imported only when their exported class is requested.
"""

from importlib import import_module

from windows_use.providers.base import BaseChatLLM, BaseSTT, BaseTTS
from windows_use.providers.events import LLMEvent, LLMStreamEvent, Thinking, ToolCall
from windows_use.providers.views import Metadata, TokenUsage

_LAZY_EXPORTS = {
    "ChatAnthropic": "windows_use.providers.anthropic",
    "ChatAzureOpenAI": "windows_use.providers.azure_openai",
    "ChatCerebras": "windows_use.providers.cerebras",
    "ChatDeepSeek": "windows_use.providers.deepseek",
    "ChatGoogle": "windows_use.providers.google",
    "ChatGroq": "windows_use.providers.groq",
    "ChatLiteLLM": "windows_use.providers.litellm",
    "ChatMistral": "windows_use.providers.mistral",
    "ChatNvidia": "windows_use.providers.nvidia",
    "ChatOllama": "windows_use.providers.ollama",
    "ChatOpenAI": "windows_use.providers.openai",
    "ChatOpenRouter": "windows_use.providers.open_router",
    "ChatPerplexity": "windows_use.providers.perplexity",
    "ChatVLLM": "windows_use.providers.vllm",
    "STTDeepgram": "windows_use.providers.deepgram",
    "STTElevenLabs": "windows_use.providers.elevenlabs",
    "STTGoogle": "windows_use.providers.google",
    "STTGroq": "windows_use.providers.groq",
    "STTOpenAI": "windows_use.providers.openai",
    "TTSDeepgram": "windows_use.providers.deepgram",
    "TTSElevenLabs": "windows_use.providers.elevenlabs",
    "TTSGoogle": "windows_use.providers.google",
    "TTSGroq": "windows_use.providers.groq",
    "TTSOpenAI": "windows_use.providers.openai",
    "GOOGLE_TTS_VOICES": "windows_use.providers.google.tts",
}

__all__ = [
    "BaseChatLLM",
    "BaseSTT",
    "BaseTTS",
    "TokenUsage",
    "Metadata",
    "Thinking",
    "LLMEvent",
    "LLMStreamEvent",
    "ToolCall",
    *_LAZY_EXPORTS,
]


def __getattr__(name: str):
    if name not in _LAZY_EXPORTS:
        raise AttributeError(f"module {__name__!r} has no attribute {name!r}")

    module = import_module(_LAZY_EXPORTS[name])
    value = getattr(module, name)
    globals()[name] = value
    return value
