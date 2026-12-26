CREATE TABLE IF NOT EXISTS employees (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    section TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'Active',  -- Active / Long Leave / Transferred
    joined_on TEXT
);
CREATE TABLE IF NOT EXISTS movements (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    employee_id INTEGER NOT NULL REFERENCES employees(id),
    movement_type TEXT NOT NULL,  -- Section Transfer / Satellite Transfer / Long Leave / TRF
    from_section TEXT,
    to_section TEXT,
    effective_date TEXT,
    remarks TEXT
);
