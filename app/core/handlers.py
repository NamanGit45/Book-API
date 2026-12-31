import logging
from fastapi import FastAPI, Request
from fastapi.encoders import jsonable_encoder
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from app.core.exceptions import AppError

logger = logging.getLogger(__name__)


def error_response(status_code, code, message, details=None):
    return JSONResponse(
        status_code=status_code,
        content={"error": {"code": code, "message": message, "details": details}},
    )


def register_handlers(app: FastAPI):
    @app.exception_handler(AppError)
    def handle_app_error(request: Request, exc: AppError):
        response = error_response(exc.status_code, exc.code, exc.message)
        if exc.headers:
            response.headers.update(exc.headers)
        return response

    @app.exception_handler(RequestValidationError)
    def handle_validation(request: Request, exc: RequestValidationError):
        details = jsonable_encoder(exc.errors())
        return error_response(422, "validation_error", "Invalid input", details)

    @app.exception_handler(Exception)
    def handle_unexpected(request: Request, exc: Exception):
        logger.error("Unhandled error", exc_info=exc)
        return error_response(500, "internal_error", "Something went wrong")
