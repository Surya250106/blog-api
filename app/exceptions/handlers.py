import logging
from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError

logger = logging.getLogger("blog_api")

class BlogApiException(Exception):
    """Base exception for all blog API errors."""
    def __init__(self, message: str):
        super().__init__(message)
        self.message = message

class EntityNotFoundException(BlogApiException):
    """Exception raised when a requested resource is not found (404)."""
    pass

class DuplicateEmailException(BlogApiException):
    """Exception raised when an email conflict occurs (409)."""
    pass

class BadRequestException(BlogApiException):
    """Exception raised for bad input parameters or operations (400)."""
    pass

def register_exception_handlers(app: FastAPI) -> None:
    """
    Registers custom exception handlers on the FastAPI application instance.
    """
    
    @app.exception_handler(EntityNotFoundException)
    async def entity_not_found_handler(request: Request, exc: EntityNotFoundException):
        return JSONResponse(
            status_code=status.HTTP_404_NOT_FOUND,
            content={"detail": exc.message}
        )

    @app.exception_handler(DuplicateEmailException)
    async def duplicate_email_handler(request: Request, exc: DuplicateEmailException):
        return JSONResponse(
            status_code=status.HTTP_409_CONFLICT,
            content={"detail": exc.message}
        )

    @app.exception_handler(BadRequestException)
    async def bad_request_handler(request: Request, exc: BadRequestException):
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content={"detail": exc.message}
        )

    @app.exception_handler(RequestValidationError)
    async def validation_exception_handler(request: Request, exc: RequestValidationError):
        # Format the validation error messages cleanly for the client
        error_details = []
        for error in exc.errors():
            loc = error.get("loc", [])
            # Strip the root 'body', 'query', etc. if it exists to keep it user friendly
            if len(loc) > 1 and loc[0] in ("body", "query", "path"):
                field = " -> ".join(str(x) for x in loc[1:])
            else:
                field = " -> ".join(str(x) for x in loc)
            
            msg = error.get("msg", "invalid value")
            error_details.append(f"{field}: {msg}")
        
        detail_msg = "; ".join(error_details) if error_details else "Validation error"
        
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content={"detail": detail_msg}
        )

    @app.exception_handler(Exception)
    async def global_exception_handler(request: Request, exc: Exception):
        # Log the unexpected traceback
        logger.error("Unhandled server exception: %s", exc, exc_info=True)
        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content={"detail": "Internal Server Error"}
        )
