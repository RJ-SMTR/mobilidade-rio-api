import logging

logger = logging.getLogger("mobilidade_rio.request")

MAX_BODY_LOG_BYTES = 1000


def get_client_ip(request):
    """Extract caller IP from X-Forwarded-For or REMOTE_ADDR."""
    x_forwarded_for = request.META.get("HTTP_X_FORWARDED_FOR")
    if x_forwarded_for:
        return x_forwarded_for.split(",")[0].strip()
    return request.META.get("REMOTE_ADDR", "-")


def _safe_decode_bytes(raw_bytes, max_bytes=MAX_BODY_LOG_BYTES):
    if not raw_bytes:
        return ""
    snippet = raw_bytes[:max_bytes]
    suffix = "...(truncated)" if len(raw_bytes) > max_bytes else ""
    return snippet.decode("utf-8", errors="replace") + suffix


class RequestErrorLoggingMiddleware:
    """Log detailed request and response context for 4xx and 5xx HTTP responses."""

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)

        if response.status_code >= 400:
            self._log_error_response(request, response)

        return response

    def process_exception(self, request, exception):
        """Log unhandled request exceptions with caller and request metadata."""
        client_ip = get_client_ip(request)
        remote_addr = request.META.get("REMOTE_ADDR", "-")
        x_forwarded_for = request.META.get("HTTP_X_FORWARDED_FOR", "-")
        host = request.META.get("HTTP_HOST", "-")
        user_agent = request.META.get("HTTP_USER_AGENT", "-")

        logger.exception(
            "Unhandled exception on %s %s | client_ip=%s remote_addr=%s x_forwarded_for=%s "
            "host=%s user_agent=%r error=%s: %s",
            request.method,
            request.get_full_path(),
            client_ip,
            remote_addr,
            x_forwarded_for,
            host,
            user_agent,
            type(exception).__name__,
            exception,
        )
        return None

    def _log_error_response(self, request, response):
        client_ip = get_client_ip(request)
        remote_addr = request.META.get("REMOTE_ADDR", "-")
        x_forwarded_for = request.META.get("HTTP_X_FORWARDED_FOR", "-")
        host = request.META.get("HTTP_HOST", "-")
        user_agent = request.META.get("HTTP_USER_AGENT", "-")
        referer = request.META.get("HTTP_REFERER", "-")
        query_string = request.META.get("QUERY_STRING", "")

        response_body = ""
        if not getattr(response, "streaming", False):
            try:
                response_body = _safe_decode_bytes(getattr(response, "content", b""))
            except Exception:
                response_body = "<unavailable>"

        request_body = ""
        if request.method in ("POST", "PUT", "PATCH"):
            cached_body = getattr(request, "_body", None)
            if cached_body:
                request_body = _safe_decode_bytes(cached_body)

        log_fn = logger.error if response.status_code >= 500 else logger.warning
        log_fn(
            "HTTP %s on %s %s | client_ip=%s remote_addr=%s x_forwarded_for=%s "
            "host=%s query_string=%r content_type=%r user_agent=%r referer=%r "
            "request_body=%r response_body=%r",
            response.status_code,
            request.method,
            request.get_full_path(),
            client_ip,
            remote_addr,
            x_forwarded_for,
            host,
            query_string,
            request.content_type,
            user_agent,
            referer,
            request_body,
            response_body,
        )
