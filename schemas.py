from pydantic import BaseModel

class SkillBase(BaseModel):
    name: str
    level: str
    description: str
    organisation:str

class SkillCreate(SkillBase):
    pass

class SkillUpdate(BaseModel):
    name: str | None = None
    level: str | None = None
    description: str | None = None
    organisation: str | None = None


class SkillOut(SkillBase):
    id: int

    class Config:
        from_attributes = True