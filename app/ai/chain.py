from langchain_groq import ChatGroq
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage
from langgraph.graph import StateGraph, END
from typing import TypedDict
from sqlalchemy.ext.asyncio import AsyncSession
from app.config import settings
from app.ai.prompts import SYSTEM_PROMPT
from app.ai.memory import (
    get_memories,
    get_conversation_history,
    save_message,
    extract_memory_save_memories
)


# llm = ChatGoogleGenerativeAI()
#     google_api_key=settings.GEMINI_API_KEY,
#     model=settings.GEMINI_MODE


llm = ChatGroq(
    api_key=settings.GROQ_API_KEY,
    model=settings.GROQ_MODE
)


class ChatState(TypedDict):
    user_id: int
    user_message: str
    history: str
    memories: str
    response: str
    db: AsyncSession



async def memory_node(state: ChatState) -> ChatState:
    """Xotira va tarixni olish"""
    db = state['db']
    user_id = state['user_id']

    history = await get_conversation_history(db, user_id)
    memories = await get_memories(db, user_id)


    return {**state, "history": history, "memories": memories}



async def response_node(state: ChatState) -> ChatState:
    """AI javob berish"""
    system_prompt = SYSTEM_PROMPT.format(
        memories=state['memories'],
        history=state['history']
    )

    messages = [SystemMessage(content=system_prompt)]

    if state['history']:

        lines = state['history'].strip().split('\n')

        last_20_lines = lines[-20:]

        for line in last_20_lines:
            if line.startswith('Sen:'):
                messages.append(HumanMessage(content=line[4:].strip()))
            elif line.startswith('Aiden:'):
                messages.append(AIMessage(content=line[6:].strip()))

    messages.append(HumanMessage(content=state['user_message']))

    response = await llm.ainvoke(messages)

    return {**state, "response": response.content}


async def save_node(state: ChatState) -> ChatState:
    """Suhbatni saqlash va xotira ajratish"""
    db = state['db']
    user_id = state['user_id']

    await save_message(db, user_id, 'user', state['user_message'])
    await save_message(db, user_id, 'assistant', state['response'])

    await extract_memory_save_memories(
        db, user_id,
        state['user_message'],
        state['response']
    )
    return state


# LangGraph
def build_graph():
    graph = StateGraph(ChatState)

    graph.add_node("memory", memory_node)
    graph.add_node("response", response_node)
    graph.add_node("save", save_node)


    graph.set_entry_point("memory")
    graph.add_edge("memory", 'response')
    graph.add_edge("response", 'save')
    graph.add_edge("save", END)

    return graph.compile()


chat_graph = build_graph()


async def process_message(db: AsyncSession, user_id: int, message: str) -> str:
    """Asosiy funksiya — xabar yuborish"""
    state = ChatState(
        user_id=user_id,
        user_message=message,
        history="",
        memories="",
        response="",
        db=db
    )

    result = await chat_graph.ainvoke(state)
    return result['response']


























