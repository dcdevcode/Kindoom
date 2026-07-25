import socket
import subprocess
import threading

from server import run_server


def get_local_ip() -> str:
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as connection:
        try:
            connection.connect(("8.8.8.8", 80))
            return connection.getsockname()[0]
        except OSError:
            return "127.0.0.1"


def start_server() -> None:
    server_thread = threading.Thread(target=run_server, daemon=True)
    server_thread.start()


def main():
    print(r"""
  _    _           _                       
 | |  (_)         | |                      
 | | ___ _ __   __| | ___   ___  _ __ ___  
 | |/ / | '_ \ / _` |/ _ \ / _ \| '_ ` _ \ 
 |   <| | | | | (_| | (_) | (_) | | | | | |
 |_|\_\_|_| |_|\__,_|\___/ \___/|_| |_| |_|                                                           
""")

    print("Stream your PC desktop and play Doom on your Kindle\n")

    user_input = input("[1] Stream your desktop to Kindle\n[2] Stream and play Doom to your Kindle\nChoose an option: ")
    match user_input:
        case "1":
            start_server()
            print(f"\nOpen http://{get_local_ip()}:8000 on your Kindle.")
            print("Press Ctrl+C to stop the stream.")
            try:
                threading.Event().wait()
            except KeyboardInterrupt:
                print("\nStream stopped.")
        case "2":
            print("")
            print("[!] Crispy Doom is required to play Doom. If you don't have it, please download it from Homebrew using the command: brew install crispy-doom.")
            doom_path = input("Please enter the path to your Doom WAD file (e.g., freedoom.wad): ")
            if doom_path.strip() == "":
                print("Error: No WAD file path provided. Exiting.")
                return
            else:
                start_server()
                print(f"\nOpen http://{get_local_ip()}:8000 on your Kindle.")
                input("Press Enter to start Doom")

                subprocess.run(["crispy-doom", "-iwad", doom_path])



if __name__ == "__main__":
    subprocess.run("clear", shell=True)
    main()
