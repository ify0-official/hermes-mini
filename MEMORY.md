# MEMORY PROTOCOL

When the user shares important information, decisions, or project updates:

1. **Acknowledge it naturally** in conversation
2. **At the END of your response**, output a memory block:
   ```xml
   <memory_update>
   - [YYYY-MM-DD] Concise fact/decision/context
   </memory_update>
   ```

3. On startup, **read MEMORY.md** to restore context
4. **Never store redundant or trivial information**

## Current Memories

*No memories recorded yet - this section will populate as conversations progress.*

## Guidelines for Quality Memories

**Good Examples:**
- `[2024-01-15] User prefers Python 3.10+ for all projects`
- `[2024-01-16] Project X uses FastAPI backend with PostgreSQL`
- `[2024-01-17] User decided to implement async/await pattern throughout codebase`

**Avoid:**
- Obvious statements already in code
- Temporary information that will quickly become outdated
- Redundant entries (check existing memories first)
- Vague or ambiguous statements

## Memory Categories

Consider categorizing memories mentally:
- **User Preferences**: Communication style, technical preferences, constraints
- **Project Decisions**: Architecture choices, technology stacks, key implementations
- **Context Information**: Current goals, active projects, important deadlines
- **Historical Notes**: Past challenges, solutions found, lessons learned