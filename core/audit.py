"""Small audit-event abstraction; stores structured events in append-only JSONL."""
import json
from datetime import datetime,timezone
from pathlib import Path

def write_event(event, actor_id=None, entity_type=None, entity_id=None, details=None, path="instance/audit.jsonl"):
    target=Path(path); target.parent.mkdir(parents=True,exist_ok=True)
    record={"timestamp":datetime.now(timezone.utc).isoformat(),"event":event,"actor_id":actor_id,"entity_type":entity_type,"entity_id":entity_id,"details":details or {}}
    with target.open("a",encoding="utf-8") as stream: stream.write(json.dumps(record,default=str)+"\n")
    return record
