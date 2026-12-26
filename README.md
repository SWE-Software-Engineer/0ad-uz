**O‘zbekcha** · [English](README.en.md)

# 0 A.D. — Mac’da o‘rnatish va o‘ynash qo‘llanmasi

**0 A.D.: Empires Ascendant** — qadimgi dunyo haqidagi bepul, ochiq kodli real vaqtli strategiya o‘yini. Shahar qurasiz, resurs yig‘asiz, qo‘shin to‘playsiz va raqibni yengasiz. Yolg‘iz kompyuterga qarshi yoki internet orqali do‘stlar bilan o‘ynash mumkin.

Bu repoda o‘yinning Apple Silicon (M seriyali) Mac uchun rasmiy 0.28.0 nashri va uni o‘rnatish hamda o‘ynash bo‘yicha o‘zbekcha va inglizcha qadamma-qadam qo‘llanma jamlangan. Maqsad: Mac ishlatadigan odam o‘yinni hech kimning yordamisiz o‘rnatib, o‘ynay olsin.

![Afrika savannasi xaritasida o‘yin boshlanishi](media/savanna.jpg)

**Muhim:** o‘yin kodi o‘zgartirilmagan. Relizdagi DMG — Wildfire Games chiqargan rasmiy fayl, u Apple tomonidan tasdiqlangan (notarized). Bu yerda faqat qo‘llanma va o‘rnatish skripti qo‘shilgan.

## Yuklashdan oldin

- Mac’da Apple M seriyasidagi chip bo‘lishi kerak. **Apple menyusi → About This Mac** orqali tekshiring. Bu DMG Intel Mac uchun mos emas.
- Diskda kamida 6 GB bo‘sh joy kerak: yuklanadigan fayl 1,7 GB, o‘rnatilgan o‘yin 3,5 GB.
- M1 Pro, 16 GB xotirali MacBook’da sinalgan: o‘yin silliq ishlaydi.

