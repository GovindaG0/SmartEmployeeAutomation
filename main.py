from employee_service import load_employees
from report_generator import genrate_report
from email_service import send_report
from logger import log_info, log_error


def main():
    while True:
        print("\n======== Employee Automation ========")
        print("1. Load Employees")
        print("2. Generate Report")
        print("3. Send Email")
        print("4. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            try:
                df = load_employees()
                print("\nEmployees Loaded Successfully!")
                print(df)

                log_info("Employees loaded successfully.")

            except Exception as e:
                print("Error:", e)
                log_error(str(e))

        elif choice == "2":
            try:
                report = genrate_report()

                with open("report.txt", "w") as file:
                    file.write(report)

                print("\nReport Generated Successfully!")
                print(report)

                log_info("Report generated successfully.")

            except Exception as e:
                print("Error:", e)
                log_error(str(e))

        elif choice == "3":
            try:
                # sender = input("Enter Sender Email: ")
                # password = input("Enter App Password: ")
                # receiver = input("Enter Receiver Email: ")

                # send_report(sender, password, receiver)
                send_report()

                log_info("Email sent successfully.")

            except Exception as e:
                print("Error:", e)
                log_error(str(e))

        elif choice == "4":
            print("\nThank you for using Employee Automation!")
            log_info("Application closed.")
            break

        else:
            print("\nInvalid choice. Please try again.")


if __name__ == "__main__":
    main()