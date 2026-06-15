"""Ingest CSV FAQ into the local ChromaDB vector store."""
from pathlib import Path
import pandas as pd
from rag.vector_store import VectorStore
import logging

logger = logging.getLogger(__name__)


def ingest_faq(csv_path: str | Path, vs: VectorStore | None = None):
    csv_path = Path(csv_path)
    if vs is None:
        vs = VectorStore(path=str(Path("vector_db")))

    df = pd.read_csv(csv_path)
    # Build combined_text same as notebook
    df["combined_text"] = (
        "Question: " + df["Question"].astype(str) + ". " +
        "Answer: " + df["Answer"].astype(str) + ". " +
        "Class: " + df["Class"].astype(str) + ". "
    )

    ids = df.index.astype(str).tolist()
    docs = df["combined_text"].tolist()
    metadatas = df.to_dict(orient="records")

    vs.add(ids=ids, documents=docs, metadatas=metadatas)
    logger.info("Ingested %s FAQ rows", len(docs))


if __name__ == "__main__":
    import os

    logging.basicConfig(level=logging.INFO)
    data_file = Path(__file__).resolve().parents[1] / "data" / "BankFAQs.csv"
    ingest_faq(data_file)
