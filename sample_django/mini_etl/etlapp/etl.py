import csv
from .models import StudentRaw, StudentClean

def run_etl():

    with open("students.csv", newline='') as csvfile:
        reader = csv.DictReader(csvfile)

        for row in reader:

            # EXTRACT
            raw = StudentRaw.objects.create(
                student_id=row['id'],
                name=row['name'],
                course=row['course']
            )

            # TRANSFORM (clean missing values)
            name = row['name'] if row['name'] else "Unknown"
            course = row['course'] if row['course'] else "Undeclared"

            # LOAD
            StudentClean.objects.create(
                student_id=row['id'],
                name=name,
                course=course
            )