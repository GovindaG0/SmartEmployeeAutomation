from datetime import datetime
import employee_service as emp 
from logger import log_info 
def genrate_report(file_name="employees.csv"):
    log_info("Generating employee report")
    total_employee=emp.count_employess(file_name)
    higest_paid=emp.employee_with_higest_salaery(file_name)
    lowest_paid=emp.employee_with_lowest_salary(file_name)
    average_sal=emp.average_salary(file_name)

    report = f"""
Employee Report
Generated: {datetime.now().strftime("%d %B %Y")}

----------------------------

Total Employees : {total_employee}

Highest Salary  : {higest_paid['name']} - {higest_paid['salary']}

Lowest Salary   : {lowest_paid['name']} - {lowest_paid['salary']}

Average Salary  : {average_sal:.2f}
"""
    with open("report.txt","w",encoding="utf-8") as file:
        file.write(report)
    return report
