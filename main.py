from agent import run_agent


print("================================")
print("      AI Schedule Agent")
print("================================")
print("종료하려면 exit를 입력하세요.\n")


while True:

    user_input = input("사용자: ")

    if user_input.lower() == "exit":
        print("Agent를 종료합니다.")
        break

    answer = run_agent(user_input)

    print(f"\nAgent: {answer}\n")