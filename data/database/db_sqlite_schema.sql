-- SQLite

CREATE TABLE IF NOT EXISTS teams (
    team_id TEXT PRIMARY KEY,     -- TEXT for unique identifiers
    name TEXT NOT NULL,
    abbreviation TEXT,
    conference TEXT,
    division TEXT
);

CREATE TABLE IF NOT EXISTS players (
    player_id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    team_id TEXT,                  -- foreign key to teams.team_id
    position TEXT,
    status TEXT
);

CREATE TABLE IF NOT EXISTS games_schedule (
    game_id TEXT PRIMARY KEY,
    date TEXT,                     -- store date/time as TEXT (ISO), or you could store date-times as TEXT/REAL depending on use
    home_team_id TEXT,
    away_team_id TEXT,
    season TEXT,
    league TEXT,
    venue TEXT
);

CREATE TABLE IF NOT EXISTS betting_lines (
    game_id TEXT,
    sportsbook TEXT,
    spread REAL,
    total_points REAL,
    moneyline_home REAL,
    moneyline_away REAL,
    timestamp TEXT,                -- date/time strings stored in TEXT
    PRIMARY KEY(game_id, sportsbook)
);

-- Table: bet_slips
CREATE TABLE IF NOT EXISTS bet_slips (
    slip_id TEXT PRIMARY KEY,             -- Unique ID for the full bet/lineup
    platform TEXT NOT NULL,               -- 'FanDuel', 'PrizePicks', etc.
    placed_at TEXT NOT NULL,              -- ISO8601 timestamp string (e.g., '2025-09-18T14:32:00')
    wager_amount REAL NOT NULL,           -- Amount wagered
    potential_payout REAL NOT NULL,       -- What you'd win if all hits
    actual_payout REAL DEFAULT 0.0,       -- Final payout (0.0 = missed)
    result TEXT DEFAULT 'pending',        -- 'win', 'loss', 'push', 'pending'
    prediction_type TEXT                  -- 'flex', 'power', etc. (optional)
);

-- Table: bet_slip_picks
CREATE TABLE IF NOT EXISTS bet_slip_picks (
    pick_id TEXT PRIMARY KEY,             -- Unique ID per pick
    slip_id TEXT NOT NULL,                -- FK to bet_slips
    player_id TEXT NOT NULL,              -- FK to players
    game_id TEXT NOT NULL,                -- FK to games_schedule
    stat_type TEXT NOT NULL,              -- 'points', 'rebounds', etc.
    line_value REAL NOT NULL,             -- Book's line (e.g., 21.5)
    prediction TEXT NOT NULL,             -- 'over' or 'under'
    actual_value REAL,                    -- Player's actual stat
    result TEXT DEFAULT 'pending',        -- 'hit', 'miss', 'push', etc.
    confidence_score REAL,                -- Optional: model’s confidence level
    model_version TEXT,                   -- Optional: ML model version
    created_at TEXT DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (slip_id) REFERENCES bet_slips(slip_id)
);
