import arcade
import arcade.gui
import random

SCREEN_WIDTH = 600
SCREEN_HEIGHT = 560

STONES_DEFAULT = 21
STONES_MIN = 10
STONES_MAX = 30
MAX_TAKE = 3

BG_COLOR = (30, 30, 60)
STONE_COLOR = arcade.color.GOLDENROD
STONE_RADIUS = 18

class BasheView(arcade.View):

    def __init__(self, back_view=None, stones_total=STONES_DEFAULT):
        super().__init__()
        self.back_view = back_view
        self.stones_total = stones_total
        self.manager = arcade.gui.UIManager()

        self.stones = self.stones_total
        self.player_turn = True
        self.message = "Ваш ход! Выберите сколько камней взять (1–3)."
        self.game_over = False
        self._build_ui()

    def _build_ui(self):
        self.manager.clear()

        btn_row = arcade.gui.UIBoxLayout(vertical=False, space_between=15)
        for i in range(1, MAX_TAKE + 1):
            btn = arcade.gui.UIFlatButton(text=str(i), width=70, height=50)
            def make_handler(n):
                def handler(event):
                    self._player_move(n)
                return handler
            btn.on_click = make_handler(i)
            btn_row.add(btn)

        btn_back = arcade.gui.UIFlatButton(text="< Меню", width=120, height=30)
        btn_back.on_click = self._go_back

        btn_new = arcade.gui.UIFlatButton(text="Новая игра", width=140, height=30)
        btn_new.on_click = self._restart

        bottom_row = arcade.gui.UIBoxLayout(vertical=False, space_between=20)
        bottom_row.add(btn_back)
        bottom_row.add(btn_new)

        btn_minus = arcade.gui.UIFlatButton(text="-", width=36, height=30)
        btn_minus.on_click = self._stones_minus
        self.lbl_count = arcade.gui.UILabel(text=str(self.stones_total), width=50, height=30)
        btn_plus = arcade.gui.UIFlatButton(text="+", width=36, height=30)
        btn_plus.on_click = self._stones_plus

        stones_row = arcade.gui.UIBoxLayout(vertical=False, space_between=8)
        stones_row.add(arcade.gui.UILabel(text="Камней:", width=80, height=30))
        stones_row.add(btn_minus)
        stones_row.add(self.lbl_count)
        stones_row.add(btn_plus)

        layout = arcade.gui.UIBoxLayout(vertical=True, space_between=12)
        layout.add(btn_row)
        layout.add(stones_row)
        layout.add(bottom_row)

        anchor = arcade.gui.UIAnchorLayout()
        anchor.add(
            child=layout,
            anchor_x="center_x",
            anchor_y="bottom",
            align_y=15
        )
        self.manager.add(anchor)

    def _stones_minus(self, event=None):
        if self.stones_total > STONES_MIN:
            self.stones_total -= 1
            self._apply_new_total()

    def _stones_plus(self, event=None):
        if self.stones_total < STONES_MAX:
            self.stones_total += 1
            self._apply_new_total()

    def _apply_new_total(self):
        self.lbl_count.text = str(self.stones_total)
        self.stones = self.stones_total
        self.player_turn = True
        self.game_over = False
        self.message = "Ваш ход! Выберите сколько камней взять (1–3)."

    def _player_move(self, count):
        if self.game_over or not self.player_turn:
            return
        if count > self.stones:
            self.message = f"Нельзя взять больше, чем осталось ({self.stones})!"
            return

        self.stones -= count
        self.message = f"Вы взяли {count}. Осталось: {self.stones}."

        if self.stones == 0:
            self.message = "Вы взяли последний камень — вы победили!"
            self.game_over = True
            return

        self.player_turn = False
        self._computer_move()

    def _computer_move(self):
        mod = self.stones % (MAX_TAKE + 1)
        
        if random.random() < 0.3:
            take = random.randint(1, min(MAX_TAKE, self.stones))
        elif mod == 0:
            take = 1  
        else:
            take = mod  

        take = min(take, self.stones)
        self.stones -= take
        self.message = f"Компьютер взял {take}. Осталось: {self.stones}."

        if self.stones == 0:
            self.message = "Компьютер взял последний камень — вы проиграли!"
            self.game_over = True
            return

        self.player_turn = True

    def _restart(self, event=None):
        self.stones = self.stones_total
        self.player_turn = True
        self.message = "Ваш ход! Выберите сколько камней взять (1–3)."
        self.game_over = False

    def _go_back(self, event=None):
        if self.back_view:
            self.window.show_view(self.back_view())

    def on_show_view(self):
        self.manager.enable()
        self.window.set_size(SCREEN_WIDTH, SCREEN_HEIGHT)
        arcade.set_background_color(BG_COLOR)

    def on_draw(self):
        self.clear()

        arcade.draw_text(
            "ИГРА БАШЕ",
            SCREEN_WIDTH // 2, SCREEN_HEIGHT - 40,
            arcade.color.WHITE, font_size=26,
            anchor_x="center", bold=True
        )

        arcade.draw_text(
            f"Берите от 1 до {MAX_TAKE} камней. Кто возьмёт последний — выигрывает.",
            SCREEN_WIDTH // 2, SCREEN_HEIGHT - 70,
            arcade.color.LIGHT_GRAY, font_size=13,
            anchor_x="center"
        )

        self._draw_stones()

        arcade.draw_text(
            f"Камней на столе: {self.stones}",
            SCREEN_WIDTH // 2, 215,
            arcade.color.YELLOW, font_size=18,
            anchor_x="center"
        )

        color = arcade.color.RED if self.game_over else arcade.color.WHITE
        arcade.draw_text(
            self.message,
            SCREEN_WIDTH // 2, 185,
            color, font_size=14,
            anchor_x="center"
        )

        self.manager.draw()

    def _draw_stones(self):
        per_row = 7
        start_x = SCREEN_WIDTH // 2 - (per_row - 1) * (STONE_RADIUS * 2 + 5) // 2
        start_y = SCREEN_HEIGHT - 120
        for i in range(self.stones):
            col = i % per_row
            row = i // per_row
            x = start_x + col * (STONE_RADIUS * 2 + 5)
            y = start_y - row * (STONE_RADIUS * 2 + 5)
            arcade.draw_circle_filled(x, y, STONE_RADIUS, STONE_COLOR)
            arcade.draw_circle_outline(x, y, STONE_RADIUS, arcade.color.DARK_GOLDENROD, 2)

    def on_hide_view(self):
        self.manager.disable()