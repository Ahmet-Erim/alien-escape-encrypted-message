import sys
import random
import time
from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout, QHBoxLayout,
    QMessageBox, QSpinBox, QFrame
)
from PyQt5.QtCore import QTimer, Qt
from PyQt5.QtGui import QFont
import playsound

kelimeler = [
    "rocket launch", "solar panel", "space mission", "alien invasion", "galactic empire",
    "wormhole jump", "quantum drive", "asteroid field", "cosmic ray", "lunar module"
]
tuzakli_harfler = set("xzjq")

class AlienEscapeGame(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Uzaylıdan Kaçış - Şifreli Mesaj")
        self.setFixedSize(650, 440)
        self.setStyleSheet("""
            QWidget {
                background: #232946;
                color: #eebbc3;
            }
            QLabel#Title {
                color: #eebbc3;
                background: #121629;
                border-radius: 12px;
                padding: 10px 0;
            }
            QLabel#Word {
                color: #fffffe;
                background: #393d5b;
                border-radius: 10px;
                padding: 8px 0;
                font-weight: bold;
            }
            QLabel#Alien {
                color: #eebbc3;
                background: #393d5b;
                border-radius: 10px;
                padding: 8px 0;
            }
            QLineEdit, QSpinBox {
                background: #b8c1ec;
                color: #232946;
                border-radius: 8px;
                padding: 4px;
                font-size: 18px;
            }
            QPushButton {
                background: #eebbc3;
                color: #232946;
                border-radius: 8px;
                padding: 8px 18px;
                font-size: 16px;
                font-weight: bold;
            }
            QPushButton:hover {
                background: #ffd6e0;
            }
            QLabel#Status {
                color: #b8c1ec;
                font-size: 15px;
            }
        """)
        self.init_ui()
        self.reset_game()

    def init_ui(self):
        # Fontlar
        self.title_font = QFont("Segoe UI", 28, QFont.Bold)
        self.word_font = QFont("Consolas", 26, QFont.Bold)
        self.label_font = QFont("Segoe UI", 15)
        self.input_font = QFont("Consolas", 18)

        # Başlık
        self.title_label = QLabel("🚀 Uzaylıdan Kaçış 🚀")
        self.title_label.setFont(self.title_font)
        self.title_label.setAlignment(Qt.AlignCenter)
        self.title_label.setObjectName("Title")

        # İnce çizgi
        self.line1 = QFrame()
        self.line1.setFrameShape(QFrame.HLine)
        self.line1.setFrameShadow(QFrame.Sunken)
        self.line1.setStyleSheet("color: #b8c1ec;")

        # Şifreli kelime
        self.word_label = QLabel("")
        self.word_label.setFont(self.word_font)
        self.word_label.setAlignment(Qt.AlignCenter)
        self.word_label.setObjectName("Word")

        # Giriş ve butonlar
        self.entry = QLineEdit()
        self.entry.setFont(self.input_font)
        self.entry.setMaxLength(1)
        self.entry.setFixedWidth(45)
        self.entry.setAlignment(Qt.AlignCenter)
        self.entry.returnPressed.connect(self.guess_letter)

        self.guess_btn = QPushButton("Tahmin Et")
        self.guess_btn.clicked.connect(self.guess_letter)

        self.hint_btn = QPushButton("İpucu Al (1 kez)")
        self.hint_btn.clicked.connect(self.use_hint)

        input_layout = QHBoxLayout()
        input_layout.addStretch()
        input_layout.addWidget(self.entry)
        input_layout.addWidget(self.guess_btn)
        input_layout.addWidget(self.hint_btn)
        input_layout.addStretch()

        # Kalan süre, hak, ipucu
        self.timer_label = QLabel("Kalan Süre: 10")
        self.timer_label.setFont(self.label_font)
        self.timer_label.setObjectName("Status")
        self.lives_label = QLabel("Kalan Hak: 6")
        self.lives_label.setFont(self.label_font)
        self.lives_label.setObjectName("Status")
        self.hint_status_label = QLabel("İpucu: Kullanılabilir")
        self.hint_status_label.setFont(self.label_font)
        self.hint_status_label.setObjectName("Status")

        status_layout = QHBoxLayout()
        status_layout.addStretch()
        status_layout.addWidget(self.timer_label)
        status_layout.addSpacing(20)
        status_layout.addWidget(self.lives_label)
        status_layout.addSpacing(20)
        status_layout.addWidget(self.hint_status_label)
        status_layout.addStretch()

        # Uzaylı görseli
        self.ascii_alien = [
            "🚀------👽", "🚀-----👽", "🚀----👽", "🚀---👽", "🚀--👽", "🚀-👽", "🚀👽"
        ]
        self.alien_label = QLabel(self.ascii_alien[0])
        self.alien_label.setFont(QFont("Consolas", 24))
        self.alien_label.setAlignment(Qt.AlignCenter)
        self.alien_label.setObjectName("Alien")

        # Yeniden başlat
        self.reset_btn = QPushButton("Yeniden Başlat")
        self.reset_btn.clicked.connect(self.reset_game)

        # Ana düzen
        main_layout = QVBoxLayout()
        main_layout.addWidget(self.title_label)
        main_layout.addWidget(self.line1)
        main_layout.addSpacing(8)
        main_layout.addWidget(self.word_label)
        main_layout.addSpacing(8)
        main_layout.addLayout(input_layout)
        main_layout.addSpacing(8)
        main_layout.addLayout(status_layout)
        main_layout.addSpacing(8)
        main_layout.addWidget(self.alien_label)
        main_layout.addSpacing(8)
        main_layout.addWidget(self.reset_btn)
        main_layout.addStretch()
        self.setLayout(main_layout)

        # Timer
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_timer)

    def reset_game(self):
        self.secret = random.choice(kelimeler)
        self.guessed = set()
        self.wrong_guesses = 0
        self.max_wrong = 6
        self.hint_used = False
        self.start_time = time.time()
        self.time_left = 10
        self.update_display_word()
        self.word_label.setText(self.display_word)
        self.alien_label.setText(self.ascii_alien[self.wrong_guesses])
        self.lives_label.setText(f"Kalan Hak: {self.max_wrong - self.wrong_guesses}")
        self.hint_status_label.setText("İpucu: Kullanılabilir")
        self.timer_label.setText(f"Kalan Süre: {self.time_left}")
        self.entry.setText("")
        self.entry.setEnabled(True)
        self.guess_btn.setEnabled(True)
        self.hint_btn.setEnabled(True)
        self.timer.start(1000)

    def update_display_word(self):
        self.display_word = " ".join([
            c if (c == ' ' or c.lower() in self.guessed) else '_' for c in self.secret
        ])

    def guess_letter(self):
        letter = self.entry.text().lower()
        self.entry.setText("")
        if not letter or len(letter) != 1 or not letter.isalpha():
            QMessageBox.warning(self, "Uyarı", "Lütfen bir harf giriniz!")
            return
        if letter in self.guessed:
            QMessageBox.information(self, "Bilgi", "Bu harfi zaten denediniz.")
            return
        self.guessed.add(letter)
        if letter in self.secret.lower():
            self.play_sound("correct.mp3")
            self.update_display_word()
            self.word_label.setText(self.display_word)
            if '_' not in self.display_word:
                self.game_over(True)
        else:
            if letter in tuzakli_harfler:
                self.wrong_guesses += 2
            else:
                self.wrong_guesses += 1
            self.play_sound("wrong.mp3")
            if self.wrong_guesses > self.max_wrong:
                self.wrong_guesses = self.max_wrong
            self.alien_label.setText(self.ascii_alien[self.wrong_guesses])
            if self.wrong_guesses >= self.max_wrong:
                self.game_over(False)
        self.lives_label.setText(f"Kalan Hak: {self.max_wrong - self.wrong_guesses}")
        self.hint_status_label.setText(f"İpucu: {'Kullanıldı' if self.hint_used else 'Kullanılabilir'}")
        self.time_left = 10
        self.timer_label.setText(f"Kalan Süre: {self.time_left}")

    def use_hint(self):
        if self.hint_used:
            QMessageBox.information(self, "Bilgi", "İpucu hakkınızı kullandınız!")
            return
        first_letter = self.secret[0].lower()
        if first_letter not in self.guessed and first_letter.isalpha():
            self.guessed.add(first_letter)
        else:
            # Açılmamış harfleri bul
            acilmamis_harfler = [c.lower() for c in set(self.secret) if c.isalpha() and c.lower() not in self.guessed]
            if acilmamis_harfler:
                random_letter = random.choice(acilmamis_harfler)
                self.guessed.add(random_letter)
        self.hint_used = True
        self.wrong_guesses += 1
        self.update_display_word()
        self.word_label.setText(self.display_word)
        self.alien_label.setText(self.ascii_alien[self.wrong_guesses])
        self.lives_label.setText(f"Kalan Hak: {self.max_wrong - self.wrong_guesses}")
        self.hint_status_label.setText(f"İpucu: {'Kullanıldı' if self.hint_used else 'Kullanılabilir'}")
        if self.wrong_guesses >= self.max_wrong:
            self.game_over(False)

    def update_timer(self):
        self.time_left -= 1
        self.timer_label.setText(f"Kalan Süre: {self.time_left}")
        if self.time_left <= 0:
            self.wrong_guesses += 1
            self.alien_label.setText(self.ascii_alien[self.wrong_guesses])
            self.lives_label.setText(f"Kalan Hak: {self.max_wrong - self.wrong_guesses}")
            if self.wrong_guesses >= self.max_wrong:
                self.game_over(False)
            else:
                self.time_left = 10
                self.timer_label.setText(f"Kalan Süre: {self.time_left}")

    def game_over(self, won):
        self.timer.stop()
        duration = int(time.time() - self.start_time)
        if won:
            self.play_sound("win.mp3")
            QMessageBox.information(self, "Tebrikler!", f"Kazandınız! Şifre: {self.secret}\nSüre: {duration} saniye")
            self.save_score("KAZANDI", duration)
        else:
            self.play_sound("lose.mp3")
            QMessageBox.information(self, "Kaybettiniz!", f"Kaybettiniz! Şifre: {self.secret}\nSüre: {duration} saniye")
            self.save_score("KAYBETTİ", duration)
        self.guess_btn.setEnabled(False)
        self.entry.setEnabled(False)
        self.hint_btn.setEnabled(False)

    def save_score(self, result, duration):
        tarih = time.strftime("%Y-%m-%d %H:%M")
        with open("scores.txt", "a", encoding="utf-8") as f:
            f.write(f"{tarih} | {result} | {self.secret} | {duration} saniye\n")

    def play_sound(self, sound_file):
        try:
            playsound.playsound(sound_file, block=False)
        except Exception:
            pass  # Ses dosyası yoksa hata verme

if __name__ == "__main__":
    app = QApplication(sys.argv)
    game = AlienEscapeGame()
    game.show()
    sys.exit(app.exec_()) 