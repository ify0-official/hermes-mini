"""
Hermes Mini - Memory Storage

Handles persistence and retrieval of memory entries from the memories database.
Supports both file-based and in-memory storage backends.
"""

import re
from pathlib import Path
from datetime import datetime
from typing import List, Optional


class MemoryStorage:
    """
    Manages storage and retrieval of memory entries.
    
    Attributes:
        memory_file: Path to the memories markdown file
        memories_dir: Directory containing runtime memories
    """
    
    def __init__(self, memory_file: str = "runtime/memories/memories.md"):
        """
        Initialize MemoryStorage.
        
        Args:
            memory_file: Path to the memories markdown file
        """
        self.memory_file = Path(memory_file)
        self.memories_dir = self.memory_file.parent
        self._ensure_file_exists()
    
    def _ensure_file_exists(self):
        """Create the memory file and directory if they don't exist."""
        self.memories_dir.mkdir(parents=True, exist_ok=True)
        if not self.memory_file.exists():
            self.memory_file.write_text(
                "# Memories\n\n*No memories recorded yet.*\n",
                encoding="utf-8"
            )
    
    def append_memories(self, entries: List[str]) -> int:
        """
        Append memory entries to the storage file.
        
        Args:
            entries: List of memory entry strings
            
        Returns:
            Number of entries successfully saved
        """
        if not entries:
            return 0
        
        timestamp = datetime.now().strftime("%Y-%m-%d")
        
        with open(self.memory_file, "a", encoding="utf-8") as f:
            for entry in entries:
                # Ensure each entry starts with date format
                if not entry.strip().startswith(f"- [{timestamp}]"):
                    f.write(f"- [{timestamp}] {entry.strip()}\n")
                else:
                    f.write(f"{entry.strip()}\n")
        
        return len(entries)
    
    def read_all(self) -> str:
        """
        Read the entire memory file content.
        
        Returns:
            Full content of memory file as string
        """
        if self.memory_file.exists():
            return self.memory_file.read_text(encoding="utf-8")
        return ""
    
    def get_recent(self, limit: int = 5) -> List[str]:
        """
        Get the most recent memory entries.
        
        Args:
            limit: Maximum number of recent memories to retrieve
            
        Returns:
            List of recent memory strings
        """
        content = self.read_all()
        if not content:
            return []
        
        # Extract lines that start with "- ["
        pattern = r"^- \[.*?\].*$"
        lines = []
        for line in content.split("\n"):
            if re.match(pattern, line.strip()):
                lines.append(line.strip())
        
        return lines[-limit:] if len(lines) > limit else lines
    
    def search(self, query: str) -> List[str]:
        """
        Search memories for a specific query.
        
        Args:
            query: Search string
            
        Returns:
            List of matching memory entries
        """
        content = self.read_all()
        if not content:
            return []
        
        matches = []
        for line in content.split("\n"):
            if query.lower() in line.lower() and line.strip().startswith("- ["):
                matches.append(line.strip())
        
        return matches
    
    def clear(self):
        """Clear all memories (resets to initial state)."""
        self.memory_file.write_text(
            "# Memories\n\n*No memories recorded yet.*\n",
            encoding="utf-8"
        )
