import time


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


def test_all_imports():
    modules = [
        ("windows_use", ["Desktop", "BUILTIN_TOOLS"]),
        ("windows_use.agent", ["Desktop", "Browser"]),
        ("windows_use.agent.desktop.service", ["Desktop"]),
        ("windows_use.agent.tree.service", ["Tree"]),
        ("windows_use.agent.tools.service", ["click_tool", "type_tool"]),
        ("windows_use.uia", None),
        ("windows_use.vdm", None),
    ]
    for module, from_list in modules:
        assert check_import(module, from_list)
