from rag.pipeline import RAGPipeline

_pipelines: dict[str, RAGPipeline] = {}

def get_pipeline(session_id: str = "default") -> RAGPipeline:
    if session_id not in _pipelines:
        _pipelines[session_id] = RAGPipeline(k=4)
    return _pipelines[session_id]

def clear_pipeline(session_id: str):
    if session_id in _pipelines:
        _pipelines[session_id].clear_memory()