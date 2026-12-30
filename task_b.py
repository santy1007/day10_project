import ai_tools
user_input = input("Enter your prompt: ")
token_count = ai_tools.count_tokens(user_input)
cost = ai_tools.estimate_cost(token_count)
print(f"Token count: {token_count}")
print(f"Estimated cost: ${cost:.7f}")