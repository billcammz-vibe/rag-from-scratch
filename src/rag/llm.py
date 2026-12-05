"""The language model behind one tiny interface: complete(system, user) -> text.

Only the Ollama provider has been run against a real model in this project. The paid
providers are covered by tests with fake clients; no paid call has been made.
"""
import json
import os
import urllib.error
import urllib.request

from dotenv import load_dotenv

from rag import config


class LLMError(RuntimeError):
    pass


class OllamaLLM:
    def __init__(self, model: str, url: str = config.OLLAMA_URL):
        self.model, self.url = model, url

    def complete(self, system: str, user: str) -> str:
        body = {
            "model": self.model, "stream": False,
            "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}],
            # temperature 0: we want the most likely answer, and the same one each run.
            "options": {"temperature": 0, "seed": 0, "num_ctx": config.OLLAMA_CONTEXT,
                        "num_predict": 600},
        }
        request = urllib.request.Request(
            f"{self.url}/api/chat", data=json.dumps(body).encode(),
            headers={"Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(request, timeout=300) as response:
                reply = json.load(response)
        except urllib.error.HTTPError as error:
            raise LLMError(f"Ollama: {error.read().decode(errors='replace')} "
                           f"(is the model downloaded? ollama pull {self.model})") from error
        except urllib.error.URLError as error:
            raise LLMError(f"Cannot reach Ollama at {self.url}. Start it with: ollama serve") from error
        if reply.get("prompt_eval_count", 0) >= config.OLLAMA_CONTEXT - 1:
            raise LLMError("The prompt filled the context window, so some sources were cut off.")
        if reply.get("done_reason") == "length":
            raise LLMError("The answer hit the length limit and is incomplete.")
        return reply["message"]["content"].strip()


class AnthropicLLM:
    """Paid. Needs `pip install anthropic` and credentials (`ant auth login` or ANTHROPIC_API_KEY)."""

    def __init__(self, model: str, client=None):
        if client is None:
            import anthropic

            client = anthropic.Anthropic()
        self.model, self.client = model, client

    def complete(self, system: str, user: str) -> str:
        options = {}
        if self.model == "claude-opus-5-5":
            # If a safety classifier declines, let the API retry on a fallback model.
            options = {"betas": ["server-side-fallback-2026-07-01"], "fallbacks": "default",
                       "output_config": {"effort": "medium"}}
        response = self.client.beta.messages.create(
            model=self.model, max_tokens=16000, system=system,
            messages=[{"role": "user", "content": user}], **options)
        if response.stop_reason in ("refusal", "max_tokens"):
            raise LLMError(f"Claude stopped early: {response.stop_reason}")
        return "".join(b.text for b in response.content if b.type == "text").strip()


class OpenAILLM:
    """Paid. Needs `pip install openai`, OPENAI_API_KEY and LLM_MODEL."""

    def __init__(self, model: str, client=None):
        if client is None:
            import openai

            client = openai.OpenAI()
        self.model, self.client = model, client

    def complete(self, system: str, user: str) -> str:
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[{"role": "system", "content": system}, {"role": "user", "content": user}])
        choice = response.choices[0]
        if choice.finish_reason != "stop":
            raise LLMError(f"OpenAI stopped early: {choice.finish_reason}")
        return (choice.message.content or "").strip()


PROVIDERS = {"ollama": OllamaLLM, "anthropic": AnthropicLLM, "openai": OpenAILLM}


def llm_from_env():
    load_dotenv(config.ROOT / ".env")
    provider = os.getenv("LLM_PROVIDER", "").strip().lower() or config.DEFAULT_PROVIDER
    if provider not in PROVIDERS:
        raise LLMError(f"LLM_PROVIDER={provider!r}; choose from {', '.join(PROVIDERS)}")
    model = os.getenv("LLM_MODEL", "").strip() or config.DEFAULT_MODELS[provider]
    if not model:
        raise LLMError(f"Set LLM_MODEL in .env for provider {provider!r}")
    return PROVIDERS[provider](model)
