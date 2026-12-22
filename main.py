import os
import json
import random
import wave
import struct
import time

from kivy.app import App
from kivy.clock import Clock
from kivy.core.audio import SoundLoader
from kivy.core.window import Window
from kivy.metrics import dp, sp
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.widget import Widget
from kivy.uix.scrollview import ScrollView
from kivy.uix.textinput import TextInput
from kivy.uix.popup import Popup
from kivy.graphics import Color, Rectangle, Line, Ellipse, RoundedRectangle

Window.clearcolor = (0.04, 0.06, 0.10, 1)

COLS, ROWS = 20, 24
START = [(10, 12), (9, 12), (8, 12)]
COMBO_TIME = 4.0

ACHIEVEMENTS = {
    "first_bite": ("FIRST BITE", "Eat your first food"),
    "journey": ("START OF JOURNEY", "Reach 10 points"),
    "experienced": ("EXPERIENCED", "Reach 25 points"),
    "master": ("SNAKE MASTER", "Reach 50 points"),
    "legend": ("LEGEND", "Reach 100 points"),
    "winner": ("WINNER", "Fill the whole board"),
    "gold_hunter": ("GOLD HUNTER", "Eat your first golden apple")
}

SKINS = {
    "Green": {"price": 0, "head": (0.2, 1, 0.4, 1), "body": (0.05, 0.75, 0.3, 1)},
    "Gold": {"price": 50, "head": (1, 0.82, 0.12, 1), "body": (0.85, 0.55, 0.05, 1)},
    "Ice": {"price": 100, "head": (0.45, 0.9, 1, 1), "body": (0.12, 0.55, 0.9, 1)},
    "Fire": {"price": 150, "head": (1, 0.35, 0.08, 1), "body": (0.8, 0.12, 0.04, 1)},
    "Rainbow": {"price": 300, "head": (0.9, 0.3, 1, 1), "body": (0.35, 0.2, 0.9, 1)}
}

TEXT = {
    "EN": {
        "play": "PLAY", "settings": "SETTINGS", "shop": "SKIN SHOP",
        "achievements": "ACHIEVEMENTS", "back": "BACK", "nickname": "NICKNAME",
        "change_nick": "CHANGE NICKNAME", "save": "SAVE", "cancel": "CANCEL",
        "sound": "Sound", "vibration": "Vibration", "particles": "Particles",
        "theme": "Theme", "controls": "Button size", "language": "Language",
        "on": "ON", "off": "OFF", "small": "SMALL", "medium": "MEDIUM",
        "large": "LARGE", "owned": "OWNED", "buy": "BUY", "equipped": "EQUIPPED",
        "equip": "EQUIP", "coins": "COINS", "score": "SCORE", "best": "BEST",
        "combo": "COMBO", "pause": "PAUSE", "resume": "RESUME",
        "restart": "RESTART", "menu": "MENU", "paused": "PAUSED",
        "game_over": "GAME OVER", "win": "YOU WIN!", "player": "PLAYER",
        "not_enough": "Not enough coins!", "purchased": "Skin purchased!",
        "settings_title": "SETTINGS", "shop_title": "SKIN SHOP",
        "theme_neon": "Neon", "theme_classic": "Classic", "theme_purple": "Purple",
        "unlocked": "UNLOCKED", "locked": "LOCKED"
    },
    "RU": {
        "play": "ИГРАТЬ", "settings": "НАСТРОЙКИ", "shop": "МАГАЗИН СКИНОВ",
        "achievements": "ДОСТИЖЕНИЯ", "back": "НАЗАД", "nickname": "НИК",
        "change_nick": "СМЕНИТЬ НИК", "save": "СОХРАНИТЬ", "cancel": "ОТМЕНА",
        "sound": "Звук", "vibration": "Вибрация", "particles": "Эффекты",
        "theme": "Тема", "controls": "Размер кнопок", "language": "Язык",
        "on": "ВКЛ", "off": "ВЫКЛ", "small": "МАЛЕНЬКИЕ", "medium": "СРЕДНИЕ",
        "large": "БОЛЬШИЕ", "owned": "КУПЛЕНО", "buy": "КУПИТЬ", "equipped": "ВЫБРАН",
        "equip": "ВЫБРАТЬ", "coins": "МОНЕТЫ", "score": "СЧЁТ", "best": "РЕКОРД",
        "combo": "КОМБО", "pause": "ПАУЗА", "resume": "ДАЛЕЕ",
        "restart": "ЗАНОВО", "menu": "МЕНЮ", "paused": "ПАУЗА",
        "game_over": "ИГРА ОКОНЧЕНА", "win": "ПОБЕДА!", "player": "ИГРОК",
        "not_enough": "Недостаточно монет!", "purchased": "Скин куплен!",
        "settings_title": "НАСТРОЙКИ", "shop_title": "МАГАЗИН СКИНОВ",
        "theme_neon": "Неон", "theme_classic": "Классика", "theme_purple": "Фиолетовая",
        "unlocked": "ОТКРЫТО", "locked": "ЗАКРЫТО"
    },
    "AZ": {
        "play": "OYNA", "settings": "AYARLAR", "shop": "SKİN MAĞAZASI",
        "achievements": "NAİLİYYƏTLƏR", "back": "GERİ", "nickname": "NİK",
        "change_nick": "NİKİ DƏYİŞ", "save": "YADDA SAXLA", "cancel": "LƏĞV ET",
        "sound": "Səs", "vibration": "Titrəmə", "particles": "Effektlər",
        "theme": "Mövzu", "controls": "Düymə ölçüsü", "language": "Dil",
        "on": "AÇIQ", "off": "SÖNÜK", "small": "KİÇİK", "medium": "ORTA",
        "large": "BÖYÜK", "owned": "ALINIB", "buy": "AL", "equipped": "SEÇİLİB",
        "equip": "SEÇ", "coins": "SİKKƏ", "score": "XAL", "best": "REKORD",
        "combo": "KOMBO", "pause": "DAYAN", "resume": "DAVAM ET",
        "restart": "YENİDƏN", "menu": "MENYU", "paused": "DAYANDIRILDI",
        "game_over": "OYUN BİTDİ", "win": "QƏLƏBƏ!", "player": "OYUNÇU",
        "not_enough": "Sikkə kifayət deyil!", "purchased": "Skin alındı!",
        "settings_title": "AYARLAR", "shop_title": "SKİN MAĞAZASI",
        "theme_neon": "Neon", "theme_classic": "Klassik", "theme_purple": "Bənövşəyi",
        "unlocked": "AÇILIB", "locked": "BAĞLIDIR"
    }
}


