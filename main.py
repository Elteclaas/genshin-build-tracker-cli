import asyncio
import sys
import json
import os
from dotenv import load_dotenv
import enka
from evaluator import evaluate_character
from enka_reader import fetch_showcase_characters

load_dotenv()

CONFIG_FILE = "config.json"


def load_saved_uid() -> int | None:
    """Loads the last saved UID from config.json (or .env as fallback)."""
    if os.path.exists(CONFIG_FILE):
        try:
            with open(CONFIG_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                uid = str(data.get("uid", "")).strip()
                if uid.isdigit():
                    return int(uid)
        except Exception:
            pass

    uid_env = os.getenv("GENSHIN_UID", "").strip()
    if uid_env.isdigit() and int(uid) > 0:   
        return int(uid)
    return None


def save_uid(uid: int):
    """Saves the UID locally for future runs."""
    with open(CONFIG_FILE, "w", encoding="utf-8") as f:
        json.dump({"uid": uid}, f, indent=2)


def get_uid() -> int:
    saved_uid = load_saved_uid()

    while True:
        if saved_uid is not None:
            user_input = input(
                f"Saved UID: {saved_uid} | Press Enter to use it, or enter a new UID: "
            ).strip()
            if user_input == "":
                save_uid(saved_uid)
                return saved_uid
        else:
            user_input = input("Enter your Genshin Impact UID: ").strip()

        if user_input.isdigit():
            new_uid = int(user_input)
            save_uid(new_uid)
            return new_uid

        print("❌ Invalid UID. Please enter numbers only.\n")


async def main():
    uid = get_uid()
    print("\n🚀 Fetching Genshin Impact showcase...\n")

    try:
        nickname, characters = await fetch_showcase_characters(uid)
    except enka.errors.GameMaintenanceError:
        print("⚠️ Genshin Impact servers are currently under maintenance.")
        return
    except Exception as e:
        print(f"❌ Failed to fetch data from Enka.Network: {e}")
        return

    with open("builds_meta.json", "r", encoding="utf-8") as f:
        targets = json.load(f)

    print(f"👤 Player: {nickname} (UID: {uid})\n")

    pending_ui = []
    unconfigured = []
    ready_ui = []

    for data in characters:
        name = data["name"]
        if name not in targets:
            unconfigured.append(f"{name} (Lv. {data['level']})")
            continue

        res = evaluate_character(data, targets[name])
        if res["stages_completed"] == "4/4":
            ready_ui.append(f"{name} (Lv. {data['level']})")
        else:
            pending_ui.append((data, res))

    # 1. Characters with pending upgrades
    if pending_ui:
        print("📌 TO IMPROVE / FARM:")
        print("-" * 50)
        for data, res in pending_ui:
            print(f"=== {data['name']} (Lv. {data['level']}) ===")
            print(f"  Status: {res['status']} ({res['stages_completed']})")
            print(f"  Next step: {res['next_step']}")
            for step in res["later_steps"]:
                print(f"  Up next: {step}")
            print()

    # 2. Characters missing from builds_meta.json
    if unconfigured:
        print("⚠️ NOT CONFIGURED IN builds_meta.json:")
        print("  " + ", ".join(unconfigured))
        print()

    # 3. Completed characters summary
    if ready_ui:
        print(f"🟢 READY (4/4) [{len(ready_ui)}]:")
        print("  " + ", ".join(ready_ui))

if __name__ == "__main__":
    asyncio.run(main())
    if getattr(sys, "frozen", False):
        input("\nPress Enter to exit...")