[**0 A.D. 0.28.0 ni yuklab olish (.dmg, 1,7 GB)**](https://github.com/SWE-Software-Engineer/0ad-uz/releases/download/v0.28.0-macos-arm64/0ad-0.28.0-macos-aarch64.dmg) · [Reliz haqida](https://github.com/SWE-Software-Engineer/0ad-uz/releases/tag/v0.28.0-macos-arm64)

## O‘rnatish

### 1-usul: DMG orqali

1. **Downloads** papkasidan **0ad-0.28.0-macos-aarch64.dmg** faylini ikki marta bosing.
2. Ochilgan oynada **0 A.D.** belgisini **Applications** ustiga sudrang.
3. **Finder → Applications → 0 A.D.** orqali o‘yinni oching.

Birinchi marta ochganda macOS o‘yinni tekshiradi, bu bir-ikki daqiqa olishi mumkin. «Internetdan yuklangan dastur, ochilsinmi?» degan oyna chiqsa, **Open** tugmasini bosing.

### 2-usul: Homebrew orqali

Terminal’da bitta buyruq:

```bash
brew install --cask 0-ad
```

Yoki shu repodagi skriptni ishga tushiring. U Homebrew borligini tekshiradi va o‘yinni o‘rnatadi:

```bash
./install-macos.sh
```

### O‘chirish

```bash
brew uninstall --cask 0-ad
```

DMG orqali o‘rnatgan bo‘lsangiz, **Applications** ichidagi **0 A.D.** ni Trash’ga tashlang. Sozlamalar va saqlangan o‘yinlar `~/Library/Application Support/0ad` papkasida turadi.

## O‘yinni o‘zbekcha qilish

O‘yin to‘liq o‘zbek tiliga tarjima qilingan: menyular, sozlamalar, binolar, jangchilar, texnologiyalar, xaritalar, o‘rgatuvchi dars va tarixiy ma’lumotlar — jami 6 976 ta yozuv. Tarjima alohida «uzbek» modi sifatida keladi, o‘yinning o‘zi o‘zgarmaydi. Ovozlar asl holicha qoladi.

![O‘zbekcha 0 A.D.](media/uzbekcha.jpg)

**Oson yo‘l (skript bilan):**

1. Avval o‘yinni yuqoridagi usullardan biri bilan o‘rnating va kamida bir marta ochib-yoping.
2. Shu sahifaning tepasidagi yashil **Code → Download ZIP** tugmasi bilan reponi yuklab oling va ZIP faylni ikki marta bosib oching.
3. **Terminal** ilovasini oching, `cd ` deb yozing (oxirida bo‘sh joy bilan), ochilgan papkani Terminal oynasiga sudrab tashlang va Enter bosing.
4. Quyidagi buyruqni yozib Enter bosing:

```bash
./install-uzbek.sh
```

5. 0 A.D. ni oching — hammasi o‘zbekcha bo‘ladi.

**Qo‘lda:**

1. `mods/uzbek` papkasini `~/Library/Application Support/0ad/mods/` ichiga nusxalang (Finder’da **Go → Go to Folder…** orqali shu manzilni oching).
2. O‘yinda **Settings → Mod Selection** ni oching, **uzbek** modini tanlab **Enable**, keyin **Save and Restart** bosing.
3. **Settings → Language** da **oʻzbek** tilini tanlang.

**Tugmalar Mac klaviaturasi bo‘yicha.** Mod tugma nomlarini Mac’dagi yozuvi bilan ko‘rsatadi: Ctrl o‘rniga **Control**, Alt o‘rniga **Option**, Super o‘rniga **Command**. Windows yoki Linux’da o‘ynasangiz, `user.cfg` fayliga `uzbek.mackeys = "false"` qatorini qo‘shing.

**Inglizchaga qaytarish:** `./install-uzbek.sh --remove`

Mod ko‘p kishilik o‘yinga xalaqit bermaydi: tarjimasi yo‘q o‘yinchilar bilan ham birga o‘ynay olasiz.

## Qanday o‘ynaladi

To‘liq qo‘llanma: [docs/oynash-qollanmasi.md](docs/oynash-qollanmasi.md)

Eng asosiysi:

- **Chap tugma** — tanlash. Bosib turib sudrasangiz, to‘rtburchak ichidagi hamma odam tanlanadi.
- **O‘ng tugma** — buyruq. Yerga bossangiz yuradi, daraxtga bossangiz o‘tin kesadi, dushmanga bossangiz hujum qiladi.
- Yangi boshlovchi uchun raqib darajasini **Very Easy** yoki **Sandbox** qilib qo‘ying.

![Uylar qurilgan baza](media/baza.jpg)

## Do‘stlar bilan o‘ynash

Asosiy menyuda **Multiplayer** bo‘limi bor:

- **Game Lobby** — umumiy onlayn zal. Bepul hisob ochib, boshqa o‘yinchilarni topasiz.
- **Host Game / Join Game** — bir kishi o‘yin ochadi, qolganlar uning IP manzili orqali ulanadi. Bir xil Wi-Fi’dagi kompyuterlar uchun eng oson yo‘l.

Hamma o‘yinchida o‘yin versiyasi bir xil (0.28.0) bo‘lishi kerak. O‘yin Windows, Linux va Mac’da ishlaydi, ular birga o‘ynay oladi.

## O‘zimiz kiritadigan o‘zgarishlar

0 A.D. modlar orqali o‘zgartiriladi: bular asl o‘yin ustiga yuklanadigan kichik skript va sozlama papkalari, dvigatelni qayta yig‘ish kerak emas. Biz kiritadigan har bir o‘zgarish shu reponing [`mods/`](mods/) papkasida e’lon qilinadi. Hozircha bitta mod bor: [`mods/uzbek`](mods/uzbek) — to‘liq o‘zbekcha tarjima. Tarjima matnlari [`translations/uz`](translations/uz) papkasida turadi; ularni tuzatgach `python3 tools/build_po.py translations/pot translations/uz mods/uzbek/l10n` buyrug‘i modni qayta yig‘adi.

## Loyiha haqida

0 A.D. ni [Wildfire Games](https://play0ad.com) ko‘ngillilar jamoasi yaratadi. Bu repo rasmiy loyiha emas va Wildfire Games bilan bog‘liq emas.

- Rasmiy sayt: <https://play0ad.com>
- Manba kodi: <https://gitea.wildfiregames.com/0ad/0ad>
- Litsenziya va mualliflar: [NOTICE.md](NOTICE.md)
