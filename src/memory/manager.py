"""
Hermes Mini - Memory Manager

Handles extraction and validation of memory updates from AI responses.
"""

import re
from typing import List, Tuple


class MemoryManager:
    """
    Manages extraction and validation of memory updates from AI responses.
    
    Attributes:
        tag_pattern: Regex pattern for memory update tags
    """
    
    def __init__(self, tag_name: str = "memory_update"):
        """
        Initialize MemoryManager.
        
        Args:
            tag_name: Name of the XML tag to look for (default: memory_update)
        """
        self.tag_name = tag_name
        self.tag_pattern = rf"<{tag_name}>(.*?)</{tag_name}>"
    
    def extract(self, response_text: str) -> Tuple[str, List[str]]:
        """
        Extract memory blocks from response text.
        
        Args:
            response_text: The full AI response text potentially containing memory blocks
            
        Returns:
            Tuple of (cleaned_response, list_of_memory_entries)
        """
        matches = re.findall(self.tag_pattern, response_text, re.DOTALL)
        clean_response = re.sub(self.tag_pattern, "", response_text, flags=re.DOTALL).strip()
        
        # Parse individual memory entries from each match
        all_entries = []
        for match in matches:
            entries = self._parse_entries(match.strip())
            all_entries.extend(entries)
        
        return clean_response, all_entries
    
    def _parse_entries(self, content: str) -> List[str]:
        """
        Parse memory entries from extracted content.
        
        Args:
            content: Content inside memory tags
            
        Returns:
            List of individual memory entry strings
        """
        entries = []
        for line in content.split("\n"):
            line = line.strip()
            if line and not line.startswith("#"):
                # Remove leading "- " if present for normalization
                if line.startswith("- "):
                    line = line[2:]
                if line:  # Only add non-empty lines
                    entries.append(line)
        return entries
    
    def validate_entry(self, entry: str) -> bool:
        """
        Validate a memory entry meets quality standards.
        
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
    
    def format_entry(self, content: str, date: str = None) -> str:
        """
        Format a memory entry with proper date prefix.
        
        Args:
            content: The memory content
            date: Date string in YYYY-MM-DD format (auto-generates if None)
            
        Returns:
            Formatted memory entry string
        """
        from datetime import datetime
        
        if date is None:
            date = datetime.now().strftime("%Y-%m-%d")
        
        # Remove any existing date prefix
        content = re.sub(r"^\[\d{4}-\d{2}-\d{2}\]\s*", "", content.strip())
        
        return f"- [{date}] {content}"
