import enka

ENKA_STAT_MAP = {
    "FIGHT_PROP_HP": "HP",
    "FIGHT_PROP_HP_PERCENT": "HP%",
    "FIGHT_PROP_ATTACK": "ATK",
    "FIGHT_PROP_ATTACK_PERCENT": "ATK%",
    "FIGHT_PROP_DEFENSE": "DEF",
    "FIGHT_PROP_DEFENSE_PERCENT": "DEF%",
    "FIGHT_PROP_CRITICAL": "CRIT Rate",
    "FIGHT_PROP_CRITICAL_HURT": "CRIT DMG",
    "FIGHT_PROP_CHARGE_EFFICIENCY": "ER%",
    "FIGHT_PROP_HEAL_ADD": "Healing Bonus",
    "FIGHT_PROP_ELEMENT_MASTERY": "EM",
    "FIGHT_PROP_PHYSICAL_ADD_HURT": "Physical DMG Bonus",
    "FIGHT_PROP_FIRE_ADD_HURT": "Pyro DMG Bonus",
    "FIGHT_PROP_ELEC_ADD_HURT": "Electro DMG Bonus",
    "FIGHT_PROP_WATER_ADD_HURT": "Hydro DMG Bonus",
    "FIGHT_PROP_WIND_ADD_HURT": "Anemo DMG Bonus",
    "FIGHT_PROP_ICE_ADD_HURT": "Cryo DMG Bonus",
    "FIGHT_PROP_ROCK_ADD_HURT": "Geo DMG Bonus",
    "FIGHT_PROP_GRASS_ADD_HURT": "Dendro DMG Bonus",
}


def parse_stat_value(stat_obj) -> float:
    """Converts an Enka stat object into a clean float."""
    if stat_obj is None:
        return 0.0
    formatted = getattr(stat_obj, "formatted_value", None)
    if formatted:
        return float(str(formatted).replace("%", "").replace(",", "").strip())
    value = float(getattr(stat_obj, "value", 0.0))
    if getattr(stat_obj, "is_percentage", False):
        return round(value * 100, 1)
    return round(value, 1)


def get_character_stat(stats_dict, prop_name: str) -> float:
    """Finds a specific FIGHT_PROP_* stat inside char.stats."""
    for prop_type, stat_obj in stats_dict.items():
        if getattr(prop_type, "name", str(prop_type)) == prop_name:
            return parse_stat_value(stat_obj)
    return 0.0


def convert_character(char) -> dict:
    """Transforms an Enka character object into the dictionary expected by evaluator.py."""
    weapon = getattr(char, "weapon", None)
    weapon_name = weapon.name if weapon else "None"
    weapon_level = weapon.level if weapon else 1

    raw_talents = list(getattr(char, "talents", []))
    talents = {
        "normal": raw_talents[0].level if len(raw_talents) > 0 else 1,
        "skill": raw_talents[1].level if len(raw_talents) > 1 else 1,
        "burst": raw_talents[2].level if len(raw_talents) > 2 else 1,
    }

    sets_count = {}
    main_stats = {}

    for art in getattr(char, "artifacts", []):
        set_name = getattr(art, "set_name", None)
        if set_name:
            sets_count[set_name] = sets_count.get(set_name, 0) + 1

        equip_type = str(getattr(art, "equip_type", "")).upper()
        main_stat = getattr(art, "main_stat", None)
        prop_name = getattr(getattr(main_stat, "type", None), "name", "")
        stat_label = ENKA_STAT_MAP.get(prop_name, prop_name)

        if "SHOES" in equip_type or "SANDS" in equip_type:
            main_stats["sands"] = stat_label
        elif "RING" in equip_type or "GOBLET" in equip_type:
            main_stats["goblet"] = stat_label
        elif "DRESS" in equip_type or "CIRCLET" in equip_type:
            main_stats["circlet"] = stat_label

    stats_obj = getattr(char, "stats", {})
    stats = {
        "atk": round(get_character_stat(stats_obj, "FIGHT_PROP_CUR_ATTACK")),
        "em": round(get_character_stat(stats_obj, "FIGHT_PROP_ELEMENT_MASTERY")),
        "crit_rate": get_character_stat(stats_obj, "FIGHT_PROP_CRITICAL"),
        "crit_dmg": get_character_stat(stats_obj, "FIGHT_PROP_CRITICAL_HURT"),
        "energy_recharge": get_character_stat(stats_obj, "FIGHT_PROP_CHARGE_EFFICIENCY"),
    }

    return {
        "name": char.name,
        "weapon": weapon_name,
        "weapon_level": weapon_level,
        "level": char.level,
        "talents": talents,
        "artifacts": {
            "sets": sets_count,
            "main_stats": main_stats,
        },
        "stats": stats,
    }


async def fetch_showcase_characters(uid: int) -> tuple[str, list[dict]]:
    """Fetches public showcase characters from Enka.Network by UID."""
    async with enka.GenshinClient(enka.gi.Language.ENGLISH) as client:
        response = await client.fetch_showcase(uid)

    characters = [convert_character(char) for char in response.characters]
    return response.player.nickname, characters