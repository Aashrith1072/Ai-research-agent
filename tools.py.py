from langchain_community.tools import WikipediaQueryRun
from langchain_community.utilities import WikipediaAPIWrapper
from langchain_community.tools import DuckDuckGoSearchRun
from langchain.tools import Tool
from datetime import datetime

# 1. DuckDuckGo Search Tool
search = DuckDuckGoSearchRun()
search_tool = Tool(
    name="search",
    func=search.run,
    description="search the web for information"
)

# 2. Wikipedia Tool
api_wrapper = WikipediaAPIWrapper(top_k_results=1, doc_content_chars_max=1000)
wiki_tool = WikipediaQueryRun(api_wrapper=api_wrapper)

# 3. Custom Save to Text File Tool
def save_to_txt(data: str, file_name: str = "research_output.txt"):
    with open(file_name, "w", encoding="utf-8") as f:
        f.write(f"Research Output - {datetime.now()}\n\n")
        f.write(str(data))
    return "Saved successfully"

save_tool = Tool(
    name="save_text_to_file",
    func=save_to_txt,
    description="save structured research data to a text file"
)