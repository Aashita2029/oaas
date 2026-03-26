from openinference.instrumentation.langchain import LangChainInstrumentor
from opentelemetry import trace

_initialized = False


def enable_observability():

    global _initialized

    if _initialized:
        print("[OAAS] LangGraph already instrumented")
        return

    tracer_provider = trace.get_tracer_provider()

    try:
        LangChainInstrumentor().instrument(
            tracer_provider=tracer_provider
        )

        print("[OAAS] LangGraph observability enabled")

        _initialized = True

    except Exception as e:

        print("[OAAS] LangGraph instrumentation failed:", e)