import db_connect as db

def read_employee_details():
    name = input('Enter employee name: ')
    designation = input('Enter employee designation: ')
    phone_number = input('Enter employee phone_number: ')
    commisssion = input('Enter employee commisssion: ')
    salary = input('Enter employee salary: ')
    years_of_exp = input('Enter employee years_of_exp: ')
    location = input('Enter employee location: ')
    return (name, designation, phone_number, commisssion, salary, years_of_exp, location)

def create_row():
    employee = read_employee_details()
    query = 'insert into employees(name, designation, phone_number, commission, salary, years_of_exp, location) values(%s, %s, %s, %s, %s, %s, %s)'
    connection = db.connect_db()
    cursor = connection.cursor()
    count = cursor.execute(query, employee)
    connection.commit()
    cursor.close()
