from db import get_connection

def create_search_function():
    with get_connection() as conn:
        with conn.cursor() as cur:

            cur.execute("""
                CREATE OR REPLACE FUNCTION search_phonebook(pattern TEXT)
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
                    WHERE 
                        p.name ILIKE '%' || pattern || '%'
                        OR p.surname ILIKE '%' || pattern || '%'
                        OR p.phone ILIKE '%' || pattern || '%';
                END;
                $$;
            """)

            print("Search function created")


def search(pattern):
    with get_connection() as conn:
        with conn.cursor() as cur:

            cur.execute("SELECT * FROM search_phonebook(%s);", (pattern,))
            rows = cur.fetchall()

            for row in rows:
                print(row)


if __name__ == "__main__":
    create_search_function()

    pattern = input("Enter search pattern: ")
    search(pattern)