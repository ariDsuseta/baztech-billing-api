from fastapi import APIRouter

from .pelanggan import pelanggan_router
from .system import system_router
from .tagihan import tagihan_router

api_router = APIRouter()

api_router.include_router(pelanggan_router, prefix="/pelanggan", tags=["Pelanggan"])
api_router.include_router(tagihan_router, prefix="/tagihan", tags=["Tagihan"])

__all__ = ["api_router", "system_router"]
