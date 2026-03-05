import sqlite3

class NamesDatabase:
    def __init__(self, db_name='names.db'):
        self.db_name = db_name
        self.create_table()

    def create_table(self):
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS names (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL
            )
        ''')
        conn.commit()
        conn.close()

    def add_name(self, name):
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        cursor.execute('INSERT INTO names (name) VALUES (?)', (name,))
        conn.commit()
        conn.close()

    def get_all_names(self):
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        cursor.execute('SELECT name FROM names ORDER BY id')
        names = [row[0] for row in cursor.fetchall()]
        conn.close()
        return names

    def print_names(self):
        names = self.get_all_names()
        print("Names in database:")
        for name in names:
            print(name)
        print()