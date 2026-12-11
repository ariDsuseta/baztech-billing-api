from datetime import datetime
from enum import Enum
from zoneinfo import ZoneInfo


class ZoneCode(Enum):
    UTC = "UTC"
    WIB = "Asia/Jakarta"
    WITA = "Asia/Makassar"
    WIT = "Asia/Jayapura"

    @property
    def tz(self) -> ZoneInfo:
        return ZoneInfo(self.value)

    def convert(self, dt: datetime) -> datetime:
        if dt.tzinfo is None:
            raise ValueError("Datetime harus memiliki zona waktu (aware).")
        return dt.astimezone(self.tz)

    @classmethod
    def from_server(cls) -> "ZoneCode":
        """Mendeteksi zona waktu server dan mencocokkannya ke ZoneCode."""
        local_tz = datetime.now().astimezone().tzinfo
        iana_name = getattr(local_tz, "key", None)

        if iana_name in cls._value2member_map_:
            return cls(iana_name)

        offset = datetime.now().astimezone().utcoffset()
        offset_hours = offset.total_seconds() / 3_600 if offset else 0

        offset_map = {0.0: cls.UTC, 7.0: cls.WIB, 8.0: cls.WITA, 9.0: cls.WIT}

        return offset_map.get(offset_hours, cls.UTC)
