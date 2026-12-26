#!/bin/bash
# 0 A.D. ni Mac'ga Homebrew orqali o'rnatadi.
set -euo pipefail

if [[ "$(uname -s)" != "Darwin" ]]; then
  echo "Bu skript faqat macOS uchun." >&2
  exit 1
fi

if ! command -v brew >/dev/null 2>&1; then
  echo "Homebrew topilmadi. Avval uni o'rnating: https://brew.sh" >&2
  echo "Yoki README'dagi DMG faylini yuklab oling." >&2
  exit 1
fi

if [[ -d "/Applications/0 A.D..app" ]]; then
  echo "0 A.D. allaqachon o'rnatilgan: /Applications/0 A.D..app"
  exit 0
fi

free_gb=$(df -g / | awk 'NR==2 {print $4}')
if (( free_gb < 6 )); then
  echo "Diskda joy yetarli emas: ${free_gb} GB bo'sh, kamida 6 GB kerak." >&2
  exit 1
fi

echo "0 A.D. yuklanmoqda (1,7 GB atrofida), bu bir necha daqiqa oladi..."
brew install --cask 0-ad

echo
echo "Tayyor. O'yinni Finder → Applications → 0 A.D. orqali oching."
