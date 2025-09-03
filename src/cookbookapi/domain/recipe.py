from dataclasses import dataclass, field, asdict
from datetime import datetime, timezone
from typing import List
import uuid

from cookbookapi.domain.section import Section
from cookbookapi.utils.date_utils import parse_iso_dt
from cookbookapi.utils.json_encoders import dumps, loads

@dataclass
class Recipe:
    id: uuid.UUID = field(default_factory=uuid.uuid4)
    title: str = ""
    sections: List[Section] = field(default_factory=list)
    tags: List[str] = field(default_factory=list)
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    def to_dict(self) -> dict:
        data = asdict(self)
        return data

    def to_json(self, **kwargs) -> str:
        return dumps(self.to_dict(), **kwargs)

    @staticmethod
    def from_dict(data: dict) -> "Recipe":
        sections = [Section(**s) for s in data.get("sections", [])]
        rec = Recipe(
            id=uuid.UUID(data["id"]) if isinstance(data.get("id"), str) else data.get("id", uuid.uuid4()),
            title=data.get("title", ""),
            sections=sections,
            tags=list(data.get("tags", [])),
            created_at=parse_iso_dt(data.get("created_at")),
            updated_at=parse_iso_dt(data.get("updated_at")),
        )
        return rec

    @staticmethod
    def from_json(s: str) -> "Recipe":
        return Recipe.from_dict(loads(s))


if __name__ == '__main__':
    print("Hello World")