class NeonButton(Button):
    """Dark button with a bright neon outline and soft outer glow."""
    def __init__(self, accent=(0.1, 1, 0.35, 1), **kwargs):
        self.accent = accent
        super().__init__(**kwargs)
        self.background_normal = ""
        self.background_down = ""
        self.background_color = (0, 0, 0, 0)
        self.color = (1, 1, 1, 1)
        self.bold = True
        with self.canvas.before:
            self.glow_color = Color(self.accent[0], self.accent[1], self.accent[2], 0.16)
            self.glow = RoundedRectangle(pos=self.pos, size=self.size, radius=[dp(13)])
            self.fill_color = Color(0.015, 0.075, 0.065, 1)
            self.fill = RoundedRectangle(pos=self.pos, size=self.size, radius=[dp(11)])
            self.border_color = Color(*self.accent)
            self.border_line = Line(rounded_rectangle=(self.x, self.y, self.width, self.height, dp(11)),
                               width=1.5)
        self.bind(pos=self.update_canvas, size=self.update_canvas)

    def update_canvas(self, *args):
        self.glow.pos = (self.x - dp(3), self.y - dp(3))
        self.glow.size = (self.width + dp(6), self.height + dp(6))
        self.fill.pos = self.pos
        self.fill.size = self.size
        self.border_line.rounded_rectangle = (self.x, self.y, self.width, self.height, dp(11))


class DirectionButton(NeonButton):
    """Neon direction button with a vector-drawn arrow (no font glyphs)."""
    def __init__(self, direction=(0, 1), **kwargs):
        self.direction = direction
        super().__init__(text="", **kwargs)
        with self.canvas.after:
            self.arrow_color = Color(0.88, 1.0, 0.92, 1)
            self.arrow_shaft = Line(points=[], width=dp(2.8), cap="round", joint="round")
            self.arrow_head_left = Line(points=[], width=dp(2.8), cap="round", joint="round")
            self.arrow_head_right = Line(points=[], width=dp(2.8), cap="round", joint="round")
        self.bind(pos=self.update_arrow, size=self.update_arrow)
        self.update_arrow()

    def update_arrow(self, *args):
        dx, dy = self.direction
        cx, cy = self.center
        ux, uy = float(dx), float(dy)
        # Keep the arrow comfortably inside the button on all screen sizes.
        length = min(self.width, self.height) * 0.19
        head = length * 0.48
        tip_x, tip_y = cx + ux * length, cy + uy * length
        base_x, base_y = cx - ux * length * 0.72, cy - uy * length * 0.72
        perp_x, perp_y = -uy, ux
        left_x = tip_x - ux * head + perp_x * head * 0.78
        left_y = tip_y - uy * head + perp_y * head * 0.78
        right_x = tip_x - ux * head - perp_x * head * 0.78
        right_y = tip_y - uy * head - perp_y * head * 0.78
        self.arrow_shaft.points = [base_x, base_y, tip_x, tip_y]
        self.arrow_head_left.points = [left_x, left_y, tip_x, tip_y]
        self.arrow_head_right.points = [right_x, right_y, tip_x, tip_y]


