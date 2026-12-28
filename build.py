"""Compile the research note. No online packages or system fonts required."""
from pathlib import Path
import typst
here=Path(__file__).resolve().parent
f=here/'rank-57.typ'
try:
    doc,warnings=typst.compile_with_warnings(str(f),root=str(here))
    f.with_suffix('.pdf').write_bytes(doc)
    print(len(doc),'bytes')
    for w in warnings[:10]:print(w)
except Exception as exc:
    print(getattr(exc,'diagnostic',str(exc))[:1600])
    raise SystemExit(1)
