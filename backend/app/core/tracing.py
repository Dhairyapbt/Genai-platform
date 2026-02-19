import uuid
import time
from contextlib import contextmanager

@contextmanager
def trace_span(name: str, trace_id: str):
    start = time.time()
    try:
        yield
    finally:
        duration = (time.time() - start) * 1000
        print(f"[TRACE] {trace_id} | {name} | {duration:.2f} ms")
