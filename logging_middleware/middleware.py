import time

from starlette.middleware.base import BaseHTTPMiddleware

from logging_middleware.logger import logger


class LoggingMiddleware(BaseHTTPMiddleware):

    async def dispatch(self, request, call_next):

        start_time = time.time()

        response = await call_next(request)

        process_time = round(time.time() - start_time, 4)

        logger.info(
            f"Status={response.status_code} | Duration={process_time}s",
            extra={
                "method": request.method,
                "path": request.url.path
            }
        )

        return response