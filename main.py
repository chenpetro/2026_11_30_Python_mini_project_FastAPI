from fastapi import FastAPI
from app.routers import user, loot, exchange
from app.database import init_db

init_db()

app = FastAPI()

app.include_router(user.router)
app.include_router(loot.router)
app.include_router(exchange.router)

@app.get("/")
def main_page():
    return {"message": "'/' works!"}


# models:

# User
# id: int
# name: str
# age: int
# email: str

# lot_owned: List[Loot]
# lot_borrowed: List[Loot]
# exchanges_get: List[Exchange]
# exchanges_give: List[Exchange]

# Loot
# id: int
# name: str
# owner_id: int
# quality: Enum(LotQuality)


# owner: User
# borrower: User
# exchanges: List[Exchange]

# Exchange
# id: int
# owner_id: int
# borrower_id: int
# loot_id: int


# owner: User
# borrower: User
# loot: Loot