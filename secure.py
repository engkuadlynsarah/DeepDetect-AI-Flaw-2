# Flaw 2: Secure BOLA/IDOR Implementation
# Educational demonstration using dummy data only.

from flask import Flask, jsonify, abort

app = Flask(__name__)

# Simulated authenticated user
current_user = {
    "id": 101,
    "tenant_id": 1
}

# Dummy forensic reports
reports = {
    9102: {
        "report_id": 9102,
        "owner_id": 101,
        "tenant_id": 1,
        "content": "Forensic Report A"
    },
    9103: {
        "report_id": 9103,
        "owner_id": 102,
        "tenant_id": 2,
        "content": "Confidential Forensic Report B"
    }
}

@app.route("/api/v1/forensics/report/<int:report_id>",
           methods=["GET"])
def get_report(report_id):
    report = reports.get(report_id)

    if report is None:
        abort(404)

    # Verify tenant
    if report["tenant_id"] != current_user["tenant_id"]:
        abort(403)

    # Verify ownership or assigned permission
    if report["owner_id"] != current_user["id"]:
        if current_user["id"] not in report.get("allowed_users", []):
            abort(403)

    return jsonify(report)

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
