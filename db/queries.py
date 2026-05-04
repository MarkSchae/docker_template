# Database logic
# Just example for now, there is no data in the db yet
def fetch_leaderboard_from_db(mode, limit):
    # Replace with real SQL later
    return [
        {"user_id": 1, "score": 120},
        {"user_id": 2, "score": 110}
    ][:limit] # Limit default to 10
    
# Below is the example of the code when fetching from the actual db

import psycopg2
import os

def fetch_leaderboard_from_db(mode, limit):
    conn = psycopg2.connect(
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT")
    )

    cur = conn.cursor()

    query = """
        SELECT user_id, score
        FROM leaderboard
        WHERE mode = %s
        ORDER BY score DESC
        LIMIT %s
    """

    cur.execute(query, (mode, limit))

    rows = cur.fetchall()

    cur.close()
    conn.close()

    return [
        {"user_id": row[0], "score": row[1]}
        for row in rows
    ]