from agent import build_agent

agent = build_agent()

def main():
    print("===== ReAct AI Assistant =====")
    while True:
        query = input("\nYou: ")
        if query.lower() in ["exit", "quit"]:
            print("Goodbye!")
            break
        response = agent.invoke({
            "messages": [
                {"role": "user", "content": query}
            ]
        })
        content = response["messages"][-1].content
        if isinstance(content, list):
            text_result = "".join(
                block["text"]
                for block in content
                if isinstance(block, dict)
                and block.get("type") == "text"
            )
        else:
            text_result = content
        print("\nAI:", text_result)

if __name__ == "__main__":
    main()
