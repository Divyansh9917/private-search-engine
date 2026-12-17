from fastapi import APIRouter,Query
from app.services.search_service import search_documents
from app.schemas.search import SearchResponse

router = APIRouter()

@router.get("/search", response_model=SearchResponse)
def search(
    q:str=Query(...,min_length=1,max_length=200),
    page:int=Query(1,ge=1),
    size:int=Query(10,ge=1,le=50)
):
    return search_documents(q, page, size)
