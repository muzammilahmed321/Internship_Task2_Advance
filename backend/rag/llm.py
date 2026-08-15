import os

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI


# Load variables from backend/.env
load_dotenv()


class LLM:
    """Wrapper around Google Gemini for answer generation."""

    def __init__(
        self,
        model_name: str = "gemini-3.6-flash",
        temperature: float = 0.3,
    ):
        # Get API key from environment
        api_key = os.getenv("GOOGLE_API_KEY")

        if not api_key:
            raise ValueError(
                "GOOGLE_API_KEY not found. "
                "Make sure it is defined in backend/.env"
            )

        self.model_name = model_name

        # Initialize Gemini
        self.llm = ChatGoogleGenerativeAI(
            model=self.model_name,
            google_api_key=api_key,
            temperature=temperature,
        )

    def get_llm(self):
        """Return the LangChain-compatible Gemini model."""
        return self.llm

    def generate(self, prompt: str) -> str:
        """Generate a plain-text answer from Gemini."""

        response = self.llm.invoke(prompt)
        content = response.content

        # Normal string response
        if isinstance(content, str):
            return content.strip()

        # Handle structured response
        if isinstance(content, list):
            text_parts = []

            for item in content:
                if isinstance(item, str):
                    text_parts.append(item)

                elif isinstance(item, dict):
                    text = item.get("text")

                    if text:
                        text_parts.append(str(text))

            return "\n".join(text_parts).strip()

        # Final fallback
        return str(content).strip()