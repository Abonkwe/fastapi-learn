from pydantic import BaseModel


class PostCreateResponse(BaseModel):
    title: str
    content: str
    