class VaaaaavaenGPTApp(App):
    def build(self):
        self.title = "VAAAAAVEN SNAKE"
        self.data_file = os.path.join(self.user_data_dir, "game_data.json")
        self.achievement_file = os.path.join(self.user_data_dir, "achievements.json")
        self.nickname_file = os.path.join(self.user_data_dir, "nickname.txt")
        self.unlocked = self.load_achievements()
        self.nickname = self.load_nickname()
        self.data = self.load_data()
        self.coins = int(self.data.get("coins", 0))
        self.owned_skins = set(self.data.get("owned_skins", ["Green"]))
        self.owned_skins.add("Green")
        self.equipped_skin = self.data.get("equipped_skin", "Green")
        if self.equipped_skin not in self.owned_skins or self.equipped_skin not in SKINS:
            self.equipped_skin = "Green"
        self.settings = {
            "language": "EN", "sound": True, "vibration": False,
            "particles": True, "theme": "Neon", "button_size": "Medium"
        }
        self.settings.update(self.data.get("settings", {}))
        if self.settings.get("language") not in TEXT:
            self.settings["language"] = "EN"
        if self.settings.get("theme") not in ("Neon", "Classic", "Purple"):
            self.settings["theme"] = "Neon"
        if self.settings.get("button_size") not in ("Small", "Medium", "Large"):
            self.settings["button_size"] = "Medium"

        self.manager = ScreenManager()
        self.menu_screen = MenuScreen(name="menu")
        self.game_screen = GameScreen(name="game")
        self.settings_screen = SettingsScreen(name="settings")
        self.shop_screen = ShopScreen(name="shop")
        self.achievements_screen = AchievementsScreen(name="achievements")
        for screen in (self.menu_screen, self.game_screen, self.settings_screen,
                       self.shop_screen, self.achievements_screen):
            self.manager.add_widget(screen)
        return self.manager

    def t(self, key):
        lang = self.settings.get("language", "EN")
        return TEXT.get(lang, TEXT["EN"]).get(key, key.upper())

    def load_data(self):
        try:
            with open(self.data_file, "r", encoding="utf-8") as f:
                result = json.load(f)
                return result if isinstance(result, dict) else {}
        except (OSError, ValueError, TypeError):
            return {}

    def save_data(self):
        self.data.update({
            "coins": self.coins, "owned_skins": list(self.owned_skins),
            "equipped_skin": self.equipped_skin, "settings": self.settings
        })
        try:
            with open(self.data_file, "w", encoding="utf-8") as f:
                json.dump(self.data, f, ensure_ascii=False)
        except OSError:
            pass

    def load_nickname(self):
        try:
            with open(self.nickname_file, "r", encoding="utf-8") as f:
                value = f.read().strip()
            return value[:12] if value else "PLAYER"
        except OSError:
            return "PLAYER"

    def save_nickname(self, nickname):
        self.nickname = nickname.strip()[:12] or "PLAYER"
        try:
            with open(self.nickname_file, "w", encoding="utf-8") as f:
                f.write(self.nickname)
        except OSError:
            pass
        self.menu_screen.update_nickname()
        self.game_screen.update_player_label()

    def load_achievements(self):
        try:
            with open(self.achievement_file, "r", encoding="utf-8") as f:
                value = json.load(f)
                return set(value) if isinstance(value, list) else set()
        except (OSError, ValueError, TypeError):
            return set()

    def save_achievements(self):
        try:
            with open(self.achievement_file, "w", encoding="utf-8") as f:
                json.dump(list(self.unlocked), f)
        except OSError:
            pass

    def unlock_achievement(self, achievement_id):
        if achievement_id in ACHIEVEMENTS and achievement_id not in self.unlocked:
            self.unlocked.add(achievement_id)
            self.save_achievements()
            if hasattr(self, "game_screen"):
                self.game_screen.message.text = "🏆 " + ACHIEVEMENTS[achievement_id][0]

    def add_coins(self, amount):
        self.coins += amount
        self.save_data()
        if hasattr(self, "shop_screen"):
            self.shop_screen.refresh()
        if hasattr(self, "menu_screen"):
            self.menu_screen.coins_label.text = f"{self.t('coins')}: {self.coins}"

    def apply_settings(self):
        self.save_data()
        Window.clearcolor = self.theme_background()
        self.menu_screen.refresh_texts()
        self.settings_screen.refresh()
        self.shop_screen.refresh()
        self.game_screen.refresh_texts()
        self.game_screen.board.draw_game()

    def theme_background(self):
        theme = self.settings.get("theme", "Neon")
        if theme == "Classic":
            return (0.07, 0.09, 0.07, 1)
        if theme == "Purple":
            return (0.09, 0.04, 0.15, 1)
        return (0.04, 0.06, 0.10, 1)

    def vibrate(self):
        if not self.settings.get("vibration", False):
            return
        try:
            from plyer import vibrator
            vibrator.vibrate(time=0.06)
        except Exception:
            pass


