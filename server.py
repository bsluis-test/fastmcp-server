#!/usr/bin/env python3
"""
A basic Model Context Protocol (MCP) server using FastMCP.
"""

from fastmcp import FastMCP

# Create the MCP server
mcp = FastMCP("hello-world-server")


@mcp.tool()
def greet(name: str) -> str:
    """
    Greet someone by name.
    
    Args:
        name: The person's name to greet
        
    Returns:
        A greeting message
    """
    return f"Hello, {name}! Welcome to FastMCP."


@mcp.tool()
def add(a: int, b: int) -> int:
    """
    Add two numbers together.
    
    Args:
        a: The first number
        b: The second number
        
    Returns:
        The sum of a and b
    """
    return a + b


@mcp.tool()
def get_info() -> dict:
    """
    Get information about this MCP server.
    
    Returns:
        A dictionary with server information
    """
    return {
        "name": "hello-world-server",
        "version": "1.0.0",
        "description": "A basic FastMCP server with example tools",
        "tools": ["greet", "add", "get_info"]
    }


if __name__ == "__main__":
    # Run the server
    mcp.run()
