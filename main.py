"""
OPERATION BOB
Python-first personal assistant starter.
"""

from brain import reply


def main() -> None:
    print("=" * 42)
    print(" OPERATION BOB | PERSONAL ASSISTANT")
    print("=" * 42)
    print("BOB: Vanakkam! Naan ready. Type 'exit' to close.\n")

    while True:
        try:
            user_message = input("YOU: ")
        except (EOFError, KeyboardInterrupt):
            print("\nBOB: Seri, appuram pesalaam!")
            break

        answer = reply(user_message)
        if answer == "__EXIT__":
            print("BOB: Seri, appuram pesalaam!")
            break

        print(f"BOB: {answer}\n")


if __name__ == "__main__":
    main()
