from django.db import connection
from datetime import datetime, date
from decimal import Decimal
import logging

logger = logging.getLogger(__name__)

# =======================
# CONNECTION DEBUG
# =======================
def print_connection_info(tag=""):
    conn = connection.connection  # actual DB connection
    print(f"\n[{tag}] CONNECTION OBJECT: {conn}")
    print(f"[{tag}] CONNECTION ID: {id(conn)}\n")


# =======================
# SAFE SERIALIZER
# =======================
def safe_serialize(value):
    if isinstance(value, (datetime, date)):
        return value.isoformat()
    elif isinstance(value, Decimal):
        return float(value)
    elif isinstance(value, bytes):
        return value.decode('utf-8', errors='ignore')
    return value


# =======================
# CREATE
# =======================
def CREATE(db, table, values):
    try:
        print_connection_info("BEFORE CREATE")

        cols = ", ".join(values.keys())
        placeholders = ", ".join(["%s"] * len(values))
        query = f"INSERT INTO {table} ({cols}) VALUES ({placeholders})"

        with connection.cursor() as cursor:
            cursor.execute(query, tuple(values.values()))

        print_connection_info("AFTER CREATE")

        return {"message": "Record Created Successfully"}

    except Exception as e:
        return {"error": str(e)}


# =======================
# READ
# =======================
def READ(db, table, conditions=None, columns="*", orderBy=None):
    try:
        print_connection_info("BEFORE READ")

        query = f"SELECT {columns} FROM {table}"
        params = []

        if conditions:
            where_clause = " AND ".join(f"{col}=%s" for col in conditions)
            query += f" WHERE {where_clause}"
            params = list(conditions.values())

        if orderBy:
            query += f" ORDER BY {orderBy}"

        with connection.cursor() as cursor:
            cursor.execute(query, params)
            rows = cursor.fetchall()
            columns = [col[0] for col in cursor.description]

        print_connection_info("AFTER READ")

        data = [
            {col: safe_serialize(val) for col, val in zip(columns, row)}
            for row in rows
        ]

        return {"data": data}

    except Exception as e:
        return {"error": str(e)}


# =======================
# UPDATE
# =======================
def UPDATE(db, table, updates, conditions):
    try:
        print_connection_info("BEFORE UPDATE")

        updates = dict(updates or {})
        conditions = dict(conditions or {})

        IMMUTABLE_FIELDS = {"created_by", "created_date"}
        for field in IMMUTABLE_FIELDS:
            updates.pop(field, None)

        if not updates:
            return {"error": "No valid fields to update"}

        set_clause = ", ".join(f"{col}=%s" for col in updates)
        where_clause = " AND ".join(f"{col}=%s" for col in conditions)

        query = f"UPDATE {table} SET {set_clause} WHERE {where_clause}"

        with connection.cursor() as cursor:
            cursor.execute(
                query,
                tuple(updates.values()) + tuple(conditions.values())
            )

        print_connection_info("AFTER UPDATE")

        return {"message": "Record Updated Successfully"}

    except Exception as e:
        return {"error": str(e)}


# =======================
# DELETE
# =======================
def DELETE(db, table, conditions):
    try:
        print_connection_info("BEFORE DELETE")

        if not conditions:
            return {"error": "Conditions required for delete"}

        where_clause = " AND ".join(f"{col}=%s" for col in conditions)
        query = f"DELETE FROM {table} WHERE {where_clause}"

        with connection.cursor() as cursor:
            cursor.execute(query, tuple(conditions.values()))

        print_connection_info("AFTER DELETE")

        return {"message": "Record Deleted Successfully"}

    except Exception as e:
        return {"error": str(e)}