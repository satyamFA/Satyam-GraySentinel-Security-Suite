import os
from datetime import datetime


def main_menu():
    while True:
        os.system('clear')
        print(f"""
        ================================================
                GRAYSENTINEL SECURITY DASHBOARD
                Operator: SATYAM KUMAR PRINCE
                Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
        ================================================
        [1] Launch File Integrity Monitor (FIM)
        [2] Run Network Port Sweep (Stealth)
        [3] View Incident Logs (alerts.log)
        [4] Exit GraySentinel
        ================================================
        """)

        choice = input("        Select Operation > ").strip()

        if choice == '1':
            print("\n        [*] Starting FIM... (Press Ctrl+C to return to menu)")
            os.system('python3 fim.py')
            input("\n        Press Enter to return to menu...")

        elif choice == '2':
            print("\n        [*] Launching Stealth Port Auditor...")
            os.system('sudo ./venv/bin/python3 portsweep.py')
            input("\n        Press Enter to return to menu...")

        elif choice == '3':
            print("\n        --- RECENT SECURITY ALERTS ---\n")
            if os.path.exists("alerts.log"):
                os.system('cat alerts.log')
            else:
                print("        No logs found yet. Run the FIM first.")
            input("\n        Press Enter to return to menu...")

        elif choice == '4':
            print("\n        Shutting down GraySentinel. System secured. Stay safe.\n")
            break

        else:
            print("\n        [!] Invalid option. Please select 1-4.")
            input("        Press Enter to continue...")


if __name__ == "__main__":
    main_menu()
