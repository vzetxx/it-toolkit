#!/usr/bin/env python3
"""
IT Toolkit - Colorful bilingual console utility
English + Polish | Menu controlled by numbers 1-14
Ready for GitHub portfolio (zero external dependencies required)
"""

import os
import sys
import json
import urllib.parse
import urllib.request
import hashlib
import uuid
import socket
import platform
import base64
import secrets
import string
import re
from datetime import datetime


# ==================== COLORS (ANSI) ====================
class Color:
    HEADER = "\033[95m"
    BLUE = "\033[94m"
    CYAN = "\033[96m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    RED = "\033[91m"
    MAGENTA = "\033[95m"
    BOLD = "\033[1m"
    UNDERLINE = "\033[4m"
    RESET = "\033[0m"
    GRAY = "\033[90m"


def clear():
    os.system("cls" if os.name == "nt" else "clear")


# ==================== TRANSLATIONS ====================
TEXTS = {
    "en": {
        "title": "IT TOOLKIT",
        "subtitle": "Console Utility & Dev/Sec Helper  •  v2.0",
        "choose_lang": "Choose language / Wybierz język:",
        "menu_title": "MAIN MENU",
        "options": [
            "1.  Strong Password Generator",
            "2.  Passphrase Generator",
            "3.  UUID Generator",
            "4.  Hash Calculator",
            "5.  Base64 Encode / Decode",
            "6.  Random Token / API Key",
            "7.  System Information",
            "8.  Network Information",
            "9.  Simple Port Checker",
            "10. Text Utilities",
            "11. Password Strength Analyzer",
            "12. URL & JSON Formatter / Validator",
            "13. DNS & HTTP Status Lookup",
            "14. Exit",
        ],
        "select": "Select option (1-14): ",
        "invalid": "Invalid option. Please try again.",
        "press_enter": "Press Enter to continue...",
        "generated": "Generated successfully!",
        "result": "Result:",
        "length": "Length",
        "count": "How many",
        "enter_text": "Enter text: ",
        "host": "Host / IP",
        "port": "Port",
        "open": "OPEN",
        "closed": "CLOSED",
        "error": "Error",
        "goodbye": "Goodbye! Thanks for using IT Toolkit.",
        "lang_changed": "Language changed to English.",
        "strength_label": "Strength",
        "weak": "WEAK",
        "medium": "MEDIUM",
        "strong": "STRONG",
        "very_strong": "VERY STRONG",
        "tips": "Improvement tips:",
        "tip_len": "Use at least 12-16 characters.",
        "tip_lower": "Add lowercase letters (a-z).",
        "tip_upper": "Add uppercase letters (A-Z).",
        "tip_digit": "Add numbers (0-9).",
        "tip_special": "Add special symbols (!@#$...).",
        "tip_common": "Avoid common words or repeated sequences.",
        "url_enc": "URL Encode",
        "url_dec": "URL Decode",
        "json_pretty": "JSON Pretty Format & Validate",
        "json_minify": "JSON Minify",
        "domain_prompt": "Enter domain or URL (e.g. example.com): ",
    },
    "pl": {
        "title": "IT TOOLKIT",
        "subtitle": "Narzędzie konsolowe Dev/Sec  •  v2.0",
        "choose_lang": "Choose language / Wybierz język:",
        "menu_title": "MENU GŁÓWNE",
        "options": [
            "1.  Generator silnych haseł",
            "2.  Generator passphrase",
            "3.  Generator UUID",
            "4.  Kalkulator hash",
            "5.  Base64 Koduj / Dekoduj",
            "6.  Losowy Token / Klucz API",
            "7.  Informacje o systemie",
            "8.  Informacje o sieci",
            "9.  Prosty skaner portów",
            "10. Narzędzia tekstowe",
            "11. Analizator siły hasła",
            "12. Narzędzia URL i JSON",
            "13. Sprawdzenie DNS i HTTP",
            "14. Wyjście",
        ],
        "select": "Wybierz opcję (1-14): ",
        "invalid": "Nieprawidłowa opcja. Spróbuj ponownie.",
        "press_enter": "Naciśnij Enter, aby kontynuować...",
        "generated": "Wygenerowano pomyślnie!",
        "result": "Wynik:",
        "length": "Długość",
        "count": "Ile sztuk",
        "enter_text": "Wprowadź tekst: ",
        "host": "Host / IP",
        "port": "Port",
        "open": "OTWARTY",
        "closed": "ZAMKNIĘTY",
        "error": "Błąd",
        "goodbye": "Do widzenia! Dziękujemy za korzystanie z IT Toolkit.",
        "lang_changed": "Język zmieniony na polski.",
        "strength_label": "Siła hasła",
        "weak": "SŁABE",
        "medium": "ŚREDNIE",
        "strong": "SILNE",
        "very_strong": "BARDZO SILNE",
        "tips": "Wskazówki jak poprawić:",
        "tip_len": "Użyj co najmniej 12-16 znaków.",
        "tip_lower": "Dodaj małe litery (a-z).",
        "tip_upper": "Dodaj wielkie litery (A-Z).",
        "tip_digit": "Dodaj cyfry (0-9).",
        "tip_special": "Dodaj znaki specjalne (!@#$...).",
        "tip_common": "Unikaj popularnych słów i powtórzeń.",
        "url_enc": "Koduj URL (Encode)",
        "url_dec": "Dekoduj URL (Decode)",
        "json_pretty": "Formatuj i waliduj JSON (Pretty)",
        "json_minify": "Minimalizuj JSON (Minify)",
        "domain_prompt": "Podaj domenę lub URL (np. example.com): ",
    },
}

# ==================== GLOBAL STATE ====================
lang = "en"


def t(key):
    return TEXTS[lang][key]


def print_header():
    clear()
    print(f"{Color.CYAN}{Color.BOLD}")
    print("╔══════════════════════════════════════════════════════════╗")
    print(f"║                  {t('title'):^40}        ║")
    print(f"║            {t('subtitle'):^40}        ║")
    print("╚══════════════════════════════════════════════════════════╝")
    print(f"{Color.RESET}")


def print_menu():
    print_header()
    print(f"{Color.YELLOW}{Color.BOLD}  {t('menu_title')}{Color.RESET}\n")
    for opt in t("options"):
        print(f"  {Color.GREEN}{opt}{Color.RESET}")
    print()
    print(
        f"{Color.GRAY}  Language: {'English' if lang == 'en' else 'Polski'}  |  Type 'L' to switch language{Color.RESET}"
    )
    print()


def pause():
    input(f"\n{Color.GRAY}{t('press_enter')}{Color.RESET}")


# ==================== EXISTING TOOLS ====================

def password_generator():
    print_header()
    print(f"{Color.CYAN}▶ Strong Password Generator{Color.RESET}\n")
    try:
        length = int(input(f"  {t('length')} (recommended 16-32): ") or 20)
        count = int(input(f"  {t('count')} (1-20): ") or 1)
        count = max(1, min(20, count))
        length = max(8, min(128, length))

        print(f"\n{Color.GREEN}{t('generated')}{Color.RESET}\n")
        chars = string.ascii_letters + string.digits + "!@#$%^&*()-_=+[]{}|;:,.<>?"
        for i in range(count):
            password = "".join(secrets.choice(chars) for _ in range(length))
            print(f"  {Color.YELLOW}{i+1}.{Color.RESET}  {Color.BOLD}{password}{Color.RESET}")
    except ValueError:
        print(f"{Color.RED}{t('error')}: Invalid number{Color.RESET}")
    pause()


def passphrase_generator():
    print_header()
    print(f"{Color.CYAN}▶ Passphrase Generator{Color.RESET}\n")

    words = [
        "apple", "bridge", "cloud", "dragon", "eagle", "forest", "galaxy", "harbor",
        "island", "jungle", "knight", "lemon", "mountain", "nebula", "ocean", "planet",
        "quartz", "river", "shadow", "tiger", "umbrella", "valley", "whisper", "xenon",
        "yellow", "zebra", "anchor", "blossom", "crystal", "diamond", "echo", "flame",
        "glacier", "horizon", "ivory", "jade", "karma", "lunar", "meadow", "nova",
        "orchid", "phoenix", "quest", "raven", "silver", "thunder", "ultra", "vortex",
        "wave", "zenith", "aurora", "blaze", "comet", "dusk", "ember", "frost"
    ]

    try:
        count_words = int(input("  Number of words (4-8): ") or 5)
        count_words = max(4, min(8, count_words))
        how_many = int(input(f"  {t('count')} (1-10): ") or 3)
        how_many = max(1, min(10, how_many))

        print(f"\n{Color.GREEN}{t('generated')}{Color.RESET}\n")
        for i in range(how_many):
            phrase = "-".join(secrets.choice(words) for _ in range(count_words))
            print(f"  {Color.YELLOW}{i+1}.{Color.RESET}  {Color.BOLD}{phrase}{Color.RESET}")
    except ValueError:
        print(f"{Color.RED}{t('error')}{Color.RESET}")
    pause()


def uuid_generator():
    print_header()
    print(f"{Color.CYAN}▶ UUID Generator{Color.RESET}\n")
    try:
        count = int(input(f"  {t('count')} (1-20): ") or 5)
        count = max(1, min(20, count))
        print(f"\n{Color.GREEN}{t('generated')}{Color.RESET}\n")
        for i in range(count):
            print(f"  {Color.YELLOW}{i+1}.{Color.RESET}  {uuid.uuid4()}")
    except ValueError:
        print(f"{Color.RED}{t('error')}{Color.RESET}")
    pause()


def hash_calculator():
    print_header()
    print(f"{Color.CYAN}▶ Hash Calculator{Color.RESET}\n")
    text = input(f"  {t('enter_text')}")
    if not text:
        pause()
        return

    data = text.encode("utf-8")
    print(f"\n{Color.GREEN}{t('result')}{Color.RESET}\n")
    print(f"  {Color.YELLOW}MD5   :{Color.RESET} {hashlib.md5(data).hexdigest()}")
    print(f"  {Color.YELLOW}SHA1  :{Color.RESET} {hashlib.sha1(data).hexdigest()}")
    print(f"  {Color.YELLOW}SHA256:{Color.RESET} {hashlib.sha256(data).hexdigest()}")
    print(f"  {Color.YELLOW}SHA512:{Color.RESET} {hashlib.sha512(data).hexdigest()}")
    pause()


def base64_tool():
    print_header()
    print(f"{Color.CYAN}▶ Base64 Encode / Decode{Color.RESET}\n")
    print("  1. Encode")
    print("  2. Decode")
    choice = input("\n  Choose: ").strip()
    text = input(f"  {t('enter_text')}")

    try:
        if choice == "1":
            result = base64.b64encode(text.encode("utf-8")).decode("utf-8")
            print(f"\n{Color.GREEN}Encoded:{Color.RESET} {result}")
        elif choice == "2":
            result = base64.b64decode(text.encode("utf-8")).decode("utf-8")
            print(f"\n{Color.GREEN}Decoded:{Color.RESET} {result}")
        else:
            print(f"{Color.RED}{t('invalid')}{Color.RESET}")
    except Exception as e:
        print(f"{Color.RED}{t('error')}: {e}{Color.RESET}")
    pause()


def token_generator():
    print_header()
    print(f"{Color.CYAN}▶ Random Token / API Key Generator{Color.RESET}\n")
    try:
        length = int(input(f"  {t('length')} (16-64): ") or 32)
        length = max(16, min(128, length))
        count = int(input(f"  {t('count')} (1-10): ") or 3)
        count = max(1, min(10, count))

        print(f"\n{Color.GREEN}{t('generated')}{Color.RESET}\n")
        for i in range(count):
            token = secrets.token_urlsafe(length)[:length]
            print(f"  {Color.YELLOW}{i+1}.{Color.RESET}  {token}")
    except ValueError:
        print(f"{Color.RED}{t('error')}{Color.RESET}")
    pause()


def system_info():
    print_header()
    print(f"{Color.CYAN}▶ System Information{Color.RESET}\n")
    print(f"  {Color.YELLOW}System       :{Color.RESET} {platform.system()} {platform.release()}")
    print(f"  {Color.YELLOW}Version      :{Color.RESET} {platform.version()}")
    print(f"  {Color.YELLOW}Architecture :{Color.RESET} {platform.machine()}")
    print(f"  {Color.YELLOW}Processor    :{Color.RESET} {platform.processor() or 'N/A'}")
    print(f"  {Color.YELLOW}Hostname     :{Color.RESET} {socket.gethostname()}")
    print(f"  {Color.YELLOW}Python       :{Color.RESET} {platform.python_version()}")
    print(f"  {Color.YELLOW}Date / Time  :{Color.RESET} {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    pause()


def network_info():
    print_header()
    print(f"{Color.CYAN}▶ Network Information{Color.RESET}\n")
    hostname = socket.gethostname()
    try:
        local_ip = socket.gethostbyname(hostname)
    except Exception:
        local_ip = "N/A"

    print(f"  {Color.YELLOW}Hostname     :{Color.RESET} {hostname}")
    print(f"  {Color.YELLOW}Local IP     :{Color.RESET} {local_ip}")

    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        print(f"  {Color.YELLOW}Primary IP   :{Color.RESET} {s.getsockname()[0]}")
        s.close()
    except Exception:
        print(f"  {Color.YELLOW}Primary IP   :{Color.RESET} N/A")
    pause()


def port_checker():
    print_header()
    print(f"{Color.CYAN}▶ Simple Port Checker{Color.RESET}\n")
    host = input(f"  {t('host')} (default 127.0.0.1): ").strip() or "127.0.0.1"
    try:
        port = int(input(f"  {t('port')}: "))
        if not (1 <= port <= 65535):
            raise ValueError("Port out of range (1-65535)")
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1.5)
        result = sock.connect_ex((host, port))
        sock.close()

        if result == 0:
            print(f"\n  {Color.GREEN}Port {port} on {host} is {t('open')}{Color.RESET}")
        else:
            print(f"\n  {Color.RED}Port {port} on {host} is {t('closed')}{Color.RESET}")
    except Exception as e:
        print(f"{Color.RED}{t('error')}: {e}{Color.RESET}")
    pause()


def text_utilities():
    print_header()
    print(f"{Color.CYAN}▶ Text Utilities{Color.RESET}\n")
    text = input(f"  {t('enter_text')}")
    if not text:
        pause()
        return

    print(f"\n{Color.GREEN}{t('result')}{Color.RESET}\n")
    print(f"  {Color.YELLOW}Uppercase :{Color.RESET} {text.upper()}")
    print(f"  {Color.YELLOW}Lowercase :{Color.RESET} {text.lower()}")
    print(f"  {Color.YELLOW}Title     :{Color.RESET} {text.title()}")
    print(f"  {Color.YELLOW}Reversed  :{Color.RESET} {text[::-1]}")
    print(f"  {Color.YELLOW}Length    :{Color.RESET} {len(text)} characters")
    print(f"  {Color.YELLOW}Words     :{Color.RESET} {len(text.split())} words")
    pause()


# ==================== NEW FEATURES ====================

def password_strength_analyzer():
    print_header()
    print(f"{Color.CYAN}▶ {t('options')[10][4:]}{Color.RESET}\n")
    pwd = input(f"  {t('enter_text')}")
    if not pwd:
        pause()
        return

    score = 0
    tips = []

    if len(pwd) >= 8:
        score += 1
    if len(pwd) >= 12:
        score += 1
    if len(pwd) >= 16:
        score += 1
    else:
        tips.append(t("tip_len"))

    has_lower = bool(re.search(r"[a-z]", pwd))
    has_upper = bool(re.search(r"[A-Z]", pwd))
    has_digit = bool(re.search(r"\d", pwd))
    has_special = bool(re.search(r"[^A-Za-z0-9]", pwd))

    if has_lower:
        score += 1
    else:
        tips.append(t("tip_lower"))

    if has_upper:
        score += 1
    else:
        tips.append(t("tip_upper"))

    if has_digit:
        score += 1
    else:
        tips.append(t("tip_digit"))

    if has_special:
        score += 1
    else:
        tips.append(t("tip_special"))

    common_patterns = ["1234", "password", "qwerty", "admin", "letmein", "abc", "1111"]
    if any(pat in pwd.lower() for pat in common_patterns) or re.search(r"(.)\1{2,}", pwd):
        score = max(0, score - 2)
        tips.append(t("tip_common"))

    if score <= 2:
        label, col = t("weak"), Color.RED
    elif score <= 4:
        label, col = t("medium"), Color.YELLOW
    elif score <= 6:
        label, col = t("strong"), Color.GREEN
    else:
        label, col = t("very_strong"), Color.CYAN

    bar_filled = min(10, max(1, int((score / 7) * 10)))
    bar = "█" * bar_filled + "░" * (10 - bar_filled)

    print(f"\n  {t('strength_label')}: {col}{Color.BOLD}{label} [{bar}] ({score}/7){Color.RESET}")
    if tips:
        print(f"\n  {Color.YELLOW}{t('tips')}{Color.RESET}")
        for tip in dict.fromkeys(tips):
            print(f"    • {tip}")
    pause()


def url_json_tool():
    print_header()
    print(f"{Color.CYAN}▶ {t('options')[11][4:]}{Color.RESET}\n")
    print(f"  1. {t('url_enc')}")
    print(f"  2. {t('url_dec')}")
    print(f"  3. {t('json_pretty')}")
    print(f"  4. {t('json_minify')}")
    choice = input("\n  Choose (1-4): ").strip()
    raw = input(f"  {t('enter_text')}")

    try:
        if choice == "1":
            print(f"\n{Color.GREEN}{t('result')}{Color.RESET}\n  {urllib.parse.quote(raw)}")
        elif choice == "2":
            print(f"\n{Color.GREEN}{t('result')}{Color.RESET}\n  {urllib.parse.unquote(raw)}")
        elif choice == "3":
            parsed = json.loads(raw)
            formatted = json.dumps(parsed, indent=2, ensure_ascii=False)
            print(f"\n{Color.GREEN}{t('result')}{Color.RESET}\n{formatted}")
        elif choice == "4":
            parsed = json.loads(raw)
            minified = json.dumps(parsed, separators=(",", ":"), ensure_ascii=False)
            print(f"\n{Color.GREEN}{t('result')}{Color.RESET}\n  {minified}")
        else:
            print(f"{Color.RED}{t('invalid')}{Color.RESET}")
    except Exception as e:
        print(f"{Color.RED}{t('error')}: {e}{Color.RESET}")
    pause()


def dns_http_lookup():
    print_header()
    print(f"{Color.CYAN}▶ {t('options')[12][4:]}{Color.RESET}\n")
    target = input(f"  {t('domain_prompt')}").strip()
    if not target:
        pause()
        return

    if not target.startswith(("http://", "https://")):
        url = "https://" + target
    else:
        url = target

    parsed = urllib.parse.urlparse(url)
    host = parsed.hostname

    print()
    try:
        ip = socket.gethostbyname(host)
        print(f"  {Color.YELLOW}Host / IP :{Color.RESET} {host} -> {Color.GREEN}{ip}{Color.RESET}")
    except Exception as e:
        print(f"  {Color.YELLOW}DNS Lookup:{Color.RESET} {Color.RED}{e}{Color.RESET}")
        pause()
        return

    try:
        req = urllib.request.Request(url, headers={"User-Agent": "IT-Toolkit/2.0"})
        with urllib.request.urlopen(req, timeout=4) as resp:
            status = resp.status
            server = resp.headers.get("Server", "N/A")
            print(f"  {Color.YELLOW}HTTP Code :{Color.RESET} {Color.GREEN}{status}{Color.RESET}")
            print(f"  {Color.YELLOW}Server    :{Color.RESET} {server}")
    except urllib.error.HTTPError as e:
        print(f"  {Color.YELLOW}HTTP Code :{Color.RESET} {Color.YELLOW}{e.code} ({e.reason}){Color.RESET}")
    except Exception as e:
        print(f"  {Color.YELLOW}HTTP Check:{Color.RESET} {Color.RED}{e}{Color.RESET}")

    pause()


# ==================== MAIN LOOP ====================

def main():
    global lang

    clear()
    print(f"{Color.CYAN}{Color.BOLD}")
    print("╔══════════════════════════════════════╗")
    print("║         IT TOOLKIT - START           ║")
    print("╚══════════════════════════════════════╝")
    print(f"{Color.RESET}")
    print("  1. English")
    print("  2. Polski")
    choice = input(f"\n  {TEXTS['en']['choose_lang']} ").strip()
    if choice == "2":
        lang = "pl"

    while True:
        print_menu()
        choice = input(f"  {Color.BOLD}{t('select')}{Color.RESET}").strip().lower()

        if choice == "l":
            lang = "pl" if lang == "en" else "en"
            print(f"\n{Color.GREEN}{t('lang_changed')}{Color.RESET}")
            pause()
            continue

        if choice == "1":
            password_generator()
        elif choice == "2":
            passphrase_generator()
        elif choice == "3":
            uuid_generator()
        elif choice == "4":
            hash_calculator()
        elif choice == "5":
            base64_tool()
        elif choice == "6":
            token_generator()
        elif choice == "7":
            system_info()
        elif choice == "8":
            network_info()
        elif choice == "9":
            port_checker()
        elif choice == "10":
            text_utilities()
        elif choice == "11":
            password_strength_analyzer()
        elif choice == "12":
            url_json_tool()
        elif choice == "13":
            dns_http_lookup()
        elif choice == "14":
            print_header()
            print(f"\n  {Color.GREEN}{t('goodbye')}{Color.RESET}\n")
            sys.exit(0)
        else:
            print(f"\n  {Color.RED}{t('invalid')}{Color.RESET}")
            pause()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n\n{Color.YELLOW}Interrupted. Goodbye!{Color.RESET}")
        sys.exit(0)
