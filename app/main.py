from fastapi import FastAPI
from app.api.router import api_router
from app.common.exception_handler import (
    business_exception_handler,
    validation_exception_handler,
    global_exception_handler
)

from fastapi.exceptions import RequestValidationError
from app.common.exception import BusinessException


app = FastAPI()

app.include_router(api_router)
app.add_exception_handler(BusinessException, business_exception_handler)
app.add_exception_handler(RequestValidationError, validation_exception_handler)
app.add_exception_handler(Exception, global_exception_handler)


