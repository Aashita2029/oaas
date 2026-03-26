from setuptools import setup, find_packages

setup(
    name="oaas",
    version="0.1.0",
    description="Observability-as-a-Service SDK for LangGraph agents",
    author="OAAS Team",
    packages=find_packages(),
    install_requires=[
        "langchain",
        "langchain-core",
        "langchain-ollama",
        "openinference-instrumentation-langchain",
        "langfuse",
        "langsmith",
        "sentry-sdk",
        "opentelemetry-sdk",
        "opentelemetry-exporter-otlp"
    ],
    python_requires=">=3.9",
)