"""
Hermes Agent - Memory extraction and management module

This module provides functionality to extract memory updates from AI responses
and persist them to MEMORY.md for cross-session context retention.
"""

import re
from pathlib import Path
from datetime import datetime

MEMORY_FILE = Path("MEMORY.md")


def extract_and_save_memory(response_text: str) -> str:
    """
    Extracts <memory_update> blocks from response text and appends to MEMORY.md
    
    Args:
        response_text: The full AI response text potentially containing memory blocks
        
    Returns:
        The cleaned response text with memory blocks removed
        
    Example:
        >>> response = "Here's the answer<memory_update>\n- [2024-01-15] Important fact\n</memory_update>"
        >>> clean = extract_and_save_memory(response)
        >>> print(clean)
        "Here's the answer"
    """
    pattern = r"<memory_update>(.*?)</memory_update>"
    matches = re.findall(pattern, response_text, re.DOTALL)
    
    clean_response = re.sub(pattern, "", response_text, flags=re.DOTALL).strip()
    
    if matches:
        with open(MEMORY_FILE, "a", encoding="utf-8") as f:
            for match in matches:
                f.write(match.strip() + "\n")
        print(f"[MEM] Saved {len(matches)} memory update(s)")
    
    return clean_response


def read_memory() -> str:
    """
    Read the entire MEMORY.md file content
    
    Returns:
        Full content of MEMORY.md as string, or empty string if file doesn't exist
    """
    if MEMORY_FILE.exists():
        return MEMORY_FILE.read_text(encoding="utf-8")
    return ""


def get_recent_memories(limit: int = 5) -> list:
    """
    Get the most recent memory entries
    
    Args:
        limit: Maximum number of recent memories to retrieve
        
    Returns:
        List of recent memory strings
    """
    content = read_memory()
    if not content:
        return []
    
    # Extract lines that start with "- ["
    lines = [line.strip() for line in content.split("\n") if line.strip().startswith("- [")]
    return lines[-limit:] if len(lines) > limit else lines


# Usage example in chat loop:
# assistant_msg = response["choices"][0]["message"]["content"]
# clean_msg = extract_and_save_memory(assistant_msg)
# print(f"Hermes: {clean_msg}\n")