class GameBoard(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.snake = list(START)
        self.direction = (1, 0)
        self.next_direction = (1, 0)
        self.food = (14, 12)
        self.food_type = "normal"
        self.normal_apples = 0
        self.score = 0
        self.game_over = False
        self.paused = False
        self.timer = None
        self.combo = 0
        self.last_eat_time = None
        self.pause_started = None
        app = App.get_running_app()
        self.best_file = os.path.join(app.user_data_dir, "best.txt")
        self.best = self.load_best()
        self.sound = None
        self.create_sound()
        self.particles = []
        self.bind(pos=self.draw_game, size=self.draw_game)
        self.draw_game()

    def load_best(self):
        try:
            with open(self.best_file, "r") as f:
                return int(f.read())
        except (OSError, ValueError):
            return 0

    def save_best(self):
        try:
            with open(self.best_file, "w") as f:
                f.write(str(self.best))
        except OSError:
            pass

    def create_sound(self):
        try:
            sound_file = os.path.join(App.get_running_app().user_data_dir, "eat.wav")
            if not os.path.exists(sound_file):
                with wave.open(sound_file, "w") as wav:
                    wav.setnchannels(1)
                    wav.setsampwidth(2)
                    wav.setframerate(22050)
                    samples = []
                    for i in range(2500):
                        value = int(9000 * (1 - i / 2500) * (1 if i % 30 < 15 else -1))
                        samples.append(struct.pack("<h", value))
                    wav.writeframes(b"".join(samples))
            self.sound = SoundLoader.load(sound_file)
        except (OSError, wave.Error, struct.error):
            self.sound = None

    def spawn_food(self):
        free = [(x, y) for x in range(COLS) for y in range(ROWS) if (x, y) not in self.snake]
        return random.choice(free) if free else None

    def reset(self):
        self.stop()
        self.snake = list(START)
        self.direction = (1, 0)
        self.next_direction = (1, 0)
        self.score = 0
        self.normal_apples = 0
        self.food_type = "normal"
        self.food = self.spawn_food()
        self.game_over = False
        self.paused = False
        self.combo = 0
        self.last_eat_time = None
        self.pause_started = None
        screen = App.get_running_app().game_screen
        screen.message.text = ""
        screen.pause_button.text = App.get_running_app().t("pause")
        self.update_labels()
        self.timer = Clock.schedule_interval(self.update_game, 0.15)
        self.draw_game()

    def stop(self):
        if self.timer:
            self.timer.cancel()
            self.timer = None

    def toggle_pause(self, *args):
        if self.game_over:
            return
        app = App.get_running_app()
        screen = app.game_screen
        if self.paused:
            self.paused = False
            if self.pause_started is not None and self.last_eat_time is not None:
                self.last_eat_time += time.monotonic() - self.pause_started
            self.pause_started = None
            screen.pause_button.text = app.t("pause")
            screen.message.text = ""
            self.timer = Clock.schedule_interval(self.update_game, 0.15)
        else:
            self.paused = True
            self.pause_started = time.monotonic()
            self.stop()
            screen.pause_button.text = app.t("resume")
            screen.message.text = app.t("paused")
        self.draw_game()

    def change_direction(self, direction):
        if self.game_over or self.paused:
            return
        dx, dy = direction
        ox, oy = self.direction
        if (dx, dy) != (-ox, -oy):
            self.next_direction = (dx, dy)

    def update_combo(self):
        if self.last_eat_time is not None and time.monotonic() - self.last_eat_time > COMBO_TIME:
            self.combo = 0
            self.last_eat_time = None
            self.update_labels()

    def make_particles(self):
        if App.get_running_app().settings.get("particles", True):
            self.particles = [(random.uniform(-1, 1), random.uniform(-1, 1), 1.0) for _ in range(12)]
            Clock.schedule_once(lambda dt: self.clear_particles(), 0.25)

    def clear_particles(self):
        self.particles = []
        self.draw_game()

    def eat_food(self, app):
        now = time.monotonic()
        self.combo = self.combo + 1 if self.last_eat_time is not None and now - self.last_eat_time <= COMBO_TIME else 1
        self.last_eat_time = now
        bonus = self.combo - 1
        if self.food_type == "golden":
            self.score += 5 + bonus
            app.add_coins(5)
            self.normal_apples = 0
            app.unlock_achievement("gold_hunter")
            self.food_type = "normal"
        else:
            self.score += 1 + bonus
            app.add_coins(1)
            self.normal_apples += 1
            if self.normal_apples >= 5:
                self.food_type = "golden"
        if self.score >= 10: app.unlock_achievement("journey")
        if self.score >= 25: app.unlock_achievement("experienced")
        if self.score >= 50: app.unlock_achievement("master")
        if self.score >= 100: app.unlock_achievement("legend")
        if self.score > self.best:
            self.best = self.score
            self.save_best()
        if app.settings.get("sound", True) and self.sound:
            self.sound.play()
        app.vibrate()
        self.make_particles()
        self.update_labels()

    def update_game(self, dt):
        if self.game_over or self.paused:
            return
        self.update_combo()
        self.direction = self.next_direction
        x, y = self.snake[0]
        dx, dy = self.direction
        new_head = ((x + dx) % COLS, (y + dy) % ROWS)
        eating = new_head == self.food
        body = self.snake if eating else self.snake[:-1]
        if new_head in body:
            self.end_game(App.get_running_app().t("game_over"))
            return
        self.snake.insert(0, new_head)
        if eating:
            app = App.get_running_app()
            app.unlock_achievement("first_bite")
            self.eat_food(app)
            self.food = self.spawn_food()
            if self.food is None:
                app.unlock_achievement("winner")
                self.end_game(app.t("win"))
                return
        else:
            self.snake.pop()
        self.update_labels()
        self.draw_game()

    def end_game(self, message):
        self.game_over = True
        self.paused = False
        self.stop()
        screen = App.get_running_app().game_screen
        screen.message.text = message
        screen.pause_button.text = App.get_running_app().t("pause")
        self.update_labels()
        self.draw_game()

    def update_labels(self):
        screen = App.get_running_app().game_screen
        app = App.get_running_app()
        screen.score_label.text = f"{app.t('score')}: {self.score}"
        screen.best_label.text = f"{app.t('best')}: {self.best}"
        screen.combo_label.text = f"{app.t('combo')}: x{self.combo}" if self.combo >= 2 else f"{app.t('combo')}: -"

    def draw_game(self, *args):
        self.canvas.clear()
        cell = min(self.width / COLS if COLS else 1, self.height / ROWS if ROWS else 1)
        bw, bh = cell * COLS, cell * ROWS
        ox = self.x + (self.width - bw) / 2
        oy = self.y + (self.height - bh) / 2
        app = App.get_running_app()
        theme = app.settings.get("theme", "Neon")
        if theme == "Classic":
            board_bg, grid = (0.08, 0.12, 0.08, 1), (0.18, 0.25, 0.18, 1)
        elif theme == "Purple":
            board_bg, grid = (0.12, 0.06, 0.18, 1), (0.25, 0.15, 0.32, 1)
        else:
            board_bg, grid = (0.04, 0.07, 0.12, 1), (0.12, 0.17, 0.22, 1)
        skin = SKINS.get(app.equipped_skin, SKINS["Green"])
        with self.canvas:
            Color(*board_bg)
            Rectangle(pos=(ox, oy), size=(bw, bh))
            Color(*grid)
            for i in range(COLS + 1):
                Line(points=[ox + i * cell, oy, ox + i * cell, oy + bh], width=0.4)
            for i in range(ROWS + 1):
                Line(points=[ox, oy + i * cell, ox + bw, oy + i * cell], width=0.4)
            if self.food is not None:
                Color(*((1, 0.85, 0.05, 1) if self.food_type == "golden" else (1, 0.2, 0.25, 1)))
                Rectangle(pos=(ox + self.food[0] * cell + 2, oy + self.food[1] * cell + 2),
                          size=(cell - 4, cell - 4))
            for i, (sx, sy) in enumerate(self.snake):
                Color(*(skin["head"] if i == 0 else skin["body"]))
                Rectangle(pos=(ox + sx * cell + 1, oy + sy * cell + 1), size=(cell - 2, cell - 2))
            if self.particles:
                Color(1, 0.9, 0.25, 0.9)
                hx, hy = self.snake[0]
                for px, py, _ in self.particles:
                    Ellipse(pos=(ox + (hx + 0.5 + px) * cell - 2,
                                 oy + (hy + 0.5 + py) * cell - 2), size=(4, 4))
            if self.game_over or self.paused:
                Color(0, 0, 0, 0.65)
                Rectangle(pos=(ox, oy), size=(bw, bh))


class BaseScreen(Screen):
    def make_button(self, text, color=(0.12, 0.3, 0.5, 1), height=48):
        return Button(text=text, font_size="16sp", size_hint_y=None, height=dp(height),
                      background_normal="", background_color=color)


class MenuScreen(BaseScreen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.layout = BoxLayout(orientation="vertical", padding=dp(24), spacing=dp(12))
        self.title = Label(text="[b]VAAAAAVEN\\nSNAKE 6.0[/b]", markup=True,
                           font_size="34sp", color=(0.2, 1, 0.4, 1), size_hint_y=0.28)
        self.nickname_label = Label(text="PLAYER: PLAYER", font_size="17sp",
                                    color=(1, 0.85, 0.2, 1), size_hint_y=0.10)
        self.coins_label = Label(text="COINS: 0", font_size="16sp",
                                 color=(1, 0.85, 0.2, 1), size_hint_y=0.08)
        self.play = self.make_button("PLAY", (0.05, 0.65, 0.25, 1), 58)
        self.shop = self.make_button("SKIN SHOP", (0.5, 0.25, 0.65, 1))
        self.settings = self.make_button("SETTINGS", (0.15, 0.35, 0.65, 1))
        self.achievements = self.make_button("ACHIEVEMENTS", (0.15, 0.3, 0.55, 1))
        self.play.bind(on_press=lambda *_: setattr(self.manager, "current", "game"))
        self.shop.bind(on_press=lambda *_: setattr(self.manager, "current", "shop"))
        self.settings.bind(on_press=lambda *_: setattr(self.manager, "current", "settings"))
        self.achievements.bind(on_press=lambda *_: setattr(self.manager, "current", "achievements"))
        for w in (self.title, self.nickname_label, self.coins_label, self.play,
                  self.shop, self.settings, self.achievements):
            self.layout.add_widget(w)
        self.add_widget(self.layout)

    def update_nickname(self):
        app = App.get_running_app()
        self.nickname_label.text = f"{app.t('player')}: {app.nickname}"

    def refresh_texts(self):
        app = App.get_running_app()
        self.play.text = app.t("play")
        self.shop.text = app.t("shop")
        self.settings.text = app.t("settings")
        self.achievements.text = app.t("achievements")
        self.update_nickname()
        self.coins_label.text = f"{app.t('coins')}: {app.coins}"

    def on_enter(self):
        self.refresh_texts()


class SettingsScreen(BaseScreen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.layout = BoxLayout(orientation="vertical", padding=dp(14), spacing=dp(7))
        self.title = Label(text="SETTINGS", font_size="25sp", bold=True,
                           color=(0.2, 1, 0.4, 1), size_hint_y=None, height=dp(42))
        self.layout.add_widget(self.title)
        self.rows = {}
        for key in ("language", "sound", "vibration", "particles", "theme", "button_size"):
            row = BoxLayout(size_hint_y=None, height=dp(48), spacing=dp(6))
            label = Label(text=key.title(), size_hint_x=0.42, font_size="14sp")
            value = Button(text="", background_normal="", background_color=(0.15, 0.3, 0.5, 1),
                           font_size="14sp")
            value.bind(on_press=lambda btn, k=key: self.change_setting(k))
            row.add_widget(label)
            row.add_widget(value)
            self.layout.add_widget(row)
            self.rows[key] = (label, value)
        self.nick_button = self.make_button("CHANGE NICKNAME", (0.5, 0.35, 0.08, 1))
        self.nick_button.bind(on_press=self.open_nickname_popup)
        self.back = self.make_button("BACK", (0.25, 0.3, 0.4, 1))
        self.back.bind(on_press=lambda *_: setattr(self.manager, "current", "menu"))
        self.layout.add_widget(self.nick_button)
        self.layout.add_widget(self.back)
        self.add_widget(self.layout)

    def change_setting(self, key):
        app = App.get_running_app()
        choices = {"language": ["EN", "RU", "AZ"], "theme": ["Neon", "Classic", "Purple"],
                   "button_size": ["Small", "Medium", "Large"]}
        if key in choices:
            values = choices[key]
            current = app.settings.get(key, values[0])
            app.settings[key] = values[(values.index(current) + 1) % len(values)] if current in values else values[0]
        else:
            app.settings[key] = not app.settings.get(key, True)
        app.apply_settings()

    def refresh(self):
        app = App.get_running_app()
        self.title.text = app.t("settings_title")
        names = {"language": app.t("language"), "sound": app.t("sound"),
                 "vibration": app.t("vibration"), "particles": app.t("particles"),
                 "theme": app.t("theme"), "button_size": app.t("controls")}
        for key, (label, value) in self.rows.items():
            label.text = names[key]
            current = app.settings.get(key)
            if key in ("sound", "vibration", "particles"):
                shown = app.t("on") if current else app.t("off")
            elif key == "theme":
                shown = app.t("theme_" + current.lower())
            elif key == "button_size":
                shown = app.t(current.lower())
            else:
                shown = current
            value.text = str(shown)
        self.nick_button.text = app.t("change_nick")
        self.back.text = app.t("back")

    def open_nickname_popup(self, *args):
        app = App.get_running_app()
        content = BoxLayout(orientation="vertical", padding=dp(12), spacing=dp(10))
        field = TextInput(text=app.nickname, multiline=False, font_size="20sp")
        content.add_widget(field)
        buttons = BoxLayout(size_hint_y=None, height=dp(45), spacing=dp(8))
        popup = Popup(title=app.t("nickname"), content=content, size_hint=(0.85, 0.35), auto_dismiss=False)
        save = Button(text=app.t("save"))
        cancel = Button(text=app.t("cancel"))
        buttons.add_widget(save)
        buttons.add_widget(cancel)
        content.add_widget(buttons)
        save.bind(on_press=lambda *_: (app.save_nickname(field.text), popup.dismiss()))
        cancel.bind(on_press=popup.dismiss)
        popup.open()

    def on_enter(self):
        self.refresh()


class ShopScreen(BaseScreen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.layout = BoxLayout(orientation="vertical", padding=dp(14), spacing=dp(8))
        self.title = Label(text="SKIN SHOP", font_size="25sp", bold=True,
                           color=(0.2, 1, 0.4, 1), size_hint_y=None, height=dp(42))
        self.coins_label = Label(text="COINS: 0", size_hint_y=None, height=dp(30),
                                 color=(1, 0.85, 0.2, 1), font_size="17sp")
        self.items = BoxLayout(orientation="vertical", spacing=dp(8))
        self.layout.add_widget(self.title)
        self.layout.add_widget(self.coins_label)
        self.layout.add_widget(self.items)
        self.back = self.make_button("BACK", (0.25, 0.3, 0.4, 1))
        self.back.bind(on_press=lambda *_: setattr(self.manager, "current", "menu"))
        self.layout.add_widget(self.back)
        self.add_widget(self.layout)

    def refresh(self):
        app = App.get_running_app()
        self.title.text = app.t("shop_title")
        self.coins_label.text = f"{app.t('coins')}: {app.coins}"
        self.back.text = app.t("back")
        self.items.clear_widgets()
        for name, info in SKINS.items():
            row = BoxLayout(size_hint_y=None, height=dp(54), spacing=dp(6))
            label = Label(text=f"{name}  •  {info['price']} coins", font_size="14sp")
            action = Button(text="", size_hint_x=0.38, background_normal="",
                            background_color=(0.15, 0.4, 0.55, 1), font_size="13sp")
            if name == app.equipped_skin:
                action.text = app.t("equipped")
                action.disabled = True
            elif name in app.owned_skins:
                action.text = app.t("equip")
                action.bind(on_press=lambda _, n=name: self.equip(n))
            else:
                action.text = app.t("buy")
                action.bind(on_press=lambda _, n=name: self.buy(n))
            row.add_widget(label)
            row.add_widget(action)
            self.items.add_widget(row)

    def buy(self, name):
        app = App.get_running_app()
        price = SKINS[name]["price"]
        if app.coins < price:
            self.show_message(app.t("not_enough"))
            return
        app.coins -= price
        app.owned_skins.add(name)
        app.equipped_skin = name
        app.save_data()
        self.show_message(app.t("purchased"))
        self.refresh()
        app.game_screen.board.draw_game()

    def equip(self, name):
        app = App.get_running_app()
        app.equipped_skin = name
        app.save_data()
        self.refresh()
        app.game_screen.board.draw_game()

    def show_message(self, message):
        Popup(title="VAAAAAVEN SNAKE", content=Label(text=message),
              size_hint=(0.75, 0.25)).open()

    def on_enter(self):
        self.refresh()


class AchievementsScreen(BaseScreen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        main = BoxLayout(orientation="vertical", padding=dp(14), spacing=dp(8))
        self.title = Label(text="ACHIEVEMENTS", font_size="25sp",
                           color=(0.2, 1, 0.4, 1), size_hint_y=None, height=dp(42))
        main.add_widget(self.title)
        self.list_layout = BoxLayout(orientation="vertical", size_hint_y=None,
                                     spacing=dp(8), padding=dp(6))
        self.list_layout.bind(minimum_height=self.list_layout.setter("height"))
        scroll = ScrollView()
        scroll.add_widget(self.list_layout)
        main.add_widget(scroll)
        self.back = self.make_button("BACK", (0.25, 0.3, 0.4, 1))
        self.back.bind(on_press=lambda *_: setattr(self.manager, "current", "menu"))
        main.add_widget(self.back)
        self.add_widget(main)

    def on_enter(self):
        app = App.get_running_app()
        self.title.text = app.t("achievements")
        self.back.text = app.t("back")
        self.refresh()

    def refresh(self):
        self.list_layout.clear_widgets()
        app = App.get_running_app()
        for aid, (name, description) in ACHIEVEMENTS.items():
            unlocked = aid in app.unlocked
            color = (0.2, 1, 0.4, 1) if unlocked else (0.65, 0.65, 0.65, 1)
            item = BoxLayout(orientation="vertical", size_hint_y=None,
                             height=dp(76), padding=dp(6), spacing=dp(2))
            status = app.t("unlocked") if unlocked else app.t("locked")
            item.add_widget(Label(text=("🏆 " if unlocked else "🔒 ") + name,
                                  font_size="16sp", bold=True, color=color))
            item.add_widget(Label(text=description + " | " + status,
                                  font_size="12sp", color=color))
            self.list_layout.add_widget(item)


class GameScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.main = BoxLayout(orientation="vertical", padding=dp(8), spacing=dp(5))
        top = BoxLayout(size_hint_y=0.09, spacing=dp(3))
        self.player_label = Label(text="PLAYER", bold=True, font_size="12sp")
        self.score_label = Label(text="SCORE: 0", bold=True, font_size="12sp")
        self.best_label = Label(text="BEST: 0", bold=True, font_size="12sp")
        self.combo_label = Label(text="COMBO: -", bold=True, font_size="12sp",
                                 color=(1, 0.75, 0.1, 1))
        for item in (self.player_label, self.score_label, self.best_label, self.combo_label):
            top.add_widget(item)
        self.main.add_widget(top)

        self.board = GameBoard(size_hint_y=0.66)
        self.main.add_widget(self.board)
        self.message = Label(text="", size_hint_y=0.05,
                             color=(1, 0.3, 0.3, 1), bold=True)
        self.main.add_widget(self.message)

        self.controls = BoxLayout(orientation="vertical", size_hint_y=0.14, spacing=dp(4))
        self.row1 = BoxLayout(spacing=dp(5))
        self.row2 = BoxLayout(spacing=dp(5))
        self.direction_buttons = []

        def make_direction(direction):
            button = DirectionButton(direction=direction,
                                     accent=(0.1, 1, 0.35, 1))
            button.bind(on_press=lambda *_: self.board.change_direction(direction))
            self.direction_buttons.append(button)
            return button

        self.row1.add_widget(Widget())
        self.row1.add_widget(make_direction((0, 1)))
        self.row1.add_widget(Widget())
        self.row2.add_widget(make_direction((-1, 0)))
        self.row2.add_widget(make_direction((0, -1)))
        self.row2.add_widget(make_direction((1, 0)))
        self.controls.add_widget(self.row1)
        self.controls.add_widget(self.row2)
        self.main.add_widget(self.controls)

        self.bottom = BoxLayout(size_hint_y=0.10, spacing=dp(5))
        self.restart_button = NeonButton(text="RESTART", font_size="12sp",
                                          accent=(0.1, 1, 0.35, 1))
        self.restart_button.bind(on_press=self.restart_game)
        self.pause_button = NeonButton(text="PAUSE", font_size="12sp",
                                        accent=(1, 0.75, 0.1, 1))
        self.pause_button.bind(on_press=self.board.toggle_pause)
        self.menu_button = NeonButton(text="MENU", font_size="12sp",
                                      accent=(0.2, 0.65, 1, 1))
        self.menu_button.bind(on_press=self.go_menu)
        for item in (self.restart_button, self.pause_button, self.menu_button):
            self.bottom.add_widget(item)
        self.main.add_widget(self.bottom)
        self.add_widget(self.main)
        self.bind(size=self.on_screen_size)

    def on_screen_size(self, *args):
        self.update_control_size()

    def update_control_size(self):
        sizes = {"Small": (dp(42), "14sp"), "Medium": (dp(50), "18sp"),
                 "Large": (dp(60), "22sp")}
        app = App.get_running_app()
        height, font = sizes.get(app.settings.get("button_size", "Medium"), sizes["Medium"])
        self.controls.size_hint_y = None
        self.controls.height = height * 2 + dp(4)
        for button in self.direction_buttons:
            button.font_size = font

    def refresh_texts(self):
        app = App.get_running_app()
        self.restart_button.text = app.t("restart")
        self.pause_button.text = app.t("resume") if self.board.paused else app.t("pause")
        self.menu_button.text = app.t("menu")
        self.update_control_size()
        self.update_player_label()
        self.board.update_labels()

    def update_player_label(self):
        self.player_label.text = App.get_running_app().nickname

    def restart_game(self, *args):
        self.update_player_label()
        self.board.reset()

    def go_menu(self, *args):
        self.board.stop()
        self.manager.current = "menu"

    def on_enter(self):
        self.restart_game()
        self.refresh_texts()

    def on_leave(self):
        self.board.stop()


if __name__ == "__main__":
    VaaaaavaenGPTApp().run()
