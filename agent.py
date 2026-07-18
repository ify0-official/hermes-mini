import re
from pathlib import Path

MEMORY_FILE = Path("MEMORY.md")

def extract_and_save_memory(response_text: str) -> str:
    """Extracts <memory_update> blocks and appends to MEMORY.md"""
    pattern = r"<memory_update>(.*?)</memory_update>"
    matches = re.findall(pattern, response_text, re.DOTALL)
    
    clean_response = re.sub(pattern, "", response_text, flags=re.DOTALL).strip()
    
    if matches:
        with open(MEMORY_FILE, "a", encoding="utf-8") as f:
            for match in matches:
                f.write(match.strip() + "\n")
        print(f"[MEM] Saved {len(matches)} memory update(s)")
    
    return clean_response

# In your chat loop, replace the print statement:
# assistant_msg = response["choices"][0]["message"]["content"]
# clean_msg = extract_and_save_memory(assistant_msg)
# print(f"Hermes: {clean_msg}\n")