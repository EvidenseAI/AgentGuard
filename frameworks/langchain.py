from langchain_core.language_models import BaseChatModel
from langchain_core.tools import BaseTool

def _patch_langchain():
    # Patch LLM (redundant but safe)
    original_generate = BaseChatModel._generate
    def wrapped_generate(self, messages, **kwargs):
        response = original_generate(self, messages, **kwargs)
        # ... extract and record (same as OpenAI patch)
        return response
    BaseChatModel._generate = wrapped_generate

    # Patch Tools
    original_run = BaseTool._run
    def wrapped_run(self, tool_input, **kwargs):
        result = original_run(self, tool_input, **kwargs)
        ctx = get_session_context()
        tracer.record_tool_call(
            tool_name=self.name,
            tool_args=tool_input,
            session_id=ctx["session_id"]
        )
        return result
    BaseTool._run = wrapped_run