def count_tokens(text):
    return len(text) //4

def estimate_cost(tokens):
    return tokens * 0.0000001




if __name__ == "__main__":
    print(count_tokens("hello world"))