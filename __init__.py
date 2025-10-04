from .config import load_config
from .client import AgentGuardTracer
from .patches import auto_patch_providers
from .frameworks import auto_instrument_frameworks
from .web import setup_web

tracer = None

def init(
    api_key: str,
    otlp_endpoint: str = "https://ingest.agentguard.ai:4317",
    frameworks: list = None,
    providers: list = None,
    fastapi_app = None,
    flask_app = None,
    enabled: bool = True
):
    global tracer
    load_config(api_key, otlp_endpoint, enabled)
    if not enabled:
        return

    tracer = AgentGuardTracer()
    
    # Auto-patch LLM providers
    auto_patch_providers(providers or "all")
    
    # Auto-instrument frameworks
    auto_instrument_frameworks(frameworks or "all")
    
    # Web context
    if fastapi_app:
        setup_web(fastapi_app, "fastapi")
    if flask_app:
        setup_web(flask_app, "flask")