from db import get_connection


def create_procedure():
    with get_connection() as conn:
        with conn.cursor() as cur:

            cur.execute("""
                CREATE OR REPLACE PROCEDURE delete_user(
                    p_name TEXT,
                    p_surname TEXT,
                    p_phone TEXT
                )
                LANGUAGE plpgsql
                AS $$
                BEGIN
                    -- удаление по имени и фамилии
                    IF p_name IS NOT NULL AND p_surname IS NOT NULL THEN
                        DELETE FROM phonebook
                        WHERE name = p_name AND surname = p_surname;

                    -- удаление по телефону
                    ELSIF p_phone IS NOT NULL THEN
                        DELETE FROM phonebook
                        WHERE phone = p_phone;

                    ELSE
                        RAISE NOTICE 'No valid input provided';
                    END IF;
                END;
                $$;
            """)

            print("Delete procedure created")


def call_delete(name=None, surname=None, phone=None):
    with get_connection() as conn:
        with conn.cursor() as cur:

            cur.execute(
                "CALL delete_user(%s, %s, %s);",
                (name, surname, phone)
            )

            print("Delete executed")


if __name__ == "__main__":
    create_procedure()

    print("Choose delete method:")
    print("1 - by name & surname")
    print("2 - by phone")

    choice = input("Your choice: ")

    if choice == "1":
        name = input("Name: ")
        surname = input("Surname: ")
        call_delete(name=name, surname=surname)

    elif choice == "2":
        phone = input("Phone: ")
        call_delete(phone=phone)

    else:
        print("Invalid choice")