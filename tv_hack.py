import os
import sys
import re
from art import text2art
from colorama import init, Fore, Style

# Инициализация colorama
init(autoreset=True)

# Цвета
PURPLE = Fore.MAGENTA + Style.BRIGHT
CYAN = Fore.CYAN + Style.BRIGHT
RESET = Style.RESET_ALL

def generate_banner(text):
    os.system('cls' if os.name == 'nt' else 'clear')
    pixel_banner = text2art(text, font='small')
    print(PURPLE + pixel_banner)

def get_rtmp_parts(raw_url):
    clean = re.sub(r'^[a-zA-Z]+://', '', raw_url.strip())
    
    if '/' in clean:
        host_port, full_path = clean.split('/', 1)
    else:
        host_port, full_path = clean, ''
    
    if ':' in host_port:
        host, port = host_port.split(':', 1)
    else:
        host, port = host_port, ''
    
    path_cleaned = full_path.strip('/')
    
    # ЧИСТИМ ОТ ТОКЕНОВ (параметры после ?)
    path_cleaned = re.sub(r'\?.*$', '', path_cleaned)
    
    # ЧИСТИМ ОТ РАСШИРЕНИЙ (.m3u8, .mpd, .sdp, .ts)
    path_cleaned = re.sub(r'\.[a-zA-Z0-9]{2,5}$', '', path_cleaned)
    
    # ЧИСТИМ ОТ ЗАГЛУШЕК (chunks, chunklist, playlist, index, master, media)
    path_cleaned = re.sub(r'(chunks|chunklist|playlist|index|master|media|stream)$', '', path_cleaned, flags=re.IGNORECASE)
    
    # ЧИСТИМ ОТ СЛЕШЕЙ
    path_cleaned = re.sub(r'/+$', '', path_cleaned)
    
    # Остались только папки
    if path_cleaned:
        parts = path_cleaned.split('/')
        app_path = parts[0]  # Первая папка (приложение)
        stream_key = parts[-1]  # Последняя папка (ключ!) - НЕ ВЫРЕЗАЕМ!
    else:
        app_path = ''
        stream_key = 'stream'

    return host, port, app_path, stream_key

def main():
    generate_banner("IPTV HACK BY RIS200")
    print(CYAN + "=" * 60 + RESET)
    print(CYAN + "   RTMP Key Extractor" + RESET)
    print(CYAN + "=" * 60 + RESET)
    print("Вставь M3U/M3U8, MPD, SDP или любую ссылку, получи 4 точных сервера и ключа.")
    print("Введи 'q' для выхода.")
    print()

    while True:
        try:
            raw = input("Ссылка: ").strip()
            if raw.lower() == 'q':
                sys.exit(0)
            if not raw:
                continue

            host, port, app_path, stream_key = get_rtmp_parts(raw)
            
            print("\n" + CYAN + "-" * 60 + RESET)
            print(CYAN + "  4 ВАРИАНТА ТОЧНЫХ RTMP СЕРВЕРОВ И КЛЮЧЕЙ" + RESET)
            print(CYAN + "-" * 60 + RESET + "\n")

            # Вариант 1: Основной (Хост + Порт + Приложение)
            if port:
                print(f"[1] Сервер: rtmp://{host}:{port}/{app_path}")
            else:
                print(f"[1] Сервер: rtmp://{host}/{app_path}")
            print(f"    Ключ: {stream_key}")
            print()

            # Вариант 2: Хост + Порт 1935
            print(f"[2] Сервер: rtmp://{host}:1935")
            print(f"    Ключ: {stream_key}")
            print()

            # Вариант 3: Хост + Порт 8554
            print(f"[3] Сервер: rtmp://{host}:8554")
            print(f"    Ключ: {stream_key}")
            print()

            # Вариант 4: Хост без порта
            print(f"[4] Сервер: rtmp://{host}")
            print(f"    Ключ: {stream_key}")
            print()

            # Вариант 5: Универсальный (Хост + Приложение)
            print(f"[5] Сервер: rtmp://{host}/{app_path}")
            print(f"    Ключ: {stream_key}")
            print()

            print(CYAN + "-" * 60 + RESET + "\n")

        except KeyboardInterrupt:
            print("\nВыход...")
            sys.exit(0)

if __name__ == "__main__":
    main()
    input("Нажмите Enter для выхода...")