import sqlite3

# connect to Database
def get_connection():
    conn=sqlite3.connect("hr_database.db")
    return conn

# Create Tables
def create_tables():
    conn=get_connection()
    cursor=conn.cursor()

    # JD TABLE
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS jobs(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    job_title TEXT,
    job_description TEXT
    )
    """)

    # Candidates Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS candidates(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    candidate_name TEXT,
    resume_text TEXT,
    experience_level TEXT,
    skill_match TEXT,
    recommendation TEXT,
    status TEXT
    )
    """)

    conn.commit()
    conn.close()

# Save JD

def save_job(job_title,job_description):
    conn=get_connection()
    cursor=conn.cursor()
    cursor.execute("""
    INSERT INTO jobs(job_title,job_description)
    VALUES(?,?)
    """,(job_title,job_description))
    conn.commit()
    job_id=cursor.lastrowid
    conn.close()
    return job_id

# Fetch Job
def get_job(job_id):
    conn=get_connection()
    cursor=conn.cursor()
    cursor.execute("SELECT * FROM jobs where id=?",(job_id,))
    job=cursor.fetchone()
    conn.close()
    return job

# Save Candidate
def save_candidate(candidate_name,resume_text,experience_level,skill_match,recommendation,status):
    conn=get_connection()
    cursor=conn.cursor()
    cursor.execute("""
    INSERT INTO candidates(candidate_name,resume_text,experience_level,skill_match,recommendation,status)
    VALUES(?,?,?,?,?,?)
    """,(candidate_name,resume_text,experience_level,skill_match,recommendation,status))
    conn.commit()
    conn.close()

    


