"""
app.py

Main entry point for the Network IP Information Tool.
"""

from __future__ import annotations

from formatter import format_ip_information
from ip_service import IPServiceError, fetch_ip_information, normalise_ip_data
from report_writer import save_report_as_json


def show_menu() -> None:
    """Display the main menu."""
    print("\nNetwork IP Information Tool")
    print("1. Get current public IP information")
    print("2. Exit")


def run_ip_lookup() -> None:
    """Fetch, display, and save IP information."""
    try:
        raw_data = fetch_ip_information()
        ip_data = normalise_ip_data(raw_data)
        formatted_report = format_ip_information(ip_data)

        print()
        print(formatted_report)

        report_path = save_report_as_json(ip_data)
        print(f"\nReport saved to: {report_path}")

    except IPServiceError as error:
        print(f"\nError: {error}")


def main() -> None:
    """Run the application menu loop."""
    while True:
        show_menu()
        choice = input("Choose an option: ").strip()

        if choice == "1":
            run_ip_lookup()
        elif choice == "2":
            print("Goodbye.")
            break
        else:
            print("Invalid option. Please choose 1 or 2.")


if __name__ == "__main__":
    main()
