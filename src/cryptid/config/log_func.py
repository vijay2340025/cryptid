import logging

logging.basicConfig(level=logging.INFO)


def log_dep(name: str):
    return logging.getLogger(name)
