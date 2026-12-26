"""Employee management / HRMS module (sample) — records, transfers, long leave."""
import sqlite3
from flask import Flask, jsonify, render_template, request

app = Flask(__name__)
DB = "employees.db"


def db():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with db() as conn:
        conn.executescript(open("schema.sql").read())
        if conn.execute("SELECT COUNT(*) FROM employees").fetchone()[0] == 0:
            conn.executemany(
                "INSERT INTO employees (name, section, status, joined_on) VALUES (?,?,?,?)",
                [("Demo Employee 1", "Design", "Active", "2025-09-01"),
                 ("Demo Employee 2", "Production", "Long Leave", "2024-06-15"),
                 ("Demo Employee 3", "Quality", "Active", "2025-01-10")],
            )


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/employees")
def list_employees():
    section = request.args.get("section")
    query = "SELECT * FROM employees"
    params = []
    if section:
        query += " WHERE section = ?"; params.append(section)
    with db() as conn:
        return jsonify([dict(r) for r in conn.execute(query, params)])


@app.route("/api/employees", methods=["POST"])
def create_employee():
    data = request.get_json(force=True)
    with db() as conn:
        cur = conn.execute(
            "INSERT INTO employees (name, section, status, joined_on) VALUES (?,?,?,?)",
            (data["name"], data["section"], data.get("status", "Active"), data.get("joined_on")),
        )
        emp_id = cur.lastrowid
    return jsonify({"id": emp_id}), 201


@app.route("/api/employees/<int:emp_id>/movements", methods=["POST"])
def add_movement(emp_id):
    """Record a transfer / long leave / TRF. History is kept, never overwritten."""
    data = request.get_json(force=True)
    with db() as conn:
        emp = conn.execute("SELECT * FROM employees WHERE id = ?", (emp_id,)).fetchone()
        if emp is None:
            return jsonify({"error": "employee not found"}), 404
        conn.execute(
            "INSERT INTO movements (employee_id, movement_type, from_section, to_section, effective_date, remarks) VALUES (?,?,?,?,?,?)",
            (emp_id, data["movement_type"], emp["section"], data.get("to_section"),
             data.get("effective_date"), data.get("remarks")),
        )
        if data.get("to_section"):
            conn.execute("UPDATE employees SET section = ? WHERE id = ?", (data["to_section"], emp_id))
        if data["movement_type"] == "Long Leave":
            conn.execute("UPDATE employees SET status = 'Long Leave' WHERE id = ?", (emp_id,))
    return jsonify({"ok": True}), 201


@app.route("/api/employees/<int:emp_id>/movements")
def list_movements(emp_id):
    with db() as conn:
        rows = conn.execute(
            "SELECT * FROM movements WHERE employee_id = ? ORDER BY effective_date", (emp_id,))
        return jsonify([dict(r) for r in rows])


if __name__ == "__main__":
    init_db()
    app.run(debug=True)
