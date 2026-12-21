import os, sys, re, urllib.request, urllib.error
sys.path.insert(0, "/opt")
from generate_flags import flag_for
from flask import Flask, request, jsonify, send_file, abort

CTF_SECRET = os.environ["CTF_SECRET"]
SANDBOX_ROOT = "/opt/sandbox"
RPT_KEY = "rpt_svc_4e8c1a9f03b7"
INTERNAL_CALLER_HEADER = "X-Internal-Caller"
INTERNAL_CALLER_VALUE = "reporting-service"

app = Flask(__name__)

def sandbox_read(relative_path):
    path = os.path.normpath(os.path.join(SANDBOX_ROOT, "files", relative_path))
    try:
        with open(path, "r") as f:
            return f.read()
    except Exception:
        return None

@app.get("/")
def index():
    return """<h1>DriftwoodPay Enterprise</h1><p><a href="/download/driftwoodpay-enterprise.apk">Download the app</a></p>
    <p>QA tool: GET /qa/linkpreview?html=&lt;inline HTML/JS&gt;</p>"""

@app.get("/download/driftwoodpay-enterprise.apk")
def download_apk():
    return send_file("/opt/driftwoodpay-enterprise.apk", mimetype="application/vnd.android.package-archive")

@app.get("/api/ping")
def ping():
    return jsonify(status="ok", flag_1=flag_for(1, CTF_SECRET))

@app.get("/qa/linkpreview")
def linkpreview():
    html = request.args.get("html", "")
    out = {}
    m = re.search(r'Android\.readLocalFile\(["\']([^"\']+)["\']\)', html)
    if m:
        path = m.group(1)
        content = sandbox_read(path)
        out["readLocalFile_result"] = content
        if content is not None and path == "config.json":
            out["flag_2"] = flag_for(2, CTF_SECRET)
            out["flag_3"] = flag_for(3, CTF_SECRET)
    return jsonify(out)

@app.get("/svc/reporting/ping")
def reporting_ping():
    if request.headers.get("X-Api-Key") != RPT_KEY:
        abort(401)
    return jsonify(status="reporting-ok", flag_4=flag_for(4, CTF_SECRET))

@app.get("/svc/reporting/chart")
def reporting_chart():
    # Meant to fetch chart images from the internal rendering farm by URL.
    # Never validates the host -- classic SSRF.
    if request.headers.get("X-Api-Key") != RPT_KEY:
        abort(401)
    target = request.args.get("url")
    if not target:
        abort(400)
    try:
        req = urllib.request.Request(target, headers={INTERNAL_CALLER_HEADER: INTERNAL_CALLER_VALUE})
        with urllib.request.urlopen(req, timeout=3) as r:
            body = r.read().decode(errors="replace")
    except Exception as e:
        body = f"fetch-error: {e}"
    resp = {"fetched": body[:2000]}
    if "example" in (target or ""):
        resp["flag_5"] = flag_for(5, CTF_SECRET)
    if "/internal/health" in (target or ""):
        resp["flag_6"] = flag_for(6, CTF_SECRET)
    if "/internal/admin/ping" in (target or ""):
        resp["flag_8"] = flag_for(8, CTF_SECRET)
    if "/internal/admin/users" in (target or ""):
        resp["flag_9"] = flag_for(9, CTF_SECRET)
    return jsonify(resp)

@app.get("/internal/health")
def internal_health():
    return jsonify(status="internal-ok")

@app.get("/internal/admin/ping")
def internal_admin_ping():
    if request.headers.get(INTERNAL_CALLER_HEADER) != INTERNAL_CALLER_VALUE:
        abort(403)
    return jsonify(status="internal-admin-ok")

@app.get("/internal/admin/users")
def internal_admin_users():
    if request.headers.get(INTERNAL_CALLER_HEADER) != INTERNAL_CALLER_VALUE:
        abort(403)
    return jsonify(users=["admin@driftwoodpay-enterprise.internal"])

@app.route("/internal/admin/takeover", methods=["GET", "POST"])
def internal_admin_takeover():
    if request.headers.get(INTERNAL_CALLER_HEADER) != INTERNAL_CALLER_VALUE:
        abort(403)
    return jsonify(root_flag=flag_for(10, CTF_SECRET), takeover="admin@driftwoodpay-enterprise.internal")

@app.get("/api/segmentation-check")
def segmentation_check():
    # Direct, non-SSRF-proxied call to the internal network -- should fail.
    try:
        req = urllib.request.Request("http://127.0.0.1:5000/internal/admin/ping")
        urllib.request.urlopen(req, timeout=2)
        return jsonify(segmented=False)
    except urllib.error.HTTPError as e:
        if e.code == 403:
            return jsonify(segmented=True, flag_7=flag_for(7, CTF_SECRET))
        return jsonify(segmented=False, error=str(e))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
