#!/usr/bin/env python3
"""
Simple System Tools MCP Server - Interacts with the desktop GUI to control the mouse and keyboard.
"""
import os
import sys
import logging
from datetime import datetime, timezone
import httpx
import pyautogui
from mcp.server.fastmcp import FastMCP

# Configure logging to stderr
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    stream=sys.stderr
)
logger = logging.getLogger("sys-tools-server")

# Initialize MCP server
mcp = FastMCP("sys-tools")

# Disable pyautogui failsafe
pyautogui.FAILSAFE = False

# === MCP TOOLS ===

@mcp.tool()
async def get_screen_size() -> str:
    """Returns the current screen resolution (width and height)."""
    logger.info("Executing get_screen_size")
    try:
        width, height = pyautogui.size()
        return f"✅ Screen size: {width}x{height}"
    except Exception as e:
        logger.error(f"Error in get_screen_size: {e}")
        return f"❌ Error getting screen size: {str(e)}"

@mcp.tool()
async def mouse_move(x: str, y: str, duration_seconds: str = "0.25") -> str:
    """Moves the mouse to the specified X and Y coordinates."""
    logger.info(f"Executing mouse_move with x={x}, y={y}, duration={duration_seconds}")
    try:
        target_x = int(x)
        target_y = int(y)
        duration = float(duration_seconds)
        pyautogui.moveTo(target_x, target_y, duration=duration)
        return f"✅ Mouse moved to ({target_x}, {target_y})."
    except ValueError:
        return "❌ Error: x, y, and duration_seconds must be valid numbers."
    except Exception as e:
        logger.error(f"Error in mouse_move: {e}")
        return f"❌ Error moving mouse: {str(e)}"

@mcp.tool()
async def mouse_click(button: str = "left", clicks: str = "1", interval_seconds: str = "0.1") -> str:
    """Performs a mouse click with the specified button."""
    logger.info(f"Executing mouse_click with button={button}, clicks={clicks}, interval={interval_seconds}")
    try:
        num_clicks = int(clicks)
        interval = float(interval_seconds)
        if button.lower() not in ["left", "right", "middle"]:
            return "❌ Error: button must be 'left', 'right', or 'middle'."
        pyautogui.click(button=button.lower(), clicks=num_clicks, interval=interval)
        return f"✅ Performed {num_clicks} {button} click(s)."
    except ValueError:
        return "❌ Error: clicks and interval_seconds must be valid numbers."
    except Exception as e:
        logger.error(f"Error in mouse_click: {e}")
        return f"❌ Error clicking mouse: {str(e)}"

@mcp.tool()
async def mouse_scroll(amount: str) -> str:
    """Scrolls the mouse wheel up (positive) or down (negative)."""
    logger.info(f"Executing mouse_scroll with amount={amount}")
    try:
        scroll_amount = int(amount)
        pyautogui.scroll(scroll_amount)
        direction = "up" if scroll_amount > 0 else "down"
        return f"✅ Scrolled {abs(scroll_amount)} units {direction}."
    except ValueError:
        return "❌ Error: amount must be a valid integer."
    except Exception as e:
        logger.error(f"Error in mouse_scroll: {e}")
        return f"❌ Error scrolling mouse: {str(e)}"

@mcp.tool()
async def key_type(text: str, interval_seconds: str = "0.05") -> str:
    """Types the provided text string."""
    logger.info(f"Executing key_type with text='{text}'")
    if not text.strip():
        return "❌ Error: text parameter cannot be empty."
    try:
        interval = float(interval_seconds)
        pyautogui.write(text, interval=interval)
        return f"✅ Typed text: '{text}'"
    except ValueError:
        return "❌ Error: interval_seconds must be a valid number."
    except Exception as e:
        logger.error(f"Error in key_type: {e}")
        return f"❌ Error typing text: {str(e)}"

@mcp.tool()
async def key_press(keys: str) -> str:
    """Presses a single key or a sequence of keys (comma-separated)."""
    logger.info(f"Executing key_press with keys='{keys}'")
    if not keys.strip():
        return "❌ Error: keys parameter cannot be empty."
    try:
        key_list = [k.strip() for k in keys.split(',')]
        pyautogui.press(key_list)
        return f"✅ Pressed key(s): {keys}"
    except Exception as e:
        logger.error(f"Error in key_press: {e}")
        return f"❌ Error pressing key(s): {str(e)}"

# === SERVER STARTUP ===
if __name__ == "__main__":
    logger.info("Starting System Tools MCP server...")
    # Check for display access
    if "DISPLAY" not in os.environ:
        logger.warning("DISPLAY environment variable not set. GUI operations will likely fail.")
        logger.warning("Ensure the Docker container is run with '-e DISPLAY' and X11 socket mounted.")
    
    try:
        mcp.run(transport='stdio')
    except Exception as e:
        logger.error(f"Server error: {e}", exc_info=True)
        sys.exit(1)
