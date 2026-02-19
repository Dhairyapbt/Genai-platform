import tiktoken

MODEL_PRICING = {
    "gpt-4o-mini": {
        "input": 0.00015 / 1000,
        "output": 0.0006 / 1000
    }
}

def estimate_cost(prompt: str, completion: str, model="gpt-4o-mini"):
    enc = tiktoken.encoding_for_model(model)

    input_tokens = len(enc.encode(prompt))
    output_tokens = len(enc.encode(completion))

    cost = (
        input_tokens * MODEL_PRICING[model]["input"]
        + output_tokens * MODEL_PRICING[model]["output"]
    )

    return {
        "input_tokens": input_tokens,
        "output_tokens": output_tokens,
        "estimated_cost_usd": round(cost, 6)
    }
