import json
import gzip
import base64

class IntermediateRepr:
    def __init__(self, call_graph: dict, metrics: dict, repo_root: str):
        self.call_graph = call_graph
        self.metrics = metrics
        self.repo_root = repo_root

    def to_compressed_string(self) -> str:
        data = {
            "graph": self.call_graph,
            "metrics": self.metrics,
            "root": self.repo_root
        }
        json_str = json.dumps(data, separators=(",", ":"))
        compressed = gzip.compress(json_str.encode())
        return base64.b64encode(compressed).decode()