import argparse
import sys


def main() -> None:
    parser = argparse.ArgumentParser(description="Zero-Noise JARVIS voice assistant")
    parser.add_argument(
        "--text",
        action="store_true",
        help="Use keyboard instead of microphone (best for first test)",
    )
    args = parser.parse_args()

    try:
        if args.text:
            from jarvis.assistant import run_text_mode

            run_text_mode()
        else:
            from jarvis.assistant import run_voice_mode

            run_voice_mode()
    except KeyboardInterrupt:
        print("\nStopped.")
        sys.exit(0)
    except Exception as error:
        print(f"\nError: {error}")
        print("\nTip: Try text mode first:")
        print("  python -m jarvis --text")
        sys.exit(1)


if __name__ == "__main__":
    main()
