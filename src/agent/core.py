"""
Hermes Mini - Core Agent

Main agent class that orchestrates memory management and chat interactions.
"""

import re
from pathlib import Path
from typing import Optional, Dict, Any

from ..memory import MemoryManager, MemoryStorage


class HermesAgent:
    """
    Main Hermes Agent class for managing conversations with persistent memory.
    
    Attributes:
        config_dir: Directory containing configuration files
        memory_manager: MemoryManager instance for extraction
        memory_storage: MemoryStorage instance for persistence
        soul: AI personality guidelines
        user_profile: User preferences
        context: Current project context
    """
    
    def __init__(self, config_dir: str = "."):
        """
        Initialize HermesAgent.
        
        Args:
            config_dir: Directory containing SOUL.md, USER.md, CONTEXT.md
        """
        self.config_dir = Path(config_dir)
        self.memory_manager = MemoryManager()
        self.memory_storage = MemoryStorage()
        
        # Load configuration files
        self.soul = self._load_file("SOUL.md")
        self.user_profile = self._load_file("USER.md")
        self.context = self._load_file("CONTEXT.md")
        self.memory = self.memory_storage.read_all()
    
    def _load_file(self, filename: str) -> str:
        """
        Load a configuration file.
        
        Args:
            filename: Name of the file to load
            
        Returns:
            File content as string, or empty string if not found
        """
        filepath = self.config_dir / filename
        if filepath.exists():
            return filepath.read_text(encoding="utf-8")
        return ""
    
    def get_system_prompt(self) -> str:
        """
        Construct the full system prompt from all configuration files.
        
        Returns:
            Complete system prompt string
        """
        sections = []
        
        if self.soul:
            sections.append("## SOUL - Personality & Guidelines\n" + self.soul)
        
        if self.user_profile:
            sections.append("## USER Profile\n" + self.user_profile)
        
        if self.context:
            sections.append("## CONTEXT\n" + self.context)
        
        if self.memory:
            sections.append("## MEMORY\n" + self.memory)
        
        # Add memory protocol instructions
        sections.append("""
## MEMORY PROTOCOL

When you identify important information to remember:
1. Acknowledge it naturally in your response
2. At the END of your response, add a memory block:

<memory_update>
- [YYYY-MM-DD] Concise factual statement
</memory_update>

Rules:
- Only store non-trivial, meaningful information
- Include dates in YYYY-MM-DD format
- Be concise and factual
- Place memory blocks at the END of responses
""")
        
        return "\n\n".join(sections)
    
    def process_response(self, response_text: str) -> Dict[str, Any]:
        """
        Process an AI response, extracting and saving memories.
        
        Args:
            response_text: Raw AI response text
            
        Returns:
            Dictionary with cleaned response and metadata
        """
        clean_response, entries = self.memory_manager.extract(response_text)
        
        # Filter valid entries and save
        valid_entries = [e for e in entries if self.memory_manager.validate_entry(e)]
        
        saved_count = 0
        if valid_entries:
            saved_count = self.memory_storage.append_memories(valid_entries)
        
        return {
            "response": clean_response,
            "memories_extracted": len(entries),
            "memories_saved": saved_count,
            "entries": valid_entries
        }
    
    def chat(self, user_message: str, llm_callback) -> str:
        """
        Handle a complete chat turn.
        
        Args:
            user_message: User's input message
            llm_callback: Function that takes (system_prompt, user_message) and returns response
            
        Returns:
            Cleaned AI response (without memory tags)
        """
        system_prompt = self.get_system_prompt()
        
        # Get response from LLM
        raw_response = llm_callback(system_prompt, user_message)
        
        # Process and save memories
        result = self.process_response(raw_response)
        
        if result["memories_saved"] > 0:
            print(f"[MEM] Saved {result['memories_saved']} memory update(s)")
        
        return result["response"]
    
    def refresh_memory(self):
        """Refresh memory from storage (call after external changes)."""
        self.memory = self.memory_storage.read_all()
    
    def get_recent_memories(self, limit: int = 5) -> list:
        """
        Get recent memory entries.
        
        Args:
            limit: Maximum number of memories to retrieve
            
        Returns:
            List of recent memory strings
        """
        return self.memory_storage.get_recent(limit)
    
    def search_memories(self, query: str) -> list:
        """
        Search memories for a query.
        
        Args:
            query: Search string
            
        Returns:
            List of matching memory strings
        """
        return self.memory_storage.search(query)
