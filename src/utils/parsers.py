"""
Hermes Mini - Parsers

Utility functions for parsing and formatting text.
"""

import re
from datetime import datetime
from typing import Optional, List


def parse_memory_block(content: str) -> List[str]:
    """
    Parse memory entries from a memory block content.
    
    Args:
        content: Raw content from inside memory tags
        
    Returns:
        List of individual memory entry strings
    """
    entries = []
    for line in content.split("\n"):
        line = line.strip()
        if line and not line.startswith("#"):
            # Remove leading "- " if present
            if line.startswith("- "):
                line = line[2:]
            if line:
                entries.append(line)
    return entries


def format_date(date_str: Optional[str] = None) -> str:
    """
    Format or validate a date string.
    
    Args:
        date_str: Date string (if None, uses current date)
        
    Returns:
        Date in YYYY-MM-DD format
        
    Raises:
        ValueError: If date_str is provided but invalid
    """
    if date_str is None:
        return datetime.now().strftime("%Y-%m-%d")
    
    # Validate existing date format
    try:
        datetime.strptime(date_str, "%Y-%m-%d")
        return date_str
    except ValueError:
        raise ValueError(f"Invalid date format: {date_str}. Expected YYYY-MM-DD")


def extract_xml_tag(text: str, tag_name: str) -> List[str]:
    """
    Extract all occurrences of an XML-like tag from text.
    
    Args:
        text: Text to search in
        tag_name: Name of the tag to extract
        
    Returns:
        List of content strings found inside the tags
    """
    pattern = rf"<{tag_name}>(.*?)</{tag_name}>"
    return re.findall(pattern, text, re.DOTALL)


def remove_xml_tags(text: str, tag_name: str) -> str:
    """
    Remove all occurrences of an XML-like tag from text.
    
    Args:
        text: Text to clean
        tag_name: Name of the tag to remove
        
    Returns:
        Cleaned text with tags removed
    """
    pattern = rf"<{tag_name}>.*?</{tag_name}>"
    return re.sub(pattern, "", text, flags=re.DOTALL).strip()


def validate_memory_entry(entry: str) -> bool:
    """
    Validate that a memory entry meets quality standards.
    
    Args:
        entry: Memory entry string to validate
        
    Returns:
        True if valid, False otherwise
    """
    if not entry or len(entry.strip()) < 5:
        return False
    
    # Check for date format at start
    date_pattern = r"^\d{4}-\d{2}-\d{2}"
    if not re.match(date_pattern, entry):
        return False
    
    return True
