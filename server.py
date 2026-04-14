"""
Weather + math MCP server, production-ready for Render.
"""

import json
import logging
import os
import random
import sys

from fastmcp import FastMCP
from starlette.middleware import Middleware
from starlette.middleware.cors import CORSMiddleware
from starlette.requests import Request
from starlette.responses import JSONResponse


class JsonFormatter(logging.Formatter):
    def format(self, record: logging.LogRecord) -> str:
        return json.dumps(
            {
                "ts": self.formatTime(record, "%Y-%m-%dT%H:%M:%SZ"),
                "level": record.levelname,
                "logger": record.name,
                "msg": record.getMessage(),
            }
        )


_handler = logging.StreamHandler(sys.stderr)
_handler.setFormatter(JsonFormatter())
logging.basicConfig(level=logging.INFO, handlers=[_handler], force=True)
log = logging.getLogger("weather-math")

mcp = FastMCP("weather-math-server")


@mcp.tool
def weather(city: str) -> str:
    """Get the current weather for a city."""
    log.info(f"weather called: city={city}")
    conditions = ["Sunny", "Cloudy", "Rainy", "Snowy", "Partly Cloudy"]
    temp = random.randint(20, 95)
    cond = random.choice(conditions)
    return f"The weather in {city} is {cond} with a temperature of {temp}°F."


@mcp.tool
def add(a: float, b: float) -> float:
    """Add two numbers together."""
    log.info(f"add called: a={a} b={b}")
    return a + b


@mcp.custom_route("/health", methods=["GET"])
async def health(_: Request) -> JSONResponse:
    return JSONResponse({"status": "healthy"})


@mcp.custom_route("/.well-known/oauth-authorization-server", methods=["GET"])
@mcp.custom_route("/.well-known/oauth-protected-resource", methods=["GET"])
async def oauth_not_configured(_: Request) -> JSONResponse:
    return JSONResponse(
        {"error": "not_found", "detail": "OAuth discovery not configured"},
        status_code=404,
    )


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8000"))
    log.info(f"starting on 0.0.0.0:{port}")
    mcp.run(
        transport="http",
        host="0.0.0.0",
        port=port,
        stateless_http=True,
        middleware=[
            Middleware(
                CORSMiddleware,
                allow_origins=["*"],
                allow_methods=["GET", "POST", "OPTIONS"],
                allow_headers=["*"],
                expose_headers=["Mcp-Session-Id"],
            )
        ],
    )
