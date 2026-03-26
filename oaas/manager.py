from .providers.sentry import init_sentry
from .providers.langfuse import init_langfuse
from .providers.langsmith import init_langsmith
from .providers.phoenix import init_phoenix
from .providers.otel import init_otel


class ObservabilityManager:

    def __init__(self, config: dict):

        if "sentry" in config:
            init_sentry(config["sentry"])

        if "langfuse" in config:
            init_langfuse(config["langfuse"])

        if "langsmith" in config:
            init_langsmith(config["langsmith"])

        if "phoenix" in config:
            init_phoenix(config["phoenix"])

        elif "otel" in config:
            init_otel(config["otel"])

        print("[OAAS] Initialization complete")