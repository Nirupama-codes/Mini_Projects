import mysql.connector

# Database Connection
def connect_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="CollegeDB"
    )


# Create Database and Table
def create_database():

    con = mysql.connector.connect(
        host="localhost",
        user="root",
        password="root"
    )

    cur = con.cursor()

    cur.execute("CREATE DATABASE IF NOT EXISTS CollegeDB")

    cur.close()
    con.close()

    con = connect_db()
    cur = con.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS Students (
            student_id INT PRIMARY KEY AUTO_INCREMENT,
            name VARCHAR(100),
            age INT,
            gender VARCHAR(10),
            course VARCHAR(50),
            mobile VARCHAR(15),
            email VARCHAR(100),
            city VARCHAR(50)
        )
    """)

    con.commit()
    cur.close()
    con.close()

    print("Database and Table Created Successfully!")


# 1. Register New Student
def register_student():

    con = connect_db()
    cur = con.cursor()

    print("\n--- Student Registration ---")

    name = input("Enter Student Name:")
    age = int(input("Enter Age:"))
    gender = input("Enter Gender:")
    course = input("Enter Course:")
    mobile = input("Enter Mobile:")
    email = input("Enter Email:")
    city = input("Enter City:")

    query = """
        INSERT INTO Students
        (name, age, gender, course, mobile, email, city)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    """

    values = (name, age, gender, course, mobile, email, city)

    cur.execute(query, values)
    con.commit()

    print("Student Registered Successfully!")
    print("Student ID:", cur.lastrowid)

    cur.close()
    con.close()


# 2. Display All Students
def display_students():

    con = connect_db()
    cur = con.cursor()

    cur.execute("SELECT * FROM Students")

    records = cur.fetchall()

    print("\n--- All Student Records ---")

    if not records:
        print("No Student Records Found!")

    for row in records:
        print(row)

    cur.close()
    con.close()


# 3. Search Student by ID
def search_student():

    con = connect_db()
    cur = con.cursor()

    sid = int(input("Enter Student ID: "))

    cur.execute(
        "SELECT * FROM Students WHERE student_id = %s",
        (sid,)
    )

    record = cur.fetchone()

    if record:
        print("\nStudent Details:")
        print(record)
    else:
        print("Student Not Found!")

    cur.close()
    con.close()


# 4. Update Student Details
def update_student():

    con = connect_db()
    cur = con.cursor()

    sid = int(input("Enter Student ID to Update: "))

    cur.execute(
        "SELECT * FROM Students WHERE student_id = %s",
        (sid,)
    )

    record = cur.fetchone()

    if record:

        print("Enter New Student Details:")

        name = input("New Name:")
        age = int(input("New Age:"))
        gender = input("New Gender:")
        course = input("New Course:")
        mobile = input("New Mobile:")
        email = input("New Email:")
        city = input("New City:")

        query = """
            UPDATE Students
            SET name=%s, age=%s, gender=%s,
                course=%s, mobile=%s, email=%s, city=%s
            WHERE student_id=%s
        """

        values = (
            name, age, gender, course,
            mobile, email, city, sid
        )

        cur.execute(query, values)
        con.commit()

        print("Student Details Updated Successfully!")

    else:
        print("Student Not Found!")

    cur.close()
    con.close()


# 5. Delete Student
def delete_student():

    con = connect_db()
    cur = con.cursor()

    sid = int(input("Enter Student ID to Delete:"))

    cur.execute(
        "SELECT * FROM Students WHERE student_id = %s",
        (sid,)
    )

    record = cur.fetchone()

    if record:

        confirm = input("Are you sure? (yes/no):")

        if confirm.lower() == "yes":

            cur.execute(
                "DELETE FROM Students WHERE student_id = %s",
                (sid,)
            )

            con.commit()

            print("Student Deleted Successfully!")

        else:
            print("Deletion Cancelled!")

    else:
        print("Student Not Found!")

    cur.close()
    con.close()


# Main Menu
def main():

    create_database()

    while True:

        print("\n================================")
        print("   STUDENT REGISTRATION SYSTEM")
        print("================================")
        print("1. Register New Student")
        print("2. Display All Students")
        print("3. Search Student by ID")
        print("4. Update Student Details")
        print("5. Delete Student Record")
        print("6. Exit")

        choice = input("Enter Your Choice:")

        if choice == "1":
            register_student()

        elif choice == "2":
            display_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            update_student()

        elif choice == "5":
            delete_student()

        elif choice == "6":
            print("Thank You for Using Student Registration System!")
            break

        else:
            print("Invalid Choice! Please Try Again.")


# Start Project
if __name__ == "__main__":
    try:
        main()

    except mysql.connector.Error as err:
        print("Database Error:", err)

    except ValueError:
        print("Please Enter a Valid Number!")


        