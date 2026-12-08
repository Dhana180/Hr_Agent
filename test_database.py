from database import create_tables,save_job,get_job

create_tables()

job_id=save_job(
    "Python Developer",
    """
    Required Skills:
    Python,Django,REST API,Mysql.

    Experience;
    Minimum 2 Years.
    """
)

print("Job Saved Successfully.")

job=get_job(job_id)
print("Saved Job Details:")
print(job)