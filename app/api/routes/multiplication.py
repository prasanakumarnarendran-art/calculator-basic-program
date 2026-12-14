from fastapi import APIRouter

from app.schemas.multiplication import MultiplicationRequest, MultiplicationResponse
from app.services.multiplication import multiply_numbers

router = APIRouter(tags=["multiplication"])


@router.post("/multiply", response_model=MultiplicationResponse)
def multiply(request: MultiplicationRequest) -> MultiplicationResponse:
    """Multiply two numbers and return their product."""
    result = multiply_numbers(request.a, request.b)
    return MultiplicationResponse(result=result)
