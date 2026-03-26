from opentelemetry import trace
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from opentelemetry.exporter.otlp.proto.grpc.trace_exporter import OTLPSpanExporter

from openinference.instrumentation.langchain import LangChainInstrumentor

def init_phoenix(config):
    tracer_provider = TracerProvider()

    otlp_exporter = OTLPSpanExporter(
        endpoint="http://localhost:4317",
        insecure=True
    )

    span_processor = BatchSpanProcessor(otlp_exporter)
    tracer_provider.add_span_processor(span_processor)

    trace.set_tracer_provider(tracer_provider)

    LangChainInstrumentor().instrument(
        tracer_provider=tracer_provider
    )

    print("[OAAS] Phoenix initialized")