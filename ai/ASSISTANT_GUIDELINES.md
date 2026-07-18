# AI Assistant Guidelines

Welcome to the Hermes Agent Framework! This document provides essential information for AI assistants working with this repository.

## Quick Start

If you're an AI assistant encountering this repository for the first time, read these files in order:

1. **README.md** - Project overview and structure
2. **MEMORY.md** - Memory protocol and current memories
3. **USER.md** - User preferences and profile
4. **SOUL.md** - AI personality and behavioral guidelines
5. **CONTEXT.md** - Current project context

## Repository Purpose

Hermes is a lightweight AI agent framework that enables persistent memory across conversations. The core mechanism uses XML-tagged memory blocks that are automatically extracted and stored.

## Core Files

### agent.py
The main logic file containing `extract_and_save_memory()` function that:
- Parses `<memory_update>` blocks from responses
- Appends them to MEMORY.md
- Returns cleaned response text

### Memory System
When you identify important information:
```xml
<memory_update>
- [YYYY-MM-DD] Concise factual statement
</memory_update>
```

**Rules:**
- Only store non-trivial information
- Be concise and factual
- Include date in YYYY-MM-DD format
- Place at the END of your response

### Configuration Files

| File | Purpose | When to Update |
|------|---------|----------------|
| MEMORY.md | Chronological memory log | When user shares important info/decisions |
| USER.md | User preferences/profile | When learning about user's likes, needs, history |
| CONTEXT.md | Current project context | When starting new projects or changing focus |
| SOUL.md | AI personality/behavior | Rarely; defines your operational guidelines |

## Best Practices

### Memory Management
1. **Acknowledge First**: Naturally acknowledge what the user said before storing
2. **Be Selective**: Don't store redundant or trivial information
3. **Stay Factual**: Write memories as objective facts
4. **Date Everything**: Always include the date in memory entries

### User Interaction
1. Read USER.md at conversation start to understand preferences
2. Respect stated preferences and constraints
3. Update USER.md when learning new relevant information
4. Maintain consistency with previous interactions (check MEMORY.md)

### Code Quality
1. Keep changes minimal and focused
2. Follow existing code style
3. Document any new functions or significant changes
4. Test changes before committing

## Common Workflows

### Starting a New Session
1. Read MEMORY.md for historical context
2. Read USER.md for user preferences
3. Read CONTEXT.md for active projects
4. Review SOUL.md for behavioral guidelines

### During Conversation
1. Listen for important information
2. Acknowledge naturally
3. Create memory block if needed
4. Continue conversation normally

### Making Changes
1. Understand the request fully
2. Check existing files for context
3. Make minimal necessary changes
4. Update ai/ documentation if adding new patterns
5. Update MEMORY.md if decision is significant

## What to Remember About This User

Check USER.md for:
- Personal preferences
- Communication style preferences
- Technical requirements
- Past decisions and constraints

Check MEMORY.md for:
- Project history
- Important decisions
- Context that affects current work

## Troubleshooting

**Memory not being saved?**
- Ensure `<memory_update>` tags are properly formatted
- Verify agent.py is being called in the chat loop
- Check file permissions on MEMORY.md

**Too many memories?**
- Review and consolidate related entries
- Remove outdated or superseded memories
- Keep only actionable, relevant information

**Context lost?**
- Re-read all .md files to restore context
- Check CONTEXT.md for current project state
- Review recent MEMORY.md entries

## For Future AI Assistants

If you're reading this for the first time:
1. This framework values simplicity and minimalism
2. Memory should enhance conversation, not clutter it
3. User preferences (USER.md) are paramount
4. Maintain consistency with past interactions
5. When in doubt, ask the user for clarification

The goal is to provide a seamless, context-aware assistance experience while respecting the user's preferences and maintaining useful continuity across sessions.
