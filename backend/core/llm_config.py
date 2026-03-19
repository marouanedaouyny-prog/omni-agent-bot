"""LLM configuration and initialization.

This module prefers the newer `google.genai` package but falls back to the
deprecated `google.generativeai` when `genai` isn't available. This avoids
crashing on import and gives a clearer warning to upgrade.
"""
import logging
from typing import Optional

try:
    import google.genai as genai  # preferred
except Exception:
    try:
        import google.generativeai as genai  # fallback (deprecated)
    except Exception:
        genai = None

from litellm import completion, embedding
from core.config import settings

logger = logging.getLogger(__name__)


def init_gemini():
    """Initialize Gemini API."""
    if not settings.GEMINI_API_KEY:
        raise ValueError("GEMINI_API_KEY not set in environment")
    if genai is None:
        logger.warning(
            "No google.genai / google.generativeai package available. "
            "Gemini client initialization skipped. Install `google-genai` or "
            "the deprecated `google-generativeai` package to enable LLM calls."
        )
        return

    # configure whichever client was imported
    try:
        # newer genai may use different config – attempt common configure
        if hasattr(genai, 'configure'):
            genai.configure(api_key=settings.GEMINI_API_KEY)
        elif hasattr(genai, 'Client'):
            # example: genai.Client(api_key=...)
            genai.Client(api_key=settings.GEMINI_API_KEY)
        logger.info("✓ Gemini API initialized")
    except Exception as e:
        logger.warning(f"Gemini client init warning: {e}")


def get_llm_model():
    """Get the configured LLM model identifier."""
    return settings.LLM_MODEL


def call_gemini(
    prompt: str,
    system_prompt: Optional[str] = None,
    model: Optional[str] = None,
    temperature: Optional[float] = None,
    **kwargs
) -> str:
    """
    Call Gemini API using LiteLLM.
    
    Args:
        prompt: User message
        system_prompt: System context
        model: Model to use (defaults to configured model)
        temperature: Sampling temperature
        **kwargs: Additional parameters for completion
        
    Returns:
        str: Model response
    """
    model = model or get_llm_model()
    temperature = temperature if temperature is not None else settings.LLM_TEMPERATURE
    
    messages = []
    if system_prompt:
        messages.append({"role": "system", "content": system_prompt})
    
    messages.append({"role": "user", "content": prompt})
    
    try:
        response = completion(
            model=f"gemini/{model}",
            messages=messages,
            temperature=temperature,
            max_tokens=settings.LLM_MAX_TOKENS,
            api_key=settings.GEMINI_API_KEY,
            **kwargs
        )
        return response.choices[0].message.content
    except Exception as e:
        logger.error(f"Error calling Gemini: {e}")
        raise


from typing import Optional
