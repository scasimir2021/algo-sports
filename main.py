from db_apply_db import DatabaseManager
# login.py is more of a script where it can bee ran but it doesnt havea  main function. I need to import this and be able to run it, but it needs to be imported

import login as login_script


if __name__ == "__main__":
   db = DatabaseManager()
   db.get_and_load_todays_games_into_db()
