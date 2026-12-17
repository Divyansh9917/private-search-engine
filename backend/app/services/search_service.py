from app.schemas.search import SearchResponse

def search_documents(query:str,page:int,size:int):
    return SearchResponse(
        query=query,
        total_results=0,
        page=page,
        size=size,
        results=[]
    )
