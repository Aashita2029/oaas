from oaas import init_oaas
from langsmith import Client
from opentelemetry import trace


init_oaas({
    "sentry": {
        "dsn": "https://78d7b1c224c5bc0e823e9a81ac3675ef@o4511013680906240.ingest.us.sentry.io/4511013687001088"
    },
    "langfuse": {
        "public_key": "pk-lf-d8b5b657-c80c-4db4-b831-4f2d92afc30d",
        "secret_key": "sk-lf-fe62b9f6-d59c-4c7a-a8eb-e5c173b852f7",
        "host": "https://cloud.langfuse.com"
    },
    "langsmith": {"api_key": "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"},
    "phoenix": {}
})

print("App running...")

client = Client()

client.create_run(
    name="oaas-langsmith-test",
    run_type="chain",
    inputs={"input": "test"},
    outputs={"output": "success"}
)

tracer = trace.get_tracer(__name__)

with tracer.start_as_current_span("oaas-phoenix-span"):
    print("Phoenix span test")

raise Exception("Test Sentry Error")