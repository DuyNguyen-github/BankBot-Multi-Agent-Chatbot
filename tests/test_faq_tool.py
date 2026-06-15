from rag.vector_store import VectorStore
from tools.faq_tool import make_faq_tool


def test_faq_tool_basic(tmp_path):
    vs = VectorStore(path=str(tmp_path / "vdb"))
    # ingest small sample
    ids = ["1"]
    docs = ["Question: What is bank hours? Answer: 9-5. Class: general."]
    metas = [{"Question": "What is bank hours?", "Answer": "9-5", "Class": "general"}]
    vs.add(ids=ids, documents=docs, metadatas=metas)
    tool = make_faq_tool(vs)
    res = tool.func("bank hours")
    assert res["source"] == "Bank FAQ Knowledge Base"
    assert res["context"]
