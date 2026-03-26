from .manager import ObservabilityManager
from .langgraph import enable_observability

_manager = None


def init_oaas(config: dict):
    global _manager
    _manager = ObservabilityManager(config)
    return _manager


# -------------------------
# Provider-style APIs
# -------------------------

def sentry_init(dsn):
    return init_oaas({
        "sentry": {"dsn": dsn}
    })


def langfuse_init(public_key, secret_key, host):
    return init_oaas({
        "langfuse": {
            "public_key": public_key,
            "secret_key": secret_key,
            "host": host
        }
    })


def langsmith_init(api_key):
    return init_oaas({
        "langsmith": {
            "api_key": api_key
        }
    })


def phoenix_init():
    return init_oaas({
        "phoenix": {}
    })


def opentelemetry_init():
    return init_oaas({
        "opentelemetry": {}
    })


# -------------------------
# Public SDK exports
# -------------------------

__all__ = [
    "init_oaas",
    "enable_observability",
    "sentry_init",
    "langfuse_init",
    "langsmith_init",
    "phoenix_init",
    "opentelemetry_init"
]