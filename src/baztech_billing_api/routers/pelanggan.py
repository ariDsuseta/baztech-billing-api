from fastapi import APIRouter

pelanggan_router = APIRouter()


@pelanggan_router.get("/")
def test():
    return {"test": "test Pelanggan"}
