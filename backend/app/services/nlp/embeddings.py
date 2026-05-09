import hashlib
class EmbeddingProvider:
    def embed(self, text: str) -> tuple[str, list[float] | None]:
        return hashlib.sha256(text[:5000].encode()).hexdigest(), None
