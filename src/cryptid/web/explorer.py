from fastapi import APIRouter, Body

import cryptid.service.explorer as service
from cryptid.model.explorer import Explorer

router = APIRouter(prefix="/explorer")


@router.get(path="/")
def get_all():
    return service.get_all()


@router.get(path="/{name}")
def find_by_name(name: str) -> Explorer:
    """Find the explorer by name"""
    return service.get_one(name)


@router.post(path="/")
def create(explorer: Explorer = Body(embed=True)) -> Explorer:
    return service.create(explorer)


@router.patch(path="/")
def update(explorer: Explorer = Body(embed=True)) -> Explorer:
    return service.modify(explorer)


@router.delete(path="/")
def delete(explorer: Explorer = Body(embed=True)) -> Explorer:
    return service.delete(explorer)


@router.put(path="/")
def replace(explorer: Explorer = Body(embed=True)) -> Explorer:
    return service.replace(explorer)
