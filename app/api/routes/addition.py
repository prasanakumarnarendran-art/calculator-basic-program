from fastapi import APIRouter

from app.schemas.addition import AdditionRequest, AdditionResponse
from app.services.addition import add_numbers

router = APIRouter(tags=["addition"])


@router.post("/add", response_model=AdditionResponse)
def add(request: AdditionRequest) -> AdditionResponse:
    """Add two numbers and return their sum."""
    result = add_numbers(request.a, request.b)
    return AdditionResponse(result=result)
