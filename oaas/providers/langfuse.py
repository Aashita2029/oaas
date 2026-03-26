from langfuse import Langfuse

client = None


def init_langfuse(config):
    global client

    public_key = config.get("public_key")
    secret_key = config.get("secret_key")
    host = config.get("host")

    if not public_key or not secret_key:
        print("[OAAS] Langfuse skipped (missing keys)")
        return

    try:
        client = Langfuse(
            public_key=public_key,
            secret_key=secret_key,
            host=host
        )

        # 🔴 guaranteed ingestion test
        trace = client.trace(name="oaas-init-trace")

        span = trace.span(name="oaas-test-span")

        span.end()

        client.flush()

        print("[OAAS] Langfuse ✓ trace sent")

        return client

    except Exception as e:
        print("[OAAS] Langfuse failed:", e)