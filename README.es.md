# ⚔️ Genshin Build Tracker CLI

🌐 [English Version](README.md)

Herramienta ligera de consola en Python que revisa el progreso de tus personajes de **Genshin Impact** usando **Enka.Network** y te dice exactamente qué debes mejorar o farmear primero.

A diferencia de los escáneres completos de inventario o calculadoras complejas de daño, este programa te entrega un resumen instantáneo en tu terminal en menos de 2 segundos a partir de tu Vitrina pública.

---

## ✨ Características

* **Evaluación por orden estricto de prioridad:** Revisa cada personaje siguiendo el orden más eficiente de Resina:
  1. **Arma** (Arma recomendada y nivel)
  2. **Nivel del personaje**
  3. **Talentos** (Ataque Normal, Habilidad Elemental, Habilidad Definitiva)
  4. **Artefactos** (Set de 4 piezas, estadísticas principales y metas de Crítico / Recarga)
* **Resumen ordenado en terminal:** Separa automáticamente los personajes por mejorar (`📌 TO IMPROVE / FARM`), los que faltan por configurar (`⚠️ NOT CONFIGURED`) y los terminados (`🟢 READY`).
* **Metas personalizadas (`builds_meta.json`):** Tú decides los umbrales numéricos exactos para cada personaje sin depender de un ranking único.
* **Ejecución con un clic en Windows:** Incluye `gbt-cli.bat` para abrir el resumen directo desde el escritorio.

---

## 👥 Personajes Soportados (67 preconfigurados)

`builds_meta.json` ya incluye metas cuantitativas para **67 personajes populares y del meta actual** (además de la plantilla `Dummy` para añadir más fácilmente):

* **Más usados en Vitrinas y 4★ clave (20):**
  `Arlecchino`, `Bennett`, `Chevreuse`, `Columbina`, `Fischl`, `Flins`, `Furina`, `Iansan`, `Kaedehara Kazuha`, `Kuki Shinobu`, `Mavuika`, `Nahida`, `Neuvillette`, `Raiden Shogun`, `Skirk`, `Sucrose`, `Xiangling`, `Xingqiu`, `Yelan`, `Zhongli`

* **DPS y Soportes del Meta actual (22):**
  `Citlali`, `Cyno`, `Durin`, `Escoffier`, `Ineffa`, `Kinich`, `Lauma`, `Linnea`, `Mitya`, `Mualani`, `Nefer`, `Nicole`, `Odette`, `Sandrone`, `Varesa`, `Varka`, `Vesna`, `Vodyanitsa`, `Wriothesley`, `Xilonen`, `Yae Miko`, `Zibai`

* **Favoritos clásicos y opciones de nicho (25):**
  `Alhaitham`, `Alyosha`, `Beidou`, `Chasca`, `Chiori`, `Clorinde`, `Diona`, `Faruzan`, `Gaming`, `Hu Tao`, `Illuga`, `Kamisato Ayaka`, `Keqing`, `Lan Yan`, `Mona`, `Navia`, `Nilou`, `Ororon`, `Qiqi`, `Sangonomiya Kokomi`, `Shenhe`, `Xiao`, `Xianyun`, `Yaoyao`, `Yumemizuki Mizuki`

> ¿Falta algún personaje? Puedes agregarlo directamente en `builds_meta.json` o enviar un Pull Request.

---

## 📸 Vista previa

> *(Opcional: sube una captura de tu terminal llamada `preview.png` — recuerda tapar tu UID si prefieres privacidad).*
<!-- ![Vista previa en terminal](preview.png) -->

---

## 📋 Requisitos

* **Python 3.10+**
* Tener tus personajes colocados en la **Vitrina de Personajes** del juego con la opción **"Mostrar detalles de personajes"** activada *(los cambios dentro del juego tardan unos 5 minutos en reflejarse en Enka.Network)*.

---

## 🚀 Instalación y Uso

1. **Clona el repositorio:**
   ```bash
   git clone https://github.com/Elteclaas/genshin-build-tracker-cli.git
   cd genshin-build-tracker-cli
   ```

2. **Instala las dependencias:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configura tu UID *(opcional)*:**
   Renombra `.env.example` a `.env` y coloca tu UID de Genshin Impact:
   ```env
   GENSHIN_UID=tu_uid_aqui
   ```
   *(Si no existe el archivo `.env`, el programa te pedirá el UID directamente en la consola).*

4. **Ejecuta el programa:**
   ```bash
   python main.py
   ```
   En Windows también puedes hacer doble clic en **`gbt-cli.bat`**.

---

## ⚙️ Cómo personalizar tus metas (`builds_meta.json`)

Puedes agregar o modificar personajes en `builds_meta.json` usando los nombres oficiales en inglés para armas, sets y estadísticas. Usa la plantilla `"Dummy"` como base:

```json
{
  "Nombre del Personaje": {
    "weapons": ["Arma Recomendada 1", "Arma Recomendada 2"],
    "weapon_level_min": 90,
    "level_min": 90,
    "talents_min": {
      "normal": 9,
      "skill": 6,
      "burst": 9
    },
    "ideal_set": "Nombre del Set en Inglés",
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
* **Tip:** Si un stat en `target_stats` no le sirve al personaje, déjalo en `0` (por ejemplo `"em": 0`) para que el programa lo ignore.
* `target_stats` evalúa los números **visibles en la pantalla de atributos del juego** (es decir, incluye el 5% base + ascensión en `crit_rate`, pero sin sumar bonos ocultos de sets en combate).

---

## 📁 Estructura del proyecto

```text
genshin-build-tracker-cli/
├── .env.example      # Archivo de ejemplo para tu UID
├── .gitignore
├── builds_meta.json  # Base de datos editable con metas por personaje
├── enka_reader.py    # Descarga y traduce la vitrina desde Enka.Network
├── evaluator.py      # Motor de reglas (Arma -> Nivel -> Talentos -> Artefactos)
├── main.py           # Archivo principal y formato del resumen en consola
├── requirements.txt  # Dependencias de Python
└── gbt-cli.bat   # Lanzador rápido para Windows
```

---

## 📜 Licencia y Aviso

* Distribuido bajo licencia **GNU General Public License v3.0 (GPL-3.0)**.
* Datos obtenidos gracias a [Enka.Network](https://enka.network/) mediante [enka-py](https://github.com/seriaati/enka-py).
* *Proyecto de código abierto hecho por fans. No está afiliado a HoYoverse / Cognosphere ni a Enka.Network.*
