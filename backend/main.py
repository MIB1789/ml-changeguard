"""Deterministic demo API for ML ChangeGuard. Synthetic fixture only."""
from http.server import BaseHTTPRequestHandler, HTTPServer
import json

REPORT = {
 "task_id": "MCG-014", "status": "ready_for_review", "synthetic": True,
 "analyst": {"missing_rate": 0.021, "duplicate_rate": 0.003, "rows": 10000, "group_shift": "new_customers"},
 "data_engineer": {"mapped_fields": 8, "total_fields": 8, "normalized_fields": ["channel"], "rows_flagged": 210},
 "ml_engineer": {"baseline_roc_auc": 0.81, "candidate_roc_auc": 0.84, "baseline_new_customer_recall": 0.72, "candidate_new_customer_recall": 0.61},
 "recommendation": "Review channel completeness before connecting the source.",
}

def build_report():
    """Return an isolated copy of the bundled synthetic scenario."""
    return json.loads(json.dumps(REPORT))

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path not in ("/api/health", "/api/report"):
            self.send_error(404); return
        body = {"ok": True} if self.path == "/api/health" else build_report()
        data = json.dumps(body).encode()
        self.send_response(200); self.send_header("Content-Type", "application/json")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Content-Length", str(len(data))); self.end_headers(); self.wfile.write(data)

if __name__ == "__main__":
    HTTPServer(("127.0.0.1", 8000), Handler).serve_forever()
