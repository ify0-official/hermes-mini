"""
Hermes Mini - Test Suite

Tests for memory management and agent functionality.
"""

import unittest
from pathlib import Path
import tempfile
import shutil


class TestMemoryManager(unittest.TestCase):
    """Tests for MemoryManager class."""
    
    def setUp(self):
        from src.memory import MemoryManager
        self.manager = MemoryManager()
    
    def test_extract_memory_blocks(self):
        """Test extraction of memory blocks from text."""
        response = """Here's my answer to your question.
        
<memory_update>
- [2024-01-15] User prefers Python 3.10+
</memory_update>
"""
        clean, entries = self.manager.extract(response)
        
        self.assertNotIn("<memory_update>", clean)
        self.assertEqual(len(entries), 1)
        self.assertIn("User prefers Python 3.10+", entries[0])
    
    def test_extract_multiple_memories(self):
        """Test extraction of multiple memory blocks."""
        response = """First part.
        
<memory_update>
- [2024-01-15] First memory
- [2024-01-16] Second memory
</memory_update>

More text.

<memory_update>
- [2024-01-17] Third memory
</memory_update>
"""
        clean, entries = self.manager.extract(response)
        
        self.assertEqual(len(entries), 3)
        self.assertNotIn("memory_update", clean)
    
    def test_validate_entry_with_date(self):
        """Test validation of entries with proper dates."""
        valid_entry = "2024-01-15 User prefers async patterns"
        self.assertTrue(self.manager.validate_entry(valid_entry))
    
    def test_validate_entry_without_date(self):
        """Test validation fails for entries without dates."""
        invalid_entry = "User prefers async patterns"
        self.assertFalse(self.manager.validate_entry(invalid_entry))
    
    def test_format_entry(self):
        """Test formatting of memory entries."""
        formatted = self.manager.format_entry("User likes coffee")
        self.assertRegex(formatted, r"^- \[\d{4}-\d{2}-\d{2}\] User likes coffee$")


class TestMemoryStorage(unittest.TestCase):
    """Tests for MemoryStorage class."""
    
    def setUp(self):
        from src.memory import MemoryStorage
        self.temp_dir = tempfile.mkdtemp()
        self.memory_file = Path(self.temp_dir) / "test_memories.md"
        self.storage = MemoryStorage(str(self.memory_file))
    
    def tearDown(self):
        shutil.rmtree(self.temp_dir)
    
    def test_append_and_read(self):
        """Test appending and reading memories."""
        entries = ["2024-01-15 Test memory one"]
        count = self.storage.append_memories(entries)
        
        self.assertEqual(count, 1)
        content = self.storage.read_all()
        self.assertIn("Test memory one", content)
    
    def test_get_recent(self):
        """Test retrieving recent memories."""
        for i in range(10):
            self.storage.append_memories([f"2024-01-{i+1:02d} Memory {i}"])
        
        recent = self.storage.get_recent(limit=5)
        self.assertEqual(len(recent), 5)
    
    def test_search(self):
        """Test searching memories."""
        self.storage.append_memories(["2024-01-15 User prefers Python"])
        self.storage.append_memories(["2024-01-16 Project uses FastAPI"])
        
        results = self.storage.search("Python")
        self.assertEqual(len(results), 1)
        self.assertIn("Python", results[0])


class TestHermesAgent(unittest.TestCase):
    """Tests for HermesAgent class."""
    
    def setUp(self):
        from src.agent import HermesAgent
        self.temp_dir = tempfile.mkdtemp()
        
        # Create minimal config files
        (Path(self.temp_dir) / "SOUL.md").write_text("# Soul\nBe helpful.")
        (Path(self.temp_dir) / "USER.md").write_text("# User\nNo preferences yet.")
        (Path(self.temp_dir) / "CONTEXT.md").write_text("# Context\nNo active projects.")
        
        self.agent = HermesAgent(config_dir=self.temp_dir)
    
    def tearDown(self):
        shutil.rmtree(self.temp_dir)
    
    def test_initialization(self):
        """Test agent initializes with config files."""
        self.assertIn("Be helpful", self.agent.soul)
        self.assertIsNotNone(self.agent.memory_manager)
        self.assertIsNotNone(self.agent.memory_storage)
    
    def test_get_system_prompt(self):
        """Test system prompt generation."""
        prompt = self.agent.get_system_prompt()
        
        self.assertIn("SOUL", prompt)
        self.assertIn("USER", prompt)
        self.assertIn("MEMORY PROTOCOL", prompt)
    
    def test_process_response(self):
        """Test response processing with memory extraction."""
        response = """Sure, I can help with that.
        
<memory_update>
- 2024-01-15 User wants to build a chatbot
</memory_update>
"""
        result = self.agent.process_response(response)
        
        self.assertEqual(result["memories_saved"], 1)
        self.assertNotIn("memory_update", result["response"])


if __name__ == "__main__":
    unittest.main()
