def convert_mcp_tool_to_gemini_function(tool: dict) -> dict:
    """
    Convert MCP tool format to Gemini function declaration format.
    
    Args:
        tool: Dictionary with 'name', 'description', and 'input_schema'
    
    Returns:
        Dictionary in Gemini function declaration format
    """
    input_schema = tool.get("inputSchema", {})
    properties = input_schema.get("properties", {})
    
    # Convert properties to Gemini format
    gemini_properties = {}
    for prop_name, prop_schema in properties.items():
        gemini_properties[prop_name] = {
            "type": prop_schema.get("type", "string"),
            "description": prop_schema.get("description", prop_schema.get("title", ""))
        }
    
    # Get required fields
    required = input_schema.get("required", [])
    
    return {
        "name": tool.get("name", ""),
        "description": tool.get("description", ""),
        "parameters": {
            "type": "object",
            "properties": gemini_properties,
            "required": required
        }
    }