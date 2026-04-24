from pytest import fixture

import cryptid.service.explorer as service
from cryptid.model.explorer import Explorer


@fixture
def explorer() -> Explorer:
    return Explorer(name="Ollama", country="BE", description="Foundational LLM Model")

def test_find_all():
    assert service.get_all()

def test_find_by_id(explorer: Explorer):
    assert service.get_one(explorer.name) == explorer

def test_create(explorer: Explorer):
    assert service.create(explorer) == explorer

def test_delete(explorer: Explorer):
    assert service.delete(explorer) == explorer

def test_update(explorer: Explorer):
    assert service.modify(explorer) == explorer

