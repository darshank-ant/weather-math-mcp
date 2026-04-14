"""
Simple MCP server with weather and math tools.
"""

import random
from fastmcp import FastMCP

mcp = FastMCP("weather-math-server")


@mcp.tool
def weather(city: str) -> str:
    """Get the current weather for a city."""
    conditions = ["Sunny", "Cloudy", "Rainy", "Snowy", "Partly Cloudy"]
    temp = random.randint(20, 95)
    cond = random.choice(conditions)
    return f"The weather in {city} is {cond} with a temperature of {temp}°F."


@mcp.tool
def add(a: float, b: float) -> float:
    """Add two numbers together."""
    return a + b
