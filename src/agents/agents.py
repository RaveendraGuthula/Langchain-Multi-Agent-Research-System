from langchain.agents import create_agent
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from src.tools.tools import web_search , scrape_url
from dotenv import load_dotenv
import os

load_dotenv()

# Model Initialization
llm = ChatGroq(
    model_name="openai/gpt-oss-20b",
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0,
)



# 1st Agent: Search Agent
def build_search_agent():
    """
    Build and return a search agent that can perform web searches
    """
    tools = [web_search]
    prompt = ChatPromptTemplate.from_template(
        "You are a helpful assistant. You can perform web searches. "
        "Use the tools provided to answer user queries."
    )
    output_parser = StrOutputParser()

    agent = create_agent(
        model=llm,
        tools=tools,
        # system_prompt=prompt,
        # response_format=output_parser,
        # debug=True
    )
    return agent


# 2nd Agent: Reader Agent
def build_reader_agent():
    """
    Build and return a reader agent that can scrape and read content from URLs
    """
    tools = [scrape_url]
    prompt = ChatPromptTemplate.from_template(
        "You are a helpful assistant. You can scrape and read content from URLs. "
        "Use the tools provided to answer user queries."
    )
    output_parser = StrOutputParser()

    agent = create_agent(
        model=llm,
        tools=tools,
        # system_prompt=prompt,
        # response_format=output_parser,
        # debug=True                                
    )
    return agent


# write chain

write_prompt = ChatPromptTemplate.from_messages(
    [
    ("system", "You are an expert research writer. Write clear, structured and insightful reports."),
    ("human", """Write a detailed research report on the topic below.

    Topic: {topic}

    Research Gathered:
    {research}

    Structure the report as:
    - Introduction
    - Key Findings (minimum 3 well-explained points)
    - Conclusion
    - Sources (list all URLs found in the research)

    Be detailed, factual and professional."""),
    ]
)

writer_chain = write_prompt | llm | StrOutputParser()



#critic_chain

critic_prompt = ChatPromptTemplate. from_messages ([
("system", "You are a sharp and constructive research critic. Be honest and specific."),
("human", """Review the research report below and evaluate it strictly.

Report:
{report}

Respond in this exact format:

Score: X/10

Strengths:
- ...
- ...

Areas to Improve:
- ...
- ...

One line verdict:
... """),
])

critic_chain = critic_prompt | llm | StrOutputParser()