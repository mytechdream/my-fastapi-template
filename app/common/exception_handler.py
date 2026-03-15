from fastapi import Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError

from app.common.response import Result
from app.common.exception import BusinessException


# 业务异常
async def business_exception_handler(request: Request, exc: BusinessException):

    return JSONResponse(
        status_code=200,
        content=Result.fail(
            message=exc.message,
            code=exc.code
        )
    )


# 参数校验异常
async def validation_exception_handler(request: Request, exc: RequestValidationError):

    return JSONResponse(
        status_code=422,
        content=Result.fail(
            message="参数校验失败",
            code=422
        )
    )


# 系统异常
async def global_exception_handler(request: Request, exc: Exception):

    return JSONResponse(
        status_code=500,
        content=Result.fail(
            message="服务器内部错误",
            code=500
        )
    )