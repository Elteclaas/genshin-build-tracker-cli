def evaluate_character(current: dict, target: dict) -> dict:
    """
    Compares a character's current stats against their target build config.
    Strict priority order: Weapon -> Level -> Talents -> Artifacts.
    """
    pending = []
    priorities = []

    # ==========================================
    # 1. CHECK WEAPON
    # ==========================================
    weapon_issues = []
    valid_weapons = target.get("weapons", [])
    current_weapon = current.get("weapon", "None")
    current_weapon_lvl = current.get("weapon_level", 1)
    min_weapon_lvl = target.get("weapon_level_min", 1)

    if valid_weapons and current_weapon not in valid_weapons:
        weapon_issues.append(f"Switch weapon ({current_weapon} -> {' or '.join(valid_weapons)})")

    if current_weapon_lvl < min_weapon_lvl:
        weapon_issues.append(f"Level up weapon Lv. {current_weapon_lvl} -> {min_weapon_lvl}")

    weapon_ok = len(weapon_issues) == 0
    if not weapon_ok:
        pending.extend(weapon_issues)
        priorities.append(f"1. Weapon: {', '.join(weapon_issues)}")

    # ==========================================
    # 2. CHECK CHARACTER LEVEL
    # ==========================================
    current_lvl = current.get("level", 1)
    min_lvl = target.get("level_min", 1)
    level_ok = current_lvl >= min_lvl

    if not level_ok:
        msg = f"Level up character Lv. {current_lvl} -> {min_lvl}"
        pending.append(msg)
        priorities.append(f"2. Level: {msg}")

    # ==========================================
    # 3. CHECK TALENTS
    # ==========================================
    talent_issues = []
    current_talents = current.get("talents", {})
    target_talents = target.get("talents_min", {})

    for talent_name, min_talent_lvl in target_talents.items():
        lvl = current_talents.get(talent_name, 1)
        if lvl < min_talent_lvl:
            talent_issues.append(f"{talent_name.capitalize()} ({lvl} -> {min_talent_lvl})")

    talents_ok = len(talent_issues) == 0
    if not talents_ok:
        pending.extend([f"Talent {t}" for t in talent_issues])
        priorities.append(f"3. Talents: {', '.join(talent_issues)}")

    # ==========================================
    # 4. CHECK ARTIFACTS (Set, Main Stats & Target Stats)
    # ==========================================
    artifact_issues = []
    arts = current.get("artifacts", {})

    # 4a. Check 4-piece Set (supports single string OR list of valid sets)
    ideal_sets = target.get("ideal_set", [])
    if isinstance(ideal_sets, str):
        ideal_sets = [ideal_sets]
    ideal_sets = [s for s in ideal_sets if s not in ("None", "N/A", "")]

    if ideal_sets:
        max_pieces = max((arts.get("sets", {}).get(s, 0) for s in ideal_sets), default=0)
        if max_pieces < 4:
            artifact_issues.append(f"Complete 4pc {' or '.join(ideal_sets)} ({max_pieces}/4)")

    # 4b. Check Main Stats (sands, goblet, circlet)
    current_main_stats = arts.get("main_stats", {})
    for slot, valid_stats in target.get("main_stats", {}).items():
        if valid_stats:
            actual_stat = current_main_stats.get(slot, "None")
            if actual_stat not in valid_stats:
                artifact_issues.append(
                    f"{slot.capitalize()} ({actual_stat} -> {' / '.join(valid_stats)})"
                )

    # 4c. Check Target Stats (with 2% tolerance on percentage stats)
    current_stats = current.get("stats", {})
    for stat, goal in target.get("target_stats", {}).items():
        if goal > 0:
            value = current_stats.get(stat, 0)
            tolerance = 2.0 if stat in ("crit_rate", "crit_dmg", "energy_recharge") else 0
            if value < (goal - tolerance):
                artifact_issues.append(f"Increase {stat} ({value} / {goal})")

    artifacts_ok = len(artifact_issues) == 0
    if not artifacts_ok:
        pending.extend(artifact_issues)
        priorities.append(f"4. Artifacts: {', '.join(artifact_issues)}")

    # ==========================================
    # 5. CALCULATE OVERALL STATUS
    # ==========================================
    completed_stages = sum([weapon_ok, level_ok, talents_ok, artifacts_ok])

    if completed_stages == 4:
        status = "🟢 Ready"
        next_step = "✅ Build complete according to your targets"
        later_steps = []
    else:
        next_step = priorities[0]
        later_steps = priorities[1:]

        if completed_stages == 3 and len(artifact_issues) <= 2:
            status = "🟠 Almost Ready"
        elif completed_stages >= 1:
            status = "🟡 In Progress"
        else:
            status = "🔴 Farming"

    return {
        "status": status,
        "stages_completed": f"{completed_stages}/4",
        "checklist": {
            "weapon": weapon_ok,
            "level": level_ok,
            "talents": talents_ok,
            "artifacts": artifacts_ok,
        },
        "next_step": next_step,
        "later_steps": later_steps,
        "all_pending": pending,
    }
