# ⚔️ Genshin Build Tracker CLI

🌐 [Versión en Español](README.es.md)

A lightweight Python CLI tool that tracks your **Genshin Impact** character build progression via **Enka.Network** and tells you exactly what to farm next.

Unlike full inventory scanners or complex damage optimizers, this tool gives you an instant terminal checklist from your public Character Showcase in under 2 seconds.

---

## ✨ Features

* **Strict Priority Evaluation:** Evaluates every character in optimal Resin-efficiency order:
  1. **Weapon** (Recommended weapon & level)
  2. **Character Level**
  3. **Talents** (Normal Attack, Elemental Skill, Elemental Burst)
  4. **Artifacts** (4-piece set, main stats, and target stats like CRIT / ER%)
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

> *(Optional: upload a screenshot of your terminal named `preview.png` — remember to hide your UID if you prefer privacy!)*
<!-- ![Terminal Preview](preview.png) -->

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

3. **Configure your UID *(optional)*:**
   Rename `.env.example` to `.env` and add your Genshin Impact UID:
   ```env
   GENSHIN_UID=your_uid_here
   ```
   *(If no `.env` file is found, the script will ask for your UID in the terminal).*

4. **Run the tracker:**
   ```bash
   python main.py
   ```
   On Windows, you can also double-click **`gbt-cli.bat`**.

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
    "ideal_set": "Artifact Set Name",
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
* **Tip:** Set any unused stat in `target_stats` to `0` (for example `"em": 0`) to skip checking it.
* `target_stats` checks the **final visible stat screen** (so include base 5% + ascension CRIT Rate, and exclude hidden in-combat 4-piece set buffs).

---

## 📁 Project Structure

```text
genshin-build-tracker-cli/
├── .env.example      # Example environment config
├── .gitignore
├── builds_meta.json  # Customizable character build targets
├── enka_reader.py    # Fetches & parses showcase data from Enka.Network
├── evaluator.py      # Priority progression rules (Weapon -> Level -> Talents -> Artifacts)
├── main.py           # Entry point & formatted terminal output
├── requirements.txt  # Python dependencies
└── gbt-cli.bat   # Windows one-click launcher
```

---

## 📜 License & Disclaimer

* Licensed under the **GNU General Public License v3.0 (GPL-3.0)**.
* Powered by [Enka.Network](https://enka.network/) via [enka-py](https://github.com/seriaati/enka-py).
* *This is a fan-made open-source project and is not affiliated with HoYoverse / Cognosphere or Enka.Network.*
