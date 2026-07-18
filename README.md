# Hermes Agent Framework

A lightweight AI agent framework with persistent memory capabilities for maintaining context across conversations.

## Overview

Hermes is designed to enable AI assistants to remember important information, user preferences, and project context across multiple sessions. The framework uses a simple yet effective memory protocol that allows the AI to selectively store and retrieve contextual information.

## Features

- **Persistent Memory**: Store and retrieve important context across sessions via `MEMORY.md`
- **User Profiling**: Track user preferences, history, and requirements in `USER.md`
- **Context Management**: Maintain project-specific context in `CONTEXT.md`
- **Soul Configuration**: Define AI personality and behavioral guidelines in `SOUL.md`
- **Lightweight Design**: Minimal dependencies, easy to integrate

## Project Structure

```
├── agent.py          # Core agent logic with memory extraction
├── MEMORY.md         # Persistent memory storage
├── USER.md           # User profile and preferences
├── CONTEXT.md        # Project/session context
├── SOUL.md           # AI personality and behavior guidelines
├── ai/               # AI documentation and guidelines
├── README.md         # This file
├── LICENSE           # MIT License
└── .gitignore        # Git ignore rules
```

## Installation

No external dependencies required beyond Python 3.6+.

```bash
# Clone the repository
git clone <repository-url>
cd hermes-agent
```

## Usage

### Basic Integration

```python
from agent import extract_and_save_memory

# In your chat loop
assistant_msg = response["choices"][0]["message"]["content"]
clean_msg = extract_and_save_memory(assistant_msg)
print(f"Assistant: {clean_msg}\n")
```

### Memory Protocol

When the AI identifies important information to remember, it outputs a memory block:

```xml
<memory_update>
- [YYYY-MM-DD] Concise fact/decision/context
</memory_update>
```

The `extract_and_save_memory` function automatically:
1. Extracts all `<memory_update>` blocks
2. Appends them to `MEMORY.md`
3. Returns the cleaned response without memory tags

## Configuration Files

### MEMORY.md
Stores chronological memory updates. Format:
```markdown
- [YYYY-MM-DD] Description of the memory item
```

### USER.md
Contains user-specific information:
- Personal preferences
- Work history
- Likes/dislikes
- Requirements and constraints

### CONTEXT.md
Maintains current project or session context including:
- Active projects
- Current goals
- Relevant technical details

### SOUL.md
Defines the AI's personality and behavioral guidelines:
- Communication style
- Problem-solving approach
- Ethical considerations

## AI Directory

The `ai/` directory contains documentation for AI assistants:
- Guidelines for interacting with the repository
- Memory management best practices
- User preference summaries

## Best Practices

1. **Selective Memory**: Only store non-trivial, relevant information
2. **Concise Updates**: Keep memory entries brief and factual
3. **Natural Acknowledgment**: Acknowledge information naturally before storing
4. **Regular Review**: Periodically review and prune outdated memories

## License

MIT License - See [LICENSE](LICENSE) for details.

## Contributing

Contributions are welcome! Please ensure any changes maintain the lightweight nature of the framework.
