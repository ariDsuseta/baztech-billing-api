from fastapi import APIRouter

tagihan_router = APIRouter()


@tagihan_router.get("/")
def test():
    return {"test": "test Tagihan"}
