from db import get_connection


def create_procedure():
    with get_connection() as conn:
        with conn.cursor() as cur:

            cur.execute("""
                CREATE OR REPLACE PROCEDURE upsert_user(
                    p_name TEXT,
                    p_surname TEXT,
                    p_phone TEXT
                )
                LANGUAGE plpgsql
                AS $$
                BEGIN
                    -- если пользователь существует → обновляем
                    IF EXISTS (
                        SELECT 1 FROM phonebook
                        WHERE name = p_name AND surname = p_surname
                    ) THEN
                        UPDATE phonebook
                        SET phone = p_phone
                        WHERE name = p_name AND surname = p_surname;

                    -- иначе вставляем
                    ELSE
                        INSERT INTO phonebook(name, surname, phone)
                        VALUES (p_name, p_surname, p_phone);
                    END IF;
                END;
                $$;
            """)

            print("Procedure created")


def call_procedure(name, surname, phone):
    with get_connection() as conn:
        with conn.cursor() as cur:

            cur.execute("CALL upsert_user(%s, %s, %s);", (name, surname, phone))
            print("Done!")


if __name__ == "__main__":
    create_procedure()

    name = input("Name: ")
    surname = input("Surname: ")
    phone = input("Phone: ")

    call_procedure(name, surname, phone)