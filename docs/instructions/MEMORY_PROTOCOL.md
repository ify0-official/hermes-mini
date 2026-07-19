# MEMORY PROTOCOL

This document defines the complete memory protocol for Hermes Mini.

## Overview

The memory system enables persistent context across conversation sessions by storing important information in a structured format.

## Memory Storage Location

```
runtime/memories/memories.md
```

## Memory Entry Format

Each memory entry follows this format:

```markdown
- [YYYY-MM-DD] Concise factual statement
```

### Components

1. **Prefix**: `- [` indicates a list item
2. **Date**: `YYYY-MM-DD` format (e.g., `2024-01-15`)
3. **Content**: Clear, factual statement

## Creating Memories

### Step 1: Identify Important Information

Store information that is:
- **Non-trivial**: Not obvious or temporary
- **Relevant**: Affects future interactions
- **Factual**: Can be stated objectively
- **Enduring**: Remains relevant across sessions

### Step 2: Acknowledge Naturally

In your response, naturally acknowledge what you're storing:

> "I've noted that you prefer async/await patterns."

### Step 3: Add Memory Block

At the **END** of your response, add:

```xml
<memory_update>
- [2024-01-15] User prefers async/await pattern for I/O operations
</memory_update>
```

### Step 4: System Processing

The system automatically:
1. Extracts content from `<memory_update>` tags
2. Validates each entry
3. Appends to `runtime/memories/memories.md`
4. Removes tags from visible response

## Memory Categories

### User Preferences
Communication style, technical preferences, constraints

**Examples:**
- `[2024-01-15] User prefers Python 3.10+ for all projects`
- `[2024-01-16] User likes concise responses without excessive explanation`

### Project Decisions
Architecture choices, technology stacks, key implementations

**Examples:**
- `[2024-01-17] Project uses FastAPI backend with PostgreSQL database`
- `[2024-01-18] Decided to use pytest for testing framework`

### Context Information
Current goals, active projects, important deadlines

**Examples:**
- `[2024-01-19] Current focus: Building REST API for user management`
- `[2024-01-20] Project deadline: End of Q1 2024`

### Historical Notes
Past challenges, solutions found, lessons learned

**Examples:**
- `[2024-01-21] Previous attempt at caching caused race conditions`
- `[2024-01-22] Solution: Use Redis with proper locking mechanism`

## Quality Guidelines

### ✅ Good Memories

- Specific and actionable
- Include dates
- Factual and objective
- Non-redundant
- Enduring relevance

### ❌ Bad Memories

- Obvious statements
- Temporary information
- Vague or ambiguous
- Redundant with existing memories
- Trivial details

## Memory Management

### Reading Memories

On session start, the agent loads:
- Recent memories (last 5-10 entries)
- Search results for relevant queries

### Searching Memories

Use specific keywords to find relevant past information.

### Pruning Memories

Periodically review and:
- Remove outdated entries
- Consolidate related items
- Keep only actionable information

## Technical Implementation

### Extraction Pattern

```python
pattern = r"<memory_update>(.*?)</memory_update>"
```

### Validation Rules

1. Must contain date in YYYY-MM-DD format
2. Minimum length: 5 characters
3. Must be factual statement

### Storage Process

1. Extract all `<memory_update>` blocks
2. Parse individual entries
3. Validate each entry
4. Append valid entries to file
5. Return cleaned response

## Best Practices

1. **Be Selective**: Quality over quantity
2. **Check First**: Review existing memories before adding
3. **Stay Concise**: One clear fact per entry
4. **Date Everything**: Always include current date
5. **Natural Flow**: Don't force memories into every response

## Troubleshooting

### Memory Not Saving?

- Verify `<memory_update>` tags are properly formatted
- Check that entries have valid dates
- Ensure file permissions allow writing

### Too Many Memories?

- Review and consolidate related entries
- Remove superseded or outdated information
- Focus on actionable, relevant items

### Context Lost?

- Re-read full memory file
- Check CONTEXT.md for project state
- Review recent entries specifically
