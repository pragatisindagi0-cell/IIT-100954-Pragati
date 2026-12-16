
import pandas as pd
from pandasql import sqldf

# Load CSV file into DataFrame
emp_df = pd.read_csv("emp_hdr.csv")

print("Employee Data:")
print(emp_df)

# A. Employees with salary between 1500 and 2000
query1 = """
SELECT *
FROM emp_df
WHERE sal BETWEEN 1500 AND 2000
ORDER BY sal DESC
"""

result1 = sqldf(query1, locals())

print("\nA. Employees with salary between 1500 and 2000:")
print(result1)


# B. Sort employees by deptno, job and salary
query2 = """
SELECT *
FROM emp_df
ORDER BY deptno ASC, job ASC, sal DESC
"""

result2 = sqldf(query2, locals())

print("\nB. Employees sorted by deptno, job and salary:")
print(result2)


# C. Jobwise employee statistics
query3 = """
SELECT
    job,
    COUNT(*) AS total_employees,
    SUM(sal) AS total_salary,
    AVG(sal) AS average_salary,
    MAX(sal) AS maximum_salary,
    MIN(sal) AS minimum_salary
FROM emp_df
GROUP BY job
"""

result3 = sqldf(query3, locals())

print("\nC. Jobwise Employee Statistics:")
print(result3)
