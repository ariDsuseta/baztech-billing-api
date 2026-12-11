from pydantic import BaseModel


class MetaData(BaseModel):
    name: str
    desc: str = "default Metadata"

    def to_open_api_tag(self) -> dict[str, str]:
        return {"name": self.name, "description": self.desc}


def to_open_api_tags(items: list[MetaData]) -> list[dict[str, str]]:
    return [item.to_open_api_tag() for item in items]


META_SYSTEM = MetaData(
    name="System", desc="Informasi versi aplikasi dan pengecekan status server."
)
META_PELANGGAN = MetaData(
    name="Pelanggan",
    desc="Manajemen data pelanggan internet, paket, dan status layanan.",
)
META_TAGIHAN = MetaData(
    name="Tagihan", desc="Pencatatan tagihan bulanan, status pembayaran, dan rekap."
)

# untuk menambah META kasih di sini

ALL_META: list[MetaData] = [META_SYSTEM, META_PELANGGAN, META_TAGIHAN]

tags_meta = to_open_api_tags(items=ALL_META)
