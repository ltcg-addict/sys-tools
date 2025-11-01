# System Tools MCP Server - Implementation Details

This document provides guidelines for interacting with the System Tools MCP server.

## Tool Usage Guidelines

- **Coordinate System**: The screen's coordinate system starts with (0,0) at the top-left corner.
- **Safety First**: Before executing a series of GUI interactions, ask the user for confirmation. The AI should not perform complex or potentially destructive actions without explicit user approval.
- **Clarity**: When using the tools, be explicit about what you are doing. For example, instead of just "clicking", say "clicking the button at position (100, 250)".
- **Key Names**: For the `key_press` tool, use key names from the `pyautogui` documentation (e.g., 'enter', 'f1', 'winleft', 'ctrl'). For combinations, provide them as a comma-separated string like `ctrl,c`.

## Example Scenarios

- **Opening an Application**: You can combine `mouse_move`, `mouse_click`, and `key_type` to open an application from a desktop shortcut or menu.
- **Form Filling**: Use a combination of `mouse_click` to select fields and `key_type` to fill them out.

## Error Handling

- If a tool returns an error, do not retry blindly. Inform the user of the failure and ask for clarification or alternative instructions.
- Errors related to display access likely mean the user has not configured the Docker environment correctly. Guide them to the troubleshooting section of the `readme.txt` file.
