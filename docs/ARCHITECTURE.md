# Architecture Decision Record

## Overview

This document explains the architectural decisions made for Hermes Mini.

## Core Philosophy

**Minimalism First**: Strip away everything non-essential. Keep only memory, soul, and context.

### What We Removed

- ❌ Telegram integration
- ❌ TTS (Text-to-Speech)
- ❌ Complex orchestration layers
- ❌ Multiple backend support
- ❌ Plugin systems

### What We Kept

- ✅ Memory extraction and persistence
- ✅ Soul/personality configuration
- ✅ User profile management
- ✅ Context tracking
- ✅ Clean, testable code

## Directory Structure Decisions

### 1. `src/` for Source Code

**Decision**: All Python code lives in `src/` with submodules.

**Rationale**:
- Clear separation between code and configuration
- Easy to package and distribute
- Follows Python best practices
- Prevents import confusion

**Alternatives Considered**:
- Flat structure (like original `agent.py`)
  - Rejected: Doesn't scale, hard to maintain
- `hermes_mini/` package name
  - Rejected: Overly verbose for internal imports

### 2. `docs/instructions/` for AI Guidance

**Decision**: Separate directory for AI-specific instructions.

**Rationale**:
- **Separation of Concerns**: Human docs vs AI instructions
- **Dynamic Loading**: Can be loaded as part of system prompts
- **Version Control**: Track changes to AI behavior separately
- **Clarity**: AIs know exactly where to find their instructions

**Files**:
- `SYSTEM.md`: Complete system prompt template
- `MEMORY_PROTOCOL.md`: Detailed memory rules
- `README.md`: Navigation for AI assistants

**Alternatives Considered**:
- Keep in root (like original `ai/`)
  - Rejected: Mixed human/AI content was confusing
- Embed in code as strings
  - Rejected: Hard to update, not version-controlled clearly

### 3. `runtime/` for Generated Data

**Decision**: Runtime-generated data lives in `runtime/`.

**Rationale**:
- **Clear Boundary**: Separates static config from dynamic data
- **Git Safety**: Easy to add to `.gitignore`
- **Organization**: Memories, caches, profiles grouped together
- **Portability**: Can be cleared/reset without affecting code

**Structure**:
```
runtime/
├── memories/
│   └── memories.md    # Persistent memory storage
└── profiles/          # Future: user profile cache
```

**Alternatives Considered**:
- Store memories in root (`MEMORY.md`)
  - Rejected: Clutters root, mixes static/dynamic
- Use database/SQLite
  - Rejected: Violates minimalism, adds dependencies

### 4. Three Config Files (SOUL, USER, CONTEXT)

**Decision**: Maintain three separate configuration files.

**Rationale**:
- **Different Update Frequencies**:
  - SOUL: Rarely changes (AI identity)
  - USER: Evolves over time (user profile)
  - CONTEXT: Changes per session/project
  
- **Reusability**:
  - Same SOUL across multiple users
  - Same USER across multiple projects
  - Clean CONTEXT switching

- **Cognitive Clarity**:
  - Who am I? → SOUL
  - Who is the user? → USER
  - What are we doing? → CONTEXT

**Alternatives Considered**:
- Single config file
  - Rejected: Hard to manage, unclear boundaries
- YAML/JSON configs
  - Rejected: Markdown is more readable for AI and humans

### 5. Module Separation (memory/, agent/, utils/)

**Decision**: Split functionality into focused modules.

**Rationale**:
- **Single Responsibility**: Each module does one thing well
- **Testability**: Easy to test components independently
- **Maintainability**: Clear boundaries, easier debugging
- **Extensibility**: Add features without touching core

**Module Responsibilities**:
- `memory/manager.py`: Extraction and validation logic
- `memory/storage.py`: File I/O and search operations
- `agent/core.py`: Orchestration and system prompt building
- `utils/parsers.py`: Reusable parsing helpers

**Alternatives Considered**:
- Single `agent.py` file (original approach)
  - Rejected: Hard to test, violates SRP
- Class-based inheritance hierarchy
  - Rejected: Over-engineering for this use case

## Memory Protocol Design

### XML Tags for Memory Extraction

**Decision**: Use `<memory_update>` tags for memory blocks.

**Rationale**:
- **Clear Boundaries**: Easy regex extraction
- **Human Readable**: Visible in raw text
- **LLM Friendly**: Common pattern in training data
- **Non-Intrusive**: Removed from final output

**Pattern**:
```xml
<memory_update>
- [YYYY-MM-DD] Concise factual statement
</memory_update>
```

**Alternatives Considered**:
- JSON blocks
  - Rejected: More verbose, less natural for LLMs
- Special comment syntax
  - Rejected: Less visible, harder to parse
- Function calls
  - Rejected: Requires structured output mode

### Date Format in Memories

**Decision**: Require YYYY-MM-DD format in all entries.

**Rationale**:
- **Sorting**: Chronological ordering is trivial
- **Parsing**: Easy regex validation
- **Clarity**: Immediately clear when something was stored
- **ISO Standard**: Internationally recognized

**Alternatives Considered**:
- Unix timestamps
  - Rejected: Not human-readable
- Natural language dates
  - Rejected: Hard to parse, ambiguous
- Auto-add dates (no user input)
  - Rejected: Less flexible, AI should control dating

## Testing Strategy

### Unit Tests Only

**Decision**: Focus on unit tests, skip integration tests initially.

**Rationale**:
- **Speed**: Fast feedback loop
- **Simplicity**: No external dependencies needed
- **Coverage**: Test core logic thoroughly
- **Minimalism**: Matches project philosophy

**Test Categories**:
- Memory extraction and validation
- Storage operations
- Agent initialization
- System prompt generation

**Alternatives Considered**:
- Full integration tests with mock LLM
  - Rejected: Adds complexity, slower CI
- Property-based testing
  - Rejected: Overkill for current scope

## Configuration Loading

### File-Based, Not Environment Variables

**Decision**: Load config from markdown files, not env vars.

**Rationale**:
- **Readability**: Markdown is self-documenting
- **Version Control**: Track changes over time
- **AI Accessible**: AI can read and suggest updates
- **Human Friendly**: Easy to edit manually

**Alternatives Considered**:
- Environment variables
  - Rejected: Hard to manage, not AI-accessible
- Database configuration
  - Rejected: Adds dependencies, over-engineering
- YAML/JSON configs
  - Rejected: Less readable for long-form text

## Future Considerations

### What Might Change

1. **Storage Backend**: Could add SQLite option for large-scale deployments
2. **Config Format**: Might support YAML for programmatic access
3. **Plugin System**: If demand arises, but keep optional
4. **API Layer**: REST API for remote access (separate package)

### What Won't Change

1. **Core Philosophy**: Minimalism is non-negotiable
2. **Memory Protocol**: XML tags are fundamental
3. **Three Config Files**: Proven effective separation
4. **Markdown First**: Human and AI readability priority

## Conclusion

Every architectural decision in Hermes Mini serves the core philosophy:
**Memory, Soul, Context. Nothing more. Nothing less.**

The structure enables:
- Clean separation of concerns
- Easy testing and maintenance
- Clear AI instructions
- Minimal cognitive load
- Future extensibility without bloat
