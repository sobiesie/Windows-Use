import time

import pytest


def check_import(module_name, from_list=None):
    print(f"Importing {module_name}...", end=" ", flush=True)
    start = time.time()
    try:
        if from_list:
            __import__(module_name, fromlist=from_list)
        else:
            __import__(module_name)
        print(f"Success in {time.time() - start:.2f}s")
        return True
    except Exception as e:
        print(f"Failed: {e}")
        return False


@pytest.mark.parametrize(
    "module, from_list",
    [
        ("dotenv", None),
        ("windows_use.providers", ["BaseChatLLM", "LLMEvent"]),
        ("windows_use.agent", ["Agent", "Browser"]),
    ],
)
def test_all_imports(module, from_list):
    assert check_import(module, from_list)


@pytest.mark.parametrize(
    "dependency, module, from_list",
    [
        ("google.genai", "windows_use.providers.google", ["ChatGoogle"]),
        ("anthropic", "windows_use.providers.anthropic", ["ChatAnthropic"]),
        ("ollama", "windows_use.providers.ollama", ["ChatOllama"]),
        ("mistralai", "windows_use.providers.mistral", ["ChatMistral"]),
        ("openai", "windows_use.providers.azure_openai", ["ChatAzureOpenAI"]),
        ("openai", "windows_use.providers.open_router", ["ChatOpenRouter"]),
        ("groq", "windows_use.providers.groq", ["ChatGroq"]),
    ],
)
def test_optional_provider_imports(dependency, module, from_list):
    pytest.importorskip(dependency)
    assert check_import(module, from_list)
