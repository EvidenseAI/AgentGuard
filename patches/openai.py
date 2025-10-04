import openai
from ..client import tracer
from ..utils import count_tokens

def _patch_openai():
    original_create = openai.ChatCompletion.create

    def patched_create(*args, **kwargs):
        # Extract request
        messages = kwargs.get("messages", [])
        model = kwargs.get("model", "gpt-3.5-turbo")
        prompt = "\n".join([m.get("content", "") for m in messages])

        # Call original
        response = original_create(*args, **kwargs)

        # Extract response
        completion = response.choices[0].message.content
        prompt_tokens = response.usage.prompt_tokens
        completion_tokens = response.usage.completion_tokens

        # Auto-record
        tracer.record_llm_call(
            request={"prompt": prompt, "tokens": prompt_tokens},
            response={"completion": completion, "completion_tokens": completion_tokens},
            provider="openai",
            model=model
        )
        return response

    openai.ChatCompletion.create = patched_create

    # Also patch async
    original_acreate = openai.ChatCompletion.acreate
    # ... (similar async wrapper)