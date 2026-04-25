"""Shared logger builder for concise, professional pipeline progress output."""

import logging


def build_logger(name: str = "mini_haiosa") -> logging.Logger:
    """Create a single console logger with a stable message format."""

    logger = logging.getLogger(name)
    if logger.handlers:
        return logger

    logger.setLevel(logging.INFO)
    handler = logging.StreamHandler()
    handler.setFormatter(logging.Formatter("%(asctime)s | %(name)s | %(levelname)s | %(message)s"))
    logger.addHandler(handler)
    logger.propagate = False
    return logger
