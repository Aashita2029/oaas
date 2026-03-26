from opentelemetry import trace
from opentelemetry.sdk.trace import TracerProvider

def init_otel(config):
    tracer_provider = TracerProvider()
    trace.set_tracer_provider(tracer_provider)

    print("[OAAS] OpenTelemetry initialized")