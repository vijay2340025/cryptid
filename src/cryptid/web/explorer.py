from logging import Logger

from fastapi import APIRouter, Body, Depends

import cryptid.service.explorer as service
from cryptid.auth.basic import auth_user
from cryptid.config.log_func import log_dep
from cryptid.model.explorer import Explorer

router = APIRouter(
    prefix="/explorer", tags=["Explorer"], dependencies=[Depends(auth_user)]
)


@router.get(path="/")
def get_all(log: Logger = Depends(lambda: log_dep(__name__))) -> list[Explorer]:
    log.info("Get all explorers")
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
