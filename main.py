from src.departments import software_engineering, information_technology, data_science, electronic, telecommunication
from src.faculty_members import chairperson, professors, director, staff
from src.students import student
from src.department_staff import library_inc, lab_incharge
from src.utils import helpers

class FacultyManagementSystem:
    def __init__(self):
        self.departments = {
            "Software Engineering": software_engineering.get_department(),
            "Information Technology": information_technology.get_department(),
            "Data Science": data_science.get_department(),
            "Electronics": electronic.get_department(),
            "Telecommunication": telecommunication.get_department()
        }
        self.faculty = [chairperson.get_chairperson(), director.get_director()] + professors.get_professors()
        self.staff = staff.get_staff()
        self.students = student.get_students()
        self.rooms = [library_inc.get_library(), lab_incharge.get_lab()]

    def show_departments(self):
        helpers.print_list("Departments", list(self.departments.keys()))

    def show_faculty(self):
        print("\nFaculty Members:")
        for f in self.faculty:
            print(f" - {f['name']} ({f['role']}) - {f['department']}")
            
    def show_students(self):
        print("\nStudents:")
        for s in self.students:
            print(f" - {s['name']} ({s['year']}) - {s['department']}")

    def show_staff(self):
        print("\nStaff:")
        for st in self.staff:
            print(f" - {st['name']} ({st['role']}) - {st['department']}")

    def show_rooms(self):
        print("\nRooms:")
        for r in self.rooms:
            print(f" - {r['name']} ({r['capacity']} seats) - {r['department']}")

    def department_details(self):
        dept = input("Enter department name: ")
        if dept in self.departments:
            print(f"\n--- {dept} Department Details ---")
            for f in self.faculty:
                if f["department"] == dept:
                    print(" Faculty:", f["name"], "-", f["role"])
            for s in self.students:
                if s["department"] == dept:
                    print(" Student:", s["name"], "-", s["year"])
            for st in self.staff:
                if st["department"] == dept:
                    print(" Staff:", st["name"], "-", st["role"])
            for r in self.rooms:
                if r["department"] == dept:
                    print(" Room:", r["name"], "-", r["capacity"])
        else:
            print("❌ Department not found!")
            
    def menu(self):
        while True:
            print("\n===== Faculty Management System =====")
            print("1. Show Departments")
            print("2. Show Faculty")
            print("3. Show Students")
            print("4. Show Staff")
            print("5. Show Rooms")
            print("6. Department Details")
            print("7. Exit")
            choice = input("Enter choice: ")

            if choice == "1":
                self.show_departments()
            elif choice == "2":
                self.show_faculty()
            elif choice == "3":
                self.show_students()
            elif choice == "4":
                self.show_staff()
            elif choice == "5":
                self.show_rooms()
            elif choice == "6":
                self.department_details()
            elif choice == "7":
                print("Goodbye!")
                break
            else:
                print("Invalid choice!")

if __name__ == "__main__":
    fms = FacultyManagementSystem()
    fms.menu()
