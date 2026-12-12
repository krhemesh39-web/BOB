"""OPERATION BOB - safe Python assistant entry point."""
from brain import reply
from security import requires_confirmation


def main() -> None:
    print("=" * 48)
    print(" OPERATION BOB | PERSONAL ASSISTANT")
    print(" One Voice. One Assistant. Total Control.")
    print("=" * 48)
    print("BOB: Vanakkam! Naan ready. 'help' type pannunga. 'exit' to close.\n")

    while True:
        try:
            message = input("YOU: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nBOB: Session mudinjiduchu. Bye!")
            break

        if not message:
            continue

        if requires_confirmation(message):
            print("BOB: Idhu external action request. Ippo BOB action execute pannaadhu;")
            print("     connected device/contact integration + explicit confirmation thevai.\n")
            continue

        answer = reply(message)
        if answer == "__EXIT__":
            print("BOB: Seri, appuram pesalaam!")
            break
        print(f"BOB: {answer}\n")


if __name__ == "__main__":
    main()
