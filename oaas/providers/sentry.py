import sentry_sdk

def init_sentry(config):
    sentry_sdk.init(
        dsn=config.get("dsn"),
        traces_sample_rate=1.0,
    )
    print("[OAAS] Sentry initialized")