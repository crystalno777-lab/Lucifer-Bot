# Lucifer

Developed by Shivam / Zector

## Setup
1. `pip install -r requirements.txt` (Python 3.11+, discord.py 2.6+)
2. `.env` me `TOKEN=` aur `OWNER_IDS=` bharo
3. `python main.py`

Default prefix: `?`  (per-server prefix change bhi hota hai)
Help menu: `?help` (dropdown se 7 categories)

Emoji sync: pehli baar start par bot apne application emojis upload karta hai. Skip karne ke liye `.env` me `EMOJI_SYNC=false`.

## Termux
```
pkg update && pkg upgrade -y
pkg install python git libjpeg-turbo libpng freetype python-numpy python-pillow rust binutils clang make -y
cd lucifer            # bot ko hamesha isi folder se chalao (db/ aur config.yml relative paths hain)
pip install -r requirements.txt
python main.py
```
Agar numpy/Pillow pip se build fail ho to unhe requirements.txt se hata do (pkg wale use honge).
