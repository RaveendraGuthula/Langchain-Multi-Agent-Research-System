# from src.tools.tools import web_search, scrape_url
from src.pipelines.pipelines import run_research_pipeline
from rich import print




# result = web_search("how is the prime minister of bangladesh?")
# print(result)    

# scrape_result = scrape_url("https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/adding-a-license-to-a-repository")
# print(scrape_result)

result = run_research_pipeline("what is the impact of climate change on global agriculture?")

print("\n\nFinal Research Report:\n", result['report'])