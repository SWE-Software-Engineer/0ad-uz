#!/bin/bash
# 0 A.D. ni o'zbekchaga o'tkazadi: "uzbek" modini o'rnatadi, yoqadi va o'yin tilini o'zbekcha qiladi.
# Switches 0 A.D. to Uzbek: installs the "uzbek" mod, enables it and sets the game language to Uzbek.
# Qaytarish / undo:  ./install-uzbek.sh --remove
set -e
HERE="$(cd "$(dirname "$0")" && pwd)"
DATA="$HOME/Library/Application Support/0ad"
CFG="$DATA/config/user.cfg"
MOD="$DATA/mods/uzbek"

if pgrep -x pyrogenesis >/dev/null; then
  echo "✗ 0 A.D. ochiq turibdi. Avval o'yinni yoping. (Quit 0 A.D. first.)"; exit 1
fi
mkdir -p "$DATA/config" "$DATA/mods"
touch "$CFG"
# eski qatorlarni olib tashlaymiz / drop our old lines
grep -v -E '^(locale|mod\.enabledmods) *=' "$CFG" > "$CFG.tmp" || true
mv "$CFG.tmp" "$CFG"

if [ "$1" = "--remove" ]; then
  rm -rf "$MOD"
  echo "✓ O'zbekcha mod olib tashlandi, o'yin yana inglizcha. (Uzbek mod removed.)"; exit 0
fi

rm -rf "$MOD"
cp -R "$HERE/mods/uzbek" "$MOD"
echo 'locale = "uz"' >> "$CFG"
echo 'mod.enabledmods = "mod public uzbek"' >> "$CFG"
echo "✓ Tayyor. 0 A.D. ni oching — hammasi o'zbekcha bo'ladi. (Done. Start 0 A.D.)"
