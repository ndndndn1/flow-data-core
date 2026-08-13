from __future__ import annotations

import uuid
from typing import Any

SCHEMA_VERSION = "1.0.0"


def op_data_core(data):
    records = data.get("records", [])
    fields = sorted({key for row in records for key in row})
    return {"records": len(records), "fields": fields}
def op_workflow_core(data):
    steps = data.get("steps", [])
    return {"step_count": len(steps), "ordered_steps": [s.get("id") for s in steps]}


OPERATIONS = {
    "data-core": op_data_core,
    "workflow-core": op_workflow_core
}


def dispatch(envelope: dict[str, Any]) -> dict[str, Any]:
    module = envelope.get("module")
    if module not in OPERATIONS:
        raise ValueError(f"unknown module: {module}")
    run_id = str(envelope.get("run_id") or uuid.uuid4())
    output = OPERATIONS[module](envelope.get("input") or {})
    return {
        "schema_version": SCHEMA_VERSION,
        "run_id": run_id,
        "module": module,
        "output": output,
        "lineage": {"run_id": run_id, "module": module},
    }
