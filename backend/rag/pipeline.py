from langchain_classic.memory import ConversationBufferMemory
from rag.retriever import Retriever
from rag.prompts import build_qa_prompt
from rag.llm import LLM

class RAGPipeline:
    #End-to-end RAG pipeline: query -> retrieve -> prompt -> generate, with conversation memory.

    def __init__(self, k: int = 4):
        self.retriever = Retriever(k=k)
        self.llm = LLM()
        self.memory = ConversationBufferMemory(
            memory_key="chat_history",
            return_messages=True,
        )

    def _get_history_text(self) -> str:
        messages = self.memory.chat_memory.messages
        if not messages:
            return ""
        history_lines = []
        for m in messages:
            role = "Student" if m.type == "human" else "Assistant"
            history_lines.append(f"{role}: {m.content}")
        return "\n".join(history_lines)

    def ask(self, question: str, source_filter: str = None) -> dict:
        docs = self.retriever.get_relevant_chunks(question, source_filter=source_filter)
        context = self.retriever.format_context(docs)

        history = self._get_history_text()
        if history:
            context = f"Previous conversation:\n{history}\n\n---\n\n{context}"

        prompt = build_qa_prompt(context, question)
        answer = self.llm.generate(prompt)

        self.memory.chat_memory.add_user_message(question)
        self.memory.chat_memory.add_ai_message(answer)

        sources = list({doc.metadata.get("source", "unknown") for doc in docs})

        return {
            "answer": answer,
            "sources": sources,
            "num_chunks_used": len(docs),
        }

    def clear_memory(self):
        self.memory.clear()