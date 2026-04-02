from db import get_connection


def create_function():
    with get_connection() as conn:
        with conn.cursor() as cur:

            cur.execute("""
                CREATE OR REPLACE FUNCTION get_phonebook_paginated(
                    p_limit INT,
                    p_offset INT
                )
                RETURNS TABLE (
                    id INT,
                    name TEXT,
                    surname TEXT,
                    phone TEXT
                )
                LANGUAGE plpgsql
                AS $$
                BEGIN
                    RETURN QUERY
                    SELECT p.id, p.name, p.surname, p.phone
                    FROM phonebook p
                    ORDER BY p.id
                    LIMIT p_limit
                    OFFSET p_offset;
                END;
                $$;
            """)

            print("Pagination function created")


def get_page(limit, offset):
    with get_connection() as conn:
        with conn.cursor() as cur:

            cur.execute(
                "SELECT * FROM get_phonebook_paginated(%s, %s);",
                (limit, offset)
            )

            rows = cur.fetchall()

            for row in rows:
                print(row)


if __name__ == "__main__":
    create_function()

    limit = int(input("Limit: "))
    offset = int(input("Offset: "))

    get_page(limit, offset)