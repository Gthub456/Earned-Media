from ...config import get_settings
class LLMProvider:
    def enabled(self) -> bool:
        s=get_settings(); return s.llm_provider.lower()=="openai" and bool(s.openai_api_key)
    def generate(self, grounded_payload: dict) -> dict:
        # Stub for audit-friendly future implementation. MVP uses deterministic templates unless enabled and implemented.
        return grounded_payload
