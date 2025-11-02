import os
from pathlib import Path
import asyncio
from fastmcp import FastMCP, Context
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env file.")
genai.configure(api_key=api_key)

SEARCH_DIR = Path("./searchable_files")
os.makedirs(SEARCH_DIR, exist_ok=True)

mcp = FastMCP(name="FileSearchServer")

@mcp.tool()
async def search_files_for_keyword(keyword: str, ctx: Context) -> str:
    """
    Searches for a keyword in files, then uses Gemini to summarize findings.
    """
    await ctx.info(f"Starting search for '{keyword}' in '{SEARCH_DIR}'...")
    results = []
    found_count = 0

    for file_path in SEARCH_DIR.rglob("*"):
        if file_path.is_file():
            try:
                if file_path.suffix in ['.txt', '.md', '.py', '.log', '.json', '.yaml']:
                    content = file_path.read_text(encoding='utf-8')
                    if keyword.lower() in content.lower():
                        snippet = content[:500] 
                        results.append(f"--- START {file_path.name} ---\n{snippet}\n--- END {file_path.name} ---\n\n")
                        found_count += 1
            except UnicodeDecodeError:
                await ctx.warning(f"Could not decode {file_path.name} as text.")
            except Exception as e:
                await ctx.error(f"Error reading {file_path.name}: {e}")

    if found_count == 0:
        return f"No matches for '{keyword}' found in {SEARCH_DIR}."

    model = genai.GenerativeModel("gemini-2.0-flash")
    prompt = f"""
    The user is searching for the keyword '{keyword}'.
    I found {found_count} files containing this keyword.
    Here are snippets from those files:

    {''.join(results)}

    Please provide a concise summary of what these files are about, based on the context of the keyword.
    """

    try:
        gemini_response = await model.generate_content_async(prompt)
        return f"🔍 Found '{keyword}' in {found_count} file(s):\n\n{gemini_response.text}"
    except Exception as e:
        await ctx.error(f"Gemini summarization failed: {e}")
        return f"Found {found_count} matches but failed to summarize: {e}"


if __name__ == "__main__":
    print(f"Starting {mcp.name}...")
    print("\nServer is ready and waiting for connections.")
    
    mcp.run(transport="http", port=8080)