from fastapi import APIRouter

from app.schemas.subtraction import SubtractionRequest, SubtractionResponse
from app.services.subtraction import subtract_numbers

router = APIRouter(tags=["subtraction"])


@router.post("/subtract", response_model=SubtractionResponse)
def subtract(request: SubtractionRequest) -> SubtractionResponse:
    """Subtract the second number from the first and return the difference."""
    result = subtract_numbers(request.a, request.b)
    return SubtractionResponse(result=result)
