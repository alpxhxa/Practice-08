from db import get_connection


def create_procedure():
    with get_connection() as conn:
        with conn.cursor() as cur:

            cur.execute("""
                CREATE OR REPLACE PROCEDURE bulk_upsert_users(
                    p_names TEXT[],
                    p_surnames TEXT[],
                    p_phones TEXT[]
                )
                LANGUAGE plpgsql
                AS $$
                DECLARE
                    i INT;
                    invalid_data TEXT[] := ARRAY[]::TEXT[];
                BEGIN
                    FOR i IN 1..array_length(p_names, 1) LOOP

                        -- проверка номера (только цифры, длина 10-15)
                        IF p_phones[i] !~ '^[0-9]{10,15}$' THEN
                            invalid_data := array_append(
                                invalid_data,
                                p_names[i] || ' ' || p_surnames[i] || ' -> ' || p_phones[i]
                            );

                        ELSE
                            -- upsert логика
                            IF EXISTS (
                                SELECT 1 FROM phonebook
                                WHERE name = p_names[i] AND surname = p_surnames[i]
                            ) THEN
                                UPDATE phonebook
                                SET phone = p_phones[i]
                                WHERE name = p_names[i] AND surname = p_surnames[i];
                            ELSE
                                INSERT INTO phonebook(name, surname, phone)
                                VALUES (p_names[i], p_surnames[i], p_phones[i]);
                            END IF;
                        END IF;

                    END LOOP;

                    -- вывод неправильных данных
                    RAISE NOTICE 'Invalid data: %', invalid_data;

                END;
                $$;
            """)

            print("Bulk procedure created")

def call_bulk():
    with get_connection() as conn:
        with conn.cursor() as cur:

            names = ["Alex", "John", "BadUser"]
            surnames = ["Ivanov", "Doe", "Test"]
            phones = ["87071234567", "123", "abcdef"]  # 2 ошибки

            cur.execute(
                "CALL bulk_upsert_users(%s, %s, %s);",
                (names, surnames, phones)
            )

            print("Bulk insert done")


if __name__ == "__main__":
    create_procedure()
    call_bulk()