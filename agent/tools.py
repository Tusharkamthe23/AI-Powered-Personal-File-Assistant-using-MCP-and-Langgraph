
"""Tools used by the agent."""

from typing import Any
from pydantic import Field, create_model
from langchain_core.tools import StructuredTool


def json_type_to_python(json_type):
    """Convert basic JSON Schema types to Python types."""

    return {
        "string": str,
        "integer": int,
        "number": float,
        "boolean": bool,
        "array": list,
        "object": dict,
    }.get(json_type, Any)


def create_langchain_tools(session, mcp_tools):

    tools = []

    for mcp_tool in mcp_tools.tools:

        tool_name = mcp_tool.name
        tool_description = mcp_tool.description or tool_name

        # Read the actual input schema from the MCP server.
        input_schema = mcp_tool.inputSchema or {}

        properties = input_schema.get("properties", {})
        required_fields = input_schema.get("required", [])

        # Dynamically create a Pydantic schema.
        fields = {}

        for field_name, field_info in properties.items():

            python_type = json_type_to_python(
                field_info.get("type")
            )

            description = field_info.get("description", "")

            if field_name in required_fields:
                fields[field_name] = (
                    python_type,
                    Field(..., description=description)
                )
            else:
                fields[field_name] = (
                    python_type,
                    Field(default=None, description=description)
                )

        ArgsSchema = create_model(
            f"{tool_name}Arguments",
            **fields
        )

        # Create executor for this MCP tool.
        def make_executor(name):

            async def execute(**kwargs):

                result = await session.call_tool(
                    name,
                    arguments=kwargs
                )

                if result.isError:
                    raise RuntimeError(str(result.content))

                return "\n".join(
                    item.text
                    for item in result.content
                    if hasattr(item, "text")
                )

            return execute

        tools.append(
            StructuredTool(
                name=tool_name,
                description=tool_description,
                args_schema=ArgsSchema,
                coroutine=make_executor(tool_name),
            )
        )

    return tools
