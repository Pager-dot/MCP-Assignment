import asyncio
from fastmcp import Client 
from fastmcp.client.transports import StreamableHttpTransport
async def main():
    
    try:
        transport = StreamableHttpTransport("http://localhost:8080/mcp")
        client = Client(transport=transport)
    except Exception as e:
        print(f" Failed to initialize client. Is your server running?")
        print(f" Error: {e}")
        return

    try:
        
        print("Client initialized. Ready to search...")
        keyword = input("Enter a keyword to search: ")

        async with client: 
            result = await client.call_tool("search_files_for_keyword", {"keyword": keyword})
        
        print("\n--- Gemini Enhanced Search Result ---\n")
        print(result.data)
        print("\n------------------------------------\n")

    except Exception as e:
        print(f"An error occurred: {e}")
        print("(Did you remember to start server.py in another terminal?)")


if __name__ == "__main__":
    asyncio.run(main())