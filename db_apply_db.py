import duckdb
import sqlite3
import os


defaultDatapath = "/data/database/"

class DatabaseManager:
    def __init__(self, duck_db_path=defaultDatapath+"sports.duckdb", sqlite_db_path=defaultDatapath+"sports.sqlite", duck_db_schema=defaultDatapath+"db_duckdb_schema.sql", sqlite_db_schema=defaultDatapath+"db_sqlite_schema.sql"):
        # Define all required db connections objects, their db paths, and their schema files... other things that are needed will be added as the class is built out
        self.duck_db_path = duck_db_path
        self.duck_db_schema = duck_db_schema
        self.sqlite_db_path = sqlite_db_path
        self.sqlite_db_schema = sqlite_db_schema

        self.duck = None
        self.sql = None
        self.init_database()

    def init_database(self):
    
        # connect all required db connections
        self.duck = duckdb.connect(self.duck_db_path)
        self.sql = sqlite3.connect(self.sqlite_db_path)

        # Run all CREATE TABLE commands for all required DBs
        with open(self.duck_db_schema, "r", encoding="utf-8") as f:
            duck_db_sql = f.read()
            self.duck.execute(duck_db_sql)
            print(f"[+] DuckDB Database initialized at {self.duck_db_path}")

        with open(self.sqlite_db_schema, "r", encoding="utf-8") as f:
            sqlite_db_sql = f.read()
            self.sql.executescript(sqlite_db_sql)
            print(f"[+] SQLite Database initialized at {self.sqlite_db_path}")
        
        print(f"[+] All databases initialized successfully.")



    def get_and_load_todays_games_into_db(self):
        # run the games_today script to get today's games, it creates a CSV file as games_today.csv
        import games_today
        games_today.main()
        # load the CSV file into the duckdb database
        
        if os.path.exists("games_today.csv"):
            self.duck.execute("CREATE TABLE IF NOT EXISTS games_today AS SELECT * FROM read_csv_auto('games_today.csv');")
            print("[+] Today's games loaded into DuckDB database.")
        else:
            print("[-] games_today.csv file not found. No games loaded.")



    def get_todays_games(self):

        # return today's games from the duckdb database
        values = self.duck.execute("SELECT * FROM games_today")
        return values.fetchdf()
    
    def clear_todays_games(self):
        # clear today's games from the duckdb database
        self.duck.execute("DELETE FROM games")
        print("[+] Today's games cleared from DuckDB database.")
    
    def close_connections(self):
        if self.duck:
            self.duck.close()
            print("[+] DuckDB connection closed.")
        if self.sql:
            self.sql.close()
            print("[+] SQLite connection closed.")
            
        
        

    

if __name__ == "__main__":
    db = DatabaseManager()
    db.get_and_load_todays_games_into_db()
        # Fetch and display today's games
    games = db.get_todays_games()
    print("\nToday's Games:")
    print(games)
    
    # Example check: list tables
    print("\nTables in DB:")
   