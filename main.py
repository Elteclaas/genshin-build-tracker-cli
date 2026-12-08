import asyncio
import json
import os
from dotenv import load_dotenv
import enka
from evaluator import evaluate_character
from enka_reader import fetch_showcase_characters

load_dotenv()


def get_uid() -> int:
    uid_env = os.getenv("GENSHIN_UID", "").strip()
    if uid_env.isdigit():
        return int(uid_env)
    return int(input("Enter your Genshin Impact UID: ").strip())


async def main():
    uid = get_uid()
    print("🚀 Fetching Genshin Impact showcase...\n")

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