# ⚔️ Genshin Build Tracker CLI

A lightweight Python CLI tool that tracks your **Genshin Impact** character build progression via **Enka.Network** and tells you exactly what to farm next.

Unlike full inventory scanners or complex damage optimizers, this tool gives you an instant terminal checklist from your public Character Showcase in under 2 seconds.

---

## ✨ Features

* **Strict Priority Evaluation:** Evaluates every character in optimal Resin-efficiency order:
  1. **Weapon** (Recommended weapon & level)
  2. **Character Level**
  3. **Talents** (Normal Attack, Elemental Skill, Elemental Burst)
  4. **Artifacts** (4-piece set, main stats, and target stats like CRIT / ER%)
* **Smart & Fair Checks:** Supports multiple valid 4-piece artifact sets per character and includes a **2% tolerance** on percentage targets (`crit_rate`, `crit_dmg`, `energy_recharge`) to avoid nitpicky failures (like `69.9 / 70`).
* **Remembered UID Prompt:** Saves your last entered UID locally in `config.json`—just press **Enter** on future runs to reuse it, or type a new UID anytime to check another account.
* **Actionable Terminal Summary:** Groups your showcase into characters that still need work (`📌 TO IMPROVE / FARM`), missing configs (`⚠️ NOT CONFIGURED`), and completed builds (`🟢 READY`).
* **Custom Targets (`builds_meta.json`):** Define your own quantitative stat thresholds without relying on a rigid leaderboard.
* **Windows One-Click Runner:** Includes `gbt-cli.bat` for instant execution.

---

## 👥 Supported Characters (67 Pre-configured)

`builds_meta.json` already includes quantitative targets for **67 popular & meta characters** (plus a `Dummy` template to easily add more):

* **Top Showcase & Core Characters (20):**
  `Arlecchino`, `Bennett`, `Chevreuse`, `Columbina`, `Fischl`, `Flins`, `Furina`, `Iansan`, `Kaedehara Kazuha`, `Kuki Shinobu`, `Mavuika`, `Nahida`, `Neuvillette`, `Raiden Shogun`, `Skirk`, `Sucrose`, `Xiangling`, `Xingqiu`, `Yelan`, `Zhongli`

* **Current Meta DPS & Supports (22):**
  `Citlali`, `Cyno`, `Durin`, `Escoffier`, `Ineffa`, `Kinich`, `Lauma`, `Linnea`, `Mitya`, `Mualani`, `Nefer`, `Nicole`, `Odette`, `Sandrone`, `Varesa`, `Varka`, `Vesna`, `Vodyanitsa`, `Wriothesley`, `Xilonen`, `Yae Miko`, `Zibai`

* **Classic Favorites & Niche Picks (25):**
  `Alhaitham`, `Alyosha`, `Beidou`, `Chasca`, `Chiori`, `Clorinde`, `Diona`, `Faruzan`, `Gaming`, `Hu Tao`, `Illuga`, `Kamisato Ayaka`, `Keqing`, `Lan Yan`, `Mona`, `Navia`, `Nilou`, `Ororon`, `Qiqi`, `Sangonomiya Kokomi`, `Shenhe`, `Xiao`, `Xianyun`, `Yaoyao`, `Yumemizuki Mizuki`

> Missing a character? Feel free to add them to `builds_meta.json` or open a Pull Request!

---

## 📸 Preview

![Terminal Preview](preview.png)

---

## 📋 Requirements

* **Python 3.10+**
* Your characters must be placed in your in-game **Character Showcase** with **"Show Character Details"** enabled *(in-game changes take ~5 minutes to refresh on Enka.Network)*.

---

## 🚀 Installation & Usage

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Elteclaas/genshin-build-tracker-cli.git
   cd genshin-build-tracker-cli
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the tracker:**
   ```bash
   python main.py
   ```
   On Windows, you can also double-click **`gbt-cli.bat`**.

4. **Enter your UID:**
   * On the first run, enter your Genshin Impact UID in the prompt (it will be saved locally in `config.json`, which is gitignored).
   * On subsequent runs, press **Enter** to reuse your saved UID, or enter a new UID to switch accounts.
   * *(Optional)* If you use `.env` (copied from `.env.example`, which defaults to `GENSHIN_UID=000000000`), replacing it with your UID or entering it in the terminal prompt will take care of it.

---

## ⚙️ Customizing Builds (`builds_meta.json`)

You can add or edit character targets in `builds_meta.json` using the official English names for weapons, artifact sets, and stats. Use the `"Dummy"` template as a base:

```json
{
  "Character Name": {
    "weapons": ["Recommended Weapon 1", "Recommended Weapon 2"],
    "weapon_level_min": 90,
    "level_min": 90,
    "talents_min": {
      "normal": 9,
      "skill": 6,
      "burst": 9
    },
    "ideal_set": ["Best 4pc Set", "Alternative 4pc Set"],
    "main_stats": {
      "sands": ["ATK%"],
      "goblet": ["Electro DMG Bonus"],
      "circlet": ["CRIT DMG", "CRIT Rate"]
    },
    "target_stats": {
      "atk": 2000,
      "em": 0,
      "crit_rate": 65,
      "crit_dmg": 180,
      "energy_recharge": 125
    }
  }
}
```
* **Multiple valid sets:** `ideal_set` accepts either a single set string (`"Obsidian Codex"`) or a list of valid sets (`["Fragment of Harmonic Whimsy", "Gladiator's Finale"]`).
* **Skip unused stats:** Set any unused stat in `target_stats` to `0` (for example `"em": 0`) to skip checking it.
* **Visible screen stats:** `target_stats` checks the **final visible stat screen** (include base 5% + ascension CRIT Rate, and exclude hidden in-combat 4-piece set buffs).

---

## 📁 Project Structure

```text
genshin-build-tracker-cli/
├── .env.example      # Example environment config (default placeholder: 000000000)
├── .gitignore        # Ignores .env, config.json, and local Python environments
├── builds_meta.json  # Customizable character build targets
├── enka_reader.py    # Fetches & parses showcase data from Enka.Network
├── evaluator.py      # Priority progression rules (Weapon -> Level -> Talents -> Artifacts)
├── gbt-cli.bat       # Windows one-click launcher
├── main.py           # Entry point, UID prompt, & formatted terminal output
├── preview.png       # Terminal output preview
└── requirements.txt  # Python dependencies
```

---

## 📜 License & Disclaimer

* Licensed under the **GNU General Public License v3.0 (GPL-3.0)**.
* Powered by [Enka.Network](https://enka.network/) via [enka-py](https://github.com/seriaati/enka-py).
* *This is a fan-made open-source project and is not affiliated with HoYoverse / Cognosphere or Enka.Network.*