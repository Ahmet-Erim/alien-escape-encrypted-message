# 👽 Alien Escape: Encrypted Message

![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?logo=python&logoColor=white)
![PyQt5](https://img.shields.io/badge/GUI-PyQt5-41CD52?logo=qt&logoColor=white)

**[English](#english) · [Türkçe](#türkçe)**

---

## English

A desktop word-guessing game with a sci-fi twist: an alien is closing in, and the only way out is to crack an encrypted message before it reaches you. Built with Python and PyQt5 as a university lab project.

### Features

- **Hidden sci-fi phrases** such as *"rocket launch"* or *"quantum drive"*, picked at random each round.
- **10-second timer per guess.** If time runs out, the alien gets one step closer.
- **6 lives with an ASCII alien** that changes as you lose them.
- **Trap letters** (`x`, `z`, `j`, `q`): a wrong guess with one of these costs **2** lives instead of 1.
- **One hint per game.** It reveals a random hidden letter but costs a life.
- **Sound effects** for correct and wrong guesses, wins and losses.
- **Score log**: every game result (win/loss, phrase, duration) is appended to `scores.txt`.

### Tech Stack

| Area | Technology |
|------|------------|
| Language | Python 3 |
| GUI | PyQt5 (`QWidget`, `QTimer`, custom stylesheet) |
| Audio | `playsound` |

### Getting Started

```bash
cd "Project3 - LAB2 Python"
pip install PyQt5 playsound==1.2.2
python proje3.py
```

> The game plays `correct.mp3`, `wrong.mp3`, `win.mp3` and `lose.mp3` from the folder you run it in. They are stored in `sounds/`, so copy them next to `proje3.py` to hear them. If a sound cannot be played, the game continues silently.

### Project Structure

```
Project3 - LAB2 Python/
├── proje3.py     # Game window, rules and timer logic
├── scores.txt    # Game history (appended after every game)
└── sounds/       # Sound effects
```

---

## Türkçe

Bilim kurgu temalı bir masaüstü kelime tahmin oyunu: Bir uzaylı sana yaklaşıyor ve kaçmanın tek yolu, uzaylı seni yakalamadan şifreli mesajı çözmek. Python ve PyQt5 ile bir üniversite laboratuvar projesi olarak geliştirildi.

### Özellikler

- **Gizli bilim kurgu ifadeleri**: Her turda *"rocket launch"*, *"quantum drive"* gibi ifadelerden biri rastgele seçilir.
- **Her tahmin için 10 saniye.** Süre dolarsa uzaylı bir adım daha yaklaşır.
- **6 can ve ASCII uzaylı**: Can kaybettikçe uzaylının görüntüsü değişir.
- **Tuzaklı harfler** (`x`, `z`, `j`, `q`): Bu harflerle yapılan yanlış tahmin 1 yerine **2** can götürür.
- **Oyun başına bir ipucu**: Rastgele bir gizli harfi açar ama bir cana mal olur.
- **Ses efektleri**: Doğru/yanlış tahmin, kazanma ve kaybetme sesleri.
- **Skor kaydı**: Her oyunun sonucu (kazandı/kaybetti, ifade, süre) `scores.txt` dosyasına eklenir.

### Kullanılan Teknolojiler

| Alan | Teknoloji |
|------|-----------|
| Dil | Python 3 |
| Arayüz | PyQt5 (`QWidget`, `QTimer`, özel stil dosyası) |
| Ses | `playsound` |

### Kurulum ve Çalıştırma

```bash
cd "Project3 - LAB2 Python"
pip install PyQt5 playsound==1.2.2
python proje3.py
```

> Oyun `correct.mp3`, `wrong.mp3`, `win.mp3` ve `lose.mp3` dosyalarını çalıştırıldığı klasörde arar. Bu dosyalar `sounds/` klasöründe durduğu için, sesleri duymak istersen onları `proje3.py` ile aynı klasöre kopyala. Ses çalınamazsa oyun sessiz devam eder.

### Proje Yapısı

```
Project3 - LAB2 Python/
├── proje3.py     # Oyun penceresi, kurallar ve zamanlayıcı
├── scores.txt    # Oyun geçmişi (her oyundan sonra eklenir)
└── sounds/       # Ses efektleri
```
