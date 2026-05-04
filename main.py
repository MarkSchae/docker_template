# Api routes

from fastapi import FastAPI, Query
from services.leaderboard import get_leaderboard

app = FastAPI() # Along with univorn creates the webserver, abstracts repetitive http cycle if using without fastapi framework

# Defining route/api to get the global leaderboard from the db. 
# Query is a helper from fastapi that extracts values after the ?(querry) section of the url 
@app.get("/leaderboard")
def leaderboard(
    # Defaults for mode and limit if not specifically passed by the frontend
    mode: str = Query("global"),
    limit: int = Query(10)
):
    # Function imported from leaderboard function define
    return get_leaderboard(mode=mode, limit=limit)