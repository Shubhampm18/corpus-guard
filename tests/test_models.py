from corpusguard.models.document import Document, DocumentVersion
from corpusguard.models.clause import Clause

def test_table_names():
    assert Document.__tablename__ == "documents"
    assert DocumentVersion.__tablename__ == "document_versions"

def test_version_has_required_columns():
    cols = {c.name for c in DocumentVersion.__table__.columns}
    assert {"id", "document_id", "version_no", "content_hash","status"}<= cols

def test_clause_table():
    assert Clause.__tablename__ == "clauses"

def test_embedding_dimension_matches_bge_m3():
    col = Clause.__table__.columns["embedding"]
    assert col.type.dim == 1024