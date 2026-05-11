from agents import build_search_agent, build_reader_agent, writer_chain, critic_chain

def run_research_pipeline(query: str) -> dict:
  state = {}

  #search agent
  print("\nRunning search agent...")
  search_agent = build_search_agent()
  search_result = search_agent.invoke({
    "messages": [{"role": "user", "content": "find relevant information about the following query: " + query}]
  })
  state["search_results"] = search_result["messages"][-1].content
  print("\nSearch result: ", state["search_results"])

  #reader agent
  print("\nRunning reader agent...")  
  reader_agent = build_reader_agent()
  reader_result = reader_agent.invoke({
    "messages": [{"role": "user", "content":  
            f"Based on the following search results about '{topic}', "
            f"pick the most relevant URL and scrape it for deeper content.\n\n"
            f"Search Results:\n{state['search_results'][:800]}"
    }]
  })
  state["reader_result"] = reader_result["messages"][-1].content
  print("\nReader result: ", state["reader_result"])

  #writer chain
  print("\nRunning writer chain...")
  research_combined = (
    f"SEARCH RESULTS:\n{state['search_results']}\n\n"
    f"DETAILED SCRAPED CONTENT:\n{state['reader_result']}\n\n"
  )
  state["report"] = writer_chain.invoke({
    "topic": query,
    "research": research_combined
  })
  print("\nReport: ", state["report"])

  #critic report
  print("\nRunning critic chain...")
  state["feedback"] = critic_chain.invoke({
    "report": state["report"]
  })
  print("\nCritic Report: ", state["feedback"])

  return state

if __name__ == "__main__":
  topic = input("\nEnter a research topic: ")
  run_research_pipeline(topic)
