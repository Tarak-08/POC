import os
import psycopg2

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

connection = psycopg2.connect(
    host=os.getenv("DB_HOST", "localhost"),
    database=os.getenv("DB_NAME", "postgres"),
    user=os.getenv("DB_USER", "postgres"),
    password=os.getenv("DB_PASSWORD", "root"),
    port=os.getenv("DB_PORT", "5432")
)

cursor = connection.cursor()

# Get all tables
cursor.execute("""
    SELECT table_name
    FROM information_schema.tables
    WHERE table_schema = 'public'
    AND table_type = 'BASE TABLE';
""")

tables = cursor.fetchall()

for table in tables:
    table_name = table[0]

    print("\n==============================")
    print("TABLE:", table_name)
    print("==============================")

    # 1. Number of columns
    cursor.execute("""
        SELECT COUNT(*)
        FROM information_schema.columns
        WHERE table_schema = 'public'
        AND table_name = %s;
    """, (table_name,))

    print("Number of columns:", cursor.fetchone()[0])

    # 2. Number of rows
    cursor.execute(f'SELECT COUNT(*) FROM "{table_name}";')

    print("Number of rows:", cursor.fetchone()[0])

    # 3. Column schema
    cursor.execute("""
        SELECT column_name, data_type, is_nullable
        FROM information_schema.columns
        WHERE table_schema = 'public'
        AND table_name = %s
        ORDER BY ordinal_position;
    """, (table_name,))

    print("\nSchema:")

    for column in cursor.fetchall():
        print(
            "Column:", column[0],
            "| Type:", column[1],
            "| Nullable:", column[2]
        )

cursor.close()
connection.close()