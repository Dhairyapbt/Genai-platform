
from app.guardrails.input_guardrails import check_input_guardrails

import uuid

from langchain_openai import ChatOpenAI

from app.ai.memory import save_turn, load_history
from app.rag.retriever import retrieve_context
from app.rag.prompts import grounded_prompt
from app.core.cost import estimate_cost
from app.core.tracing import trace_span
from app.guardrails.input_guardrails import check_input_guardrails
from app.guardrails.output_guardrails import check_output_guardrails

llm = ChatOpenAI(model="gpt-4o-mini")


async def run_agent(user_input: str, session_id: str = "session-1"):
    # ------------------------------------
    # 0️⃣ Request metadata
    # ------------------------------------
    trace_id = str(uuid.uuid4())[:8]
    print(f"\n🧠 New request | trace_id={trace_id} | session={session_id}")

    # ------------------------------------
    # 1️⃣ INPUT GUARDRAILS  ← PUT IT HERE
    # ------------------------------------
    issues = check_input_guardrails(user_input)

    if issues:
        warning = "⚠️ Request blocked due to safety policy:\n" + "\n".join(issues)
        yield warning
        return   # 🔥 STOP execution here

    # ------------------------------------
    # 2️⃣ SAVE USER MESSAGE (only safe input)
    # ------------------------------------
    save_turn(session_id, "user", user_input)

    # ------------------------------------
    # 3️⃣ AGENT DECISION
    # ------------------------------------
    with trace_span("agent_decision", trace_id):
        needs_rag = any(
            kw in user_input.lower()
            for kw in ["order", "refund", "delivery", "support"]
        )

    # ------------------------------------
    # 4️⃣ LOAD MEMORY
    # ------------------------------------
    history = load_history(session_id)
    messages = [(m["role"], m["content"]) for m in history]

    # ------------------------------------
    # 5️⃣ RAG / LLM EXECUTION
    # ------------------------------------
    if needs_rag:
        with trace_span("rag_retrieval", trace_id):
            context = retrieve_context(user_input)

        if not context:
            yield "⚠️ Knowledge base unavailable. Answering without retrieval.\n"
            response = await llm.ainvoke(messages + [("user", user_input)])
        else:
            prompt = grounded_prompt(context, user_input)
            response = await llm.ainvoke(messages + [("user", prompt)])
    else:
        response = await llm.ainvoke(messages + [("user", user_input)])

    # ------------------------------------
    # 6️⃣ OUTPUT GUARDRAILS
    # ------------------------------------
    safe_output = check_output_guardrails(response.content)

    # ------------------------------------
    # 7️⃣ SAVE ASSISTANT MESSAGE
    # ------------------------------------
    save_turn(session_id, "assistant", safe_output)

    # ------------------------------------
    # 8️⃣ COST ESTIMATION
    # ------------------------------------
    cost = estimate_cost(user_input, safe_output)
    print(f"💰 COST | trace_id={trace_id} | {cost}")

    # ------------------------------------
    # 9️⃣ STREAM RESPONSE
    # ------------------------------------
    for token in safe_output.split():
        yield token + " "
