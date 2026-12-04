from pathlib import Path

from killerph.detector import analyze_email
from killerph.email_parser import parse_email, parse_eml
from killerph.report import show_report
from killerph.risk_scorer import calculate_risk

GREEN = "\033[92m"
CYAN = "\033[96m"
RED = "\033[91m"
YELLOW = "\033[93m"
RESET = "\033[0m"


def show_banner():
    print(GREEN + r"""
    ██╗  ██╗██████╗ ██╗  ██╗
    ██║ ██╔╝██╔══██╗██║  ██║
    █████╔╝ ██████╔╝███████║
    ██╔═██╗ ██╔═══╝ ██╔══██║
    ██║  ██╗██║     ██║  ██║
    ╚═╝  ╚═╝╚═╝     ╚═╝  ╚═╝
    """ + RESET)

    print(CYAN + "    KillerPh v1.0" + RESET)
    print("    Kill the Phishers")
    print("    Offline Email Security Analyzer")
    print("=" * 50)


def show_menu():
    print("\n[1] Analyze raw email")
    print("[2] Analyze .eml file")
    print("[3] About KillerPh")
    print("[0] Exit")
    print("=" * 50)

def analyze_eml_file():
    file_path = input(
        "\nEnter EML file path: "
    ).strip().strip('"')

    if not file_path:
        print(RED + "No file path provided." + RESET)
        return

    try:
        path = Path(file_path)

        if not path.is_file():
            print(RED + "File not found." + RESET)
            return

        if path.suffix.lower() != ".eml":
            print(RED + "Only .eml files are supported." + RESET)
            return

        if path.stat().st_size == 0:
            print(RED + "Email file is empty." + RESET)
            return

        if path.stat().st_size > 10 * 1024 * 1024:
            print(RED + "File exceeds the 10 MB limit." + RESET)
            return

        email_data = parse_eml(str(path))
        analysis = analyze_email(email_data)
        risk = calculate_risk(analysis)

        show_report(analysis, risk)

    except OSError:
        print(RED + "Unable to access the email file." + RESET)

    except (ValueError, TypeError):
        print(RED + "Unable to analyze the email." + RESET)


def analyze_raw_email():
    print(CYAN + "\nPaste the raw email below." + RESET)
    print("Type END on a separate line to finish.")
    print("Press Ctrl+C to cancel.\n")

    lines = []
    total_size = 0
    max_size = 10 * 1024 * 1024

    try:
        while True:
            line = input()

            if line == "END":
                break

            total_size += len(line.encode("utf-8")) + 1

            if total_size > max_size:
                print(RED + "Email exceeds the 10 MB limit." + RESET)
                return

            lines.append(line)

        raw_email = "\n".join(lines)

        if not raw_email.strip():
            print(RED + "No email content provided." + RESET)
            return

        email_data = parse_email(raw_email)
        analysis = analyze_email(email_data)
        risk = calculate_risk(analysis)

        show_report(analysis, risk)


    except KeyboardInterrupt:
        print(YELLOW + "\nAnalysis cancelled." + RESET)

    except EOFError:
        print(YELLOW + "\nInput ended unexpectedly." + RESET)

    except (ValueError, TypeError):
        print(RED + "Unable to analyze the email." + RESET)

def main():
    show_banner()

    while True:
        show_menu()

        choice = input(
            GREEN + "KPH > Select an option: " + RESET
        ).strip()

        if choice == "1":
            analyze_raw_email()

        elif choice == "2":
            analyze_eml_file()

        elif choice == "3":
            print("\nKillerPh v1.0")
            print("Rule-based phishing risk analyzer")
            print("Offline | Python | Cybersecurity")

        elif choice == "0":
            print(GREEN + "Exiting KillerPh..." + RESET)
            break

        else:
            print(RED + "Invalid option. Try again." + RESET)


if __name__ == "__main__":
    try:
        main()

    except KeyboardInterrupt:
        print(YELLOW + "\nKillerPh terminated by user." + RESET)

    except EOFError:
        print(YELLOW + "\nInput stream closed." + RESET)