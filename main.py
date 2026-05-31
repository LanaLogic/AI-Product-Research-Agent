import os
from dotenv import load_dotenv

from langchain_openai import ChatOpenAI
from langchain.agents import create_agent
from langchain_core.messages import AIMessage, HumanMessage, ToolMessage
from langgraph.errors import GraphRecursionError

from tools import tools
from prompts import PRODUCT_RESEARCH_SYSTEM_PROMPT

TRACE_ENABLED = True


load_dotenv()


llm = ChatOpenAI(model="gpt-4.1-mini", temperature=0)

agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt=PRODUCT_RESEARCH_SYSTEM_PROMPT,
)


try:
    response = agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": "Проанализируй идею: AI-сервис для создания дизайн интерьера.",
                }
            ]
        },
        config={"recursion_limit": 10},
    )
except GraphRecursionError:
    print(
        "Агент остановлен: достигнут лимит итераций (10) без финального ответа. "
        "Упростите задачу или увеличьте recursion_limit."
    )
else:
    if TRACE_ENABLED:
        print("=== Agent trace ===")
        for message in response["messages"]:
            if isinstance(message, HumanMessage):
                continue

            if isinstance(message, AIMessage):
                tool_calls = getattr(message, "tool_calls", None) or []
                thought = (message.content or "").strip()
                if thought:
                    print(f"Thought: {thought}")
                elif tool_calls:
                    print("Thought: Нужно вызвать инструмент.")

                for call in tool_calls:
                    action = call.get("name", "unknown_tool")
                    action_input = call.get("args", {})
                    print(f"Action: {action}")
                    print(f"Action Input: {action_input}")
                continue

            if isinstance(message, ToolMessage):
                print(f"Observation: {message.content}")

    final_answer = response["messages"][-1].content
    print(f"\nFinal Answer: {final_answer}")