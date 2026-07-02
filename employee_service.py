import pandas as pd 
from logger import log_info
def load_employees(file_name="employees.csv"):
    log_info(f"Loading employee data from {file_name}")
    df=pd.read_csv(file_name)
    return df

def count_employess(file_name="employees.csv"):
    df=load_employees(file_name)
    total_employess=len(df)
    return total_employess

def employee_with_higest_salaery(file_name="employess.csv"):
    df=load_employees(file_name)
    higset_paid_employee=df.loc[df["salary"].idxmax()]
    return higset_paid_employee

def employee_with_lowest_salary(file_name="employees.csv"):
    df=load_employees(file_name)
    lowest_paid_employee=df.loc[df["salary"].idxmin()]
    return lowest_paid_employee
def average_salary(file_name="employees.csv"):
    df=load_employees(file_name)
    average_sal=df["salary"].mean()
    return average_sal
