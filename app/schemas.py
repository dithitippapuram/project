from pydantic import BaseModel

class GenrateRequest(BaseModel):
    seed: int
    truncation: float = 0.7