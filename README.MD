# The Forgotten Town

A systery game writtenmall, text-based m in Python. The game introduces an empty town square, a clock stopped at 11:47, and a few choices to explore. It also includes a hidden music easter egg and records a completion time in a MariaDB database.

## What is implemented

- A title introduction and command-line menu.
- A town-square scene with story choices. The `.` choice starts the clock examination scene; the other displayed story choices are not implemented yet.
- A hidden menu option that plays the bundled `rickroll.mp3` audio when audio is available.
- Saving the game completion time to a MariaDB `scores` table. The player name is currently set to `Husnain` in the code.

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

The game connects to MariaDB when it saves the completion time, so a working database connection is needed to complete a game without a database error. The `test_db.py` script can be run separately to check the connection and list database tables:

```sh
python test_db.py
```
