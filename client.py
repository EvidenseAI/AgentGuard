from opentelemetry import trace
from opentelemetry.exporter.otlp.proto.grpc.trace_exporter import OTLPSpanExporter
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from opentelemetry.semconv_genai import GenAIAttributes  # ← NEW 2024 standard
from .config import config
from .session import get_session_context

class AgentGuardTracer:
    def __init__(self):
        if not config.enabled:
            self._tracer = trace.NoOpTracer()
            return

        provider = TracerProvider()
        exporter = OTLPSpanExporter(
            endpoint=config.otlp_endpoint,
            headers={"x-api-key": config.api_key}
        )
        provider.add_span_processor(
            BatchSpanProcessor(exporter, schedule_delay_millis=100)
        )
        trace.set_tracer_provider(provider)
        self._tracer = trace.get_tracer("agentguard")

    def record_llm_call(self, request, response, provider: str, model: str):
        ctx = get_session_context()
        with self._tracer.start_as_current_span("gen_ai.completion") as span:
            # OTEL GenAI Semantic Conventions (2024)
            span.set_attribute(GenAIAttributes.GEN_AI_SYSTEM, provider)
            span.set_attribute(GenAIAttributes.GEN_AI_REQUEST_MODEL, model)
            span.set_attribute(GenAIAttributes.GEN_AI_RESPONSE_MODEL, model)
            span.set_attribute(GenAIAttributes.GEN_AI_PROMPT, request.get("prompt", ""))
            span.set_attribute(GenAIAttributes.GEN_AI_COMPLETION, response.get("completion", ""))
            span.set_attribute(GenAIAttributes.GEN_AI_USAGE_PROMPT_TOKENS, request.get("tokens", 0))
            span.set_attribute(GenAIAttributes.GEN_AI_USAGE_COMPLETION_TOKENS, response.get("completion_tokens", 0))

            # AgentGuard custom context
            span.set_attribute("session.id", ctx["session_id"])
            span.set_attribute("user.id", ctx["user_id"])
            span.set_attribute("agent.id", ctx["agent_id"])