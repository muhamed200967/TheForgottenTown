# The Forgotten Town

A small, text-based mystery game written in Python. It introduces an empty town square, a clock stopped at 11:47, and choices to explore. It also includes a hidden music easter egg and records progress in MariaDB.

## What is implemented

- A title introduction and command-line menu.
- A town-square scene with story choices. The `.` choice starts the clock examination scene and `..` starts the forest scene.
- A hidden menu option that plays the bundled `rickroll.mp3` audio when audio is available.
- Asking for a player name before the game starts and saving each story choice to a MariaDB `player_progress` table.
- Viewing saved choices from the `Stage progress` menu option.
- Saving the game completion time to a MariaDB `scores` table.

## Requirements

- Python 3.9 or newer
- MariaDB server and a database user with permission to create/use the `scores` table
- Audio output for the music easter egg (optional)

Install the Python packages:

```sh
python -m pip install -r requirements.txt
```

The MariaDB Connector/Python may need a MariaDB Connector/C installation on some systems. See the connector's installation guidance if package installation fails.

## Database setup

Create a database and the table used by the game. For example, in MariaDB:

```sql
CREATE DATABASE forgotten_town;
USE forgotten_town;

CREATE TABLE scores (
    id INT AUTO_INCREMENT PRIMARY KEY,
    player_name VARCHAR(100) NOT NULL,
    completion_seconds INT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

The game creates the `player_progress` table automatically the first time a choice is saved. The database user needs permission to create tables as well as insert and read rows. Progress entries include the player's name, story scene, selected choice, and time saved.

Set these connection values in a `.env` file in the project folder:

```dotenv
DB_HOST=localhost
DB_PORT=3306
DB_USER=your_database_user
DB_PASSWORD=your_database_password
DB_NAME=forgotten_town
```

Keep your real `.env` credentials private. The game defaults the host and port to `localhost` and `3306`; the other database values must be set for score saving to work.

## Run

From the project folder, run:

```sh
python main.py
```

The game connects to MariaDB when it saves choices and the completion time. If the database is unavailable, it shows a message and continues the story. The `test_db.py` script can be run separately to check the connection and list database tables:

```sh
python test_db.py
```
