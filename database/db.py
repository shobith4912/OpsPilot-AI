import sqlite3
from utils.business_rules import get_department
DATABASE_NAME = "opspilot.db"


# ====================================================
# Database Connection
# ====================================================

def get_connection():
    """
    Creates and returns a SQLite connection.
    """
    return sqlite3.connect(DATABASE_NAME)


# ====================================================
# Database Initialization
# ====================================================

def initialize_database():
    """
    Creates the requests table if it doesn't exist.
    """

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS requests (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            customer_request TEXT,

            intent TEXT,

            urgency TEXT,

            confidence INTEGER,

            department TEXT,

            workflow TEXT,

            ticket_id TEXT,

            status TEXT,

            decision_status TEXT,

            review_status TEXT,

            processed_by TEXT,

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

        )
    """)

    conn.commit()
    conn.close()


# ====================================================
# Save Request
# ====================================================

def save_request(
    customer_request,
    analysis,
    workflow=None,
    decision_status="AUTO_PROCESS",
    review_status="COMPLETED",
    processed_by="AI"
):
    """
    Saves a processed request into SQLite.
    Supports both Auto Process and Human Review.
    """

    conn = get_connection()
    cursor = conn.cursor()

    # ----------------------------------------
    # Determine workflow-related fields
    # ----------------------------------------
    if workflow:

        department = workflow.department
        workflow_name = workflow.workflow
        ticket_id = workflow.ticket_id
        status = workflow.status

    else:

        # Human Review Request
        department = get_department(analysis.intent)
        workflow_name = None
        ticket_id = None
        status = "Pending Review"

    cursor.execute("""
        INSERT INTO requests (

            customer_request,
            intent,
            urgency,
            confidence,
            department,
            workflow,
            ticket_id,
            status,
            decision_status,
            review_status,
            processed_by

        )

        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)

    """, (

        customer_request,
        analysis.intent,
        analysis.urgency,
        analysis.confidence,
        department,
        workflow_name,
        ticket_id,
        status,
        decision_status,
        review_status,
        processed_by

    ))

    conn.commit()
    conn.close()
# ====================================================
# Fetch All Requests
# ====================================================

def fetch_all_requests():
    """
    Returns all requests.
    """

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM requests
        ORDER BY created_at DESC
    """)

    rows = cursor.fetchall()

    conn.close()

    return rows


# ====================================================
# Dashboard Statistics
# ====================================================

def get_total_requests():
    """
    Returns total number of requests.
    """

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT COUNT(*) FROM requests"
    )

    total = cursor.fetchone()[0]

    conn.close()

    return total


def get_intent_statistics():
    """
    Returns request count grouped by intent.
    """

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT intent,
               COUNT(*)
        FROM requests
        GROUP BY intent
    """)

    rows = cursor.fetchall()

    conn.close()

    return rows


def get_urgency_statistics():
    """
    Returns request count grouped by urgency.
    """

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT urgency,
               COUNT(*)
        FROM requests
        GROUP BY urgency
    """)

    rows = cursor.fetchall()

    conn.close()

    return rows


def get_department_statistics():
    """
    Returns request count grouped by department.
    """

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT department,
               COUNT(*)
        FROM requests
        GROUP BY department
    """)

    rows = cursor.fetchall()

    conn.close()

    return rows


def get_recent_requests(limit=10):
    """
    Returns the most recent requests.
    """

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            ticket_id,
            intent,
            department,
            status,
            created_at

        FROM requests

        ORDER BY created_at DESC

        LIMIT ?
    """, (limit,))

    rows = cursor.fetchall()

    conn.close()

    return rows

def get_pending_reviews():
    """
    Returns all requests waiting for human review.
    """

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT
        id,
        customer_request,
        intent,
        urgency,
        confidence,
        department,
        created_at

    FROM requests

    WHERE review_status = 'PENDING'

    ORDER BY created_at DESC
""")

    rows = cursor.fetchall()

    conn.close()

    return rows

# ====================================================
# Dashboard Counters
# ====================================================

def get_auto_processed_count():
    """
    Returns the number of automatically processed requests.
    """

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT COUNT(*)
        FROM requests
        WHERE decision_status = 'AUTO_PROCESS'
    """)

    count = cursor.fetchone()[0]

    conn.close()

    return count


def get_pending_review_count():
    """
    Returns the number of requests waiting for human review.
    """

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT COUNT(*)
        FROM requests
        WHERE review_status = 'PENDING'
    """)

    count = cursor.fetchone()[0]

    conn.close()

    return count


def get_human_reviewed_count():
    """
    Returns the number of requests reviewed by a human.
    """

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT COUNT(*)
        FROM requests
        WHERE review_status = 'REVIEWED'
    """)

    count = cursor.fetchone()[0]

    conn.close()

    return count
# ====================================================
# Human Review Actions
# ====================================================

def approve_request(request_id):
    """
    Approves a pending request.
    """

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE requests
        SET
            review_status='REVIEWED',
            processed_by='HUMAN',
            status='Approved'
        WHERE id=?
    """, (request_id,))

    conn.commit()
    conn.close()


def reject_request(request_id):
    """
    Rejects a pending request.
    """

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE requests
        SET
            review_status='REVIEWED',
            processed_by='HUMAN',
            status='Rejected',
            decision_status='REJECTED'
        WHERE id=?
    """, (request_id,))

    conn.commit()
    conn.close()