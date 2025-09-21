-- DuckDB

CREATE TABLE IF NOT EXISTS games_stats (
    game_id VARCHAR,              -- or TEXT/VARCHAR
    date DATE,
    home_team_id VARCHAR,
    away_team_id VARCHAR,
    home_score INTEGER,
    away_score INTEGER,
    winner VARCHAR,
    total_points INTEGER,
    went_overtime BOOLEAN
);

CREATE TABLE IF NOT EXISTS player_game_stats (
    game_id VARCHAR,
    player_id VARCHAR,
    team_id VARCHAR,
    minutes_played DOUBLE,        -- or FLOAT (if you want less precision)
    points INTEGER,
    rebounds INTEGER,
    assists INTEGER,
    steals INTEGER,
    turnovers INTEGER,
    fantasy_points DOUBLE          -- or FLOAT
);

CREATE TABLE IF NOT EXISTS pick_history (
    pick_id VARCHAR,
    date DATE,
    player_id VARCHAR,
    stat_type VARCHAR,
    line_value DOUBLE,
    prediction VARCHAR,
    actual_value DOUBLE,
    result VARCHAR,
    confidence DOUBLE,
    model_version VARCHAR
);

