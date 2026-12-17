from pydantic import BaseModel
from typing import List

class SearchResult(BaseModel):
    title:str
    url:str
    description:str
    score:float

class SearchResponse(BaseModel):
    query:str
    total_results:int
    page:int
    size:int
    results:List[SearchResult]
