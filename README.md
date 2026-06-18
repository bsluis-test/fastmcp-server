# FastMCP Server

A basic Model Context Protocol (MCP) server implementation using FastMCP.

## Overview

This is a minimal MCP server that demonstrates how to create tools using the FastMCP framework. The server includes example tools for greeting, basic arithmetic, and server information.

## Features

- **greet(name)** - Returns a personalized greeting message
- **add(a, b)** - Adds two numbers together
- **get_info()** - Returns information about the server and available tools

## Requirements

- Python 3.8+
- FastMCP

## Installation

```bash
pip install -r requirements.txt
```

## Usage

Run the server:

```bash
python server.py
```

The server will start and be ready to receive MCP protocol requests.

## Server Configuration

To use this server with Claude or other MCP clients, configure it in your `mcp.json`:

```json
{
  "servers": {
    "fastmcp-server": {
      "command": "python",
      "args": ["/path/to/server.py"]
    }
  }
}
```

## Development

To add more tools to this server, define new functions decorated with `@mcp.tool()`:

```python
@mcp.tool()
def my_tool(param: str) -> str:
    """Tool description."""
    return f"Result: {param}"
```

## License

MIT
