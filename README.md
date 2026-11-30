# MCP File Assistant

A scaffold for an MCP file assistant project.
# MCP Personal File Assistant

An AI-powered file assistant built using MCP,
Python, LangGraph and Groq.

## Features

- File discovery
- Filename search
- File reading
- Content search
- File metadata
- AI-powered document summaries

## Architecture

User -> LangGraph -> MCP Client
     -> MCP Server -> Local Filesystem

## Technology Stack

- Python
- MCP Python SDK
- LangGraph
- Groq
- LangChain

## How to Run

1. Install dependencies.
2. Configure Groq API key.
3. Start the application.
4. Ask questions about your files.

## Security

- Restricted filesystem access
- Allowed file extensions
- File size limits