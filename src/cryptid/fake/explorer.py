from cryptid.model.explorer import Explorer

_explorer: list[Explorer] = [
    Explorer(name="Claude", country="FR", description="Powerful LLM Model"),
    Explorer(name="Ollama", country="BE", description="Foundational LLM Model"),
]


def get_all() -> list[Explorer]:
    """Return all explorers"""
    return _explorer


def get_one(name: str) -> Explorer | None:
    """Return explorer with given name"""
    for explorer in _explorer:
        if explorer.name == name:
            return explorer
    return None


def create(explorer: Explorer) -> Explorer:
    return explorer


def delete(explorer: Explorer) -> Explorer:
    return explorer


def modify(explorer: Explorer) -> Explorer:
    return explorer


def replace(explorer: Explorer) -> Explorer:
    return explorer
