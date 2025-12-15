from config.llm import ModelConfig
import os


def model_config(model: str = "gpt-4o", max_tokens: int = 16000, randomness: float = 0.0) -> ModelConfig:
    """
    Create a ModelConfig object with predefined settings.

    Returns:
        ModelConfig: A ModelConfig object with predefined model name, API key, and base URL.
    """
    return ModelConfig(
        model=os.getenv("OPENAI_MODEL"),
        api_key=os.getenv("OPENAI_API_KEY"),
        max_tokens=max_tokens,
        randomness=randomness,
    )