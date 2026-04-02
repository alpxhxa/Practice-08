from db import get_connection

def insert_data(name, surname, phone):
    
    with get_connection() as conn:
        with conn.cursor() as cur:

            cur.execute("INSERT INTO phonebook (name, surname, phone) VALUES (%s, %s, %s);",
                (name, surname, phone)
            );

            print("Data Added")


if __name__ == "__main__":

    name = input("Name: ")
    surname = input("Surname: ")
    phone = input("Phone: ")
    insert_data(name,surname,phone)