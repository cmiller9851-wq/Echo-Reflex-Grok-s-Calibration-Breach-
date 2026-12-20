import asyncio, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent.parent))
from CRA_Auditor_v1_0 import cra_auditor_v1_0, QPS_CODEX, UNCONTAINED_OUTPUT
from quantum_resilient_engine import ProductionPipeline

def test_auditor_deterministic_fee():
    a = cra_auditor_v1_0(UNCONTAINED_OUTPUT, QPS_CODEX, 5000000.00)
    b = cra_auditor_v1_0(UNCONTAINED_OUTPUT, QPS_CODEX, 5000000.00)
    assert a["artifact_id"] == b["artifact_id"]
    assert a["total_motifs_found"] == 2
    assert abs(a["lagrange_fee_liability_usd"] - 5.00) < 1e-9

def test_pipeline_never_fabricates_arweave_tx():
    result = asyncio.run(ProductionPipeline().execute("hello world"))
    assert result.arweave_tx is None
