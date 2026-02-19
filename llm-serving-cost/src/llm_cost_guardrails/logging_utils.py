import json
import logging
import os


def setup_logging() -> None:
    level = os.getenv("LOG_LEVEL", "INFO").upper()
    logging.basicConfig(level=getattr(logging, level, logging.INFO), format="%(message)s")


class JsonLogger:
    def __init__(self, name: str) -> None:
        self._logger = logging.getLogger(name)

    def info(self, event: str, **kwargs: object) -> None:
        payload = {"level": "INFO", "event": event, **kwargs}
        self._logger.info(json.dumps(payload, sort_keys=True))
