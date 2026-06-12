import arcade
import arcade.gui
import random

SCREEN_WIDTH = 600
SCREEN_HEIGHT = 560

PILES_START = [3, 5, 7]

PILE_COLORS = [
    arcade.color.CORAL,
    arcade.color.MEDIUM_SEA_GREEN,
    arcade.color.CORNFLOWER_BLUE,
]

STONE_RADIUS = 14
BG_COLOR = (20, 40, 30)
PILE_X = [120, 300, 480] 

class NimView(arcade.View):

    def __init__(self, back_view=None):
        super().__init__()
        self.back_view = back_view
        self.manager = arcade.gui.UIManager()

        self.piles = list(PILES_START)
        self.selected_pile = 0
        self.player_turn = True
        self.message = "Выберите кучку и сколько камней взять."
        self.game_over = False

        self._build_ui()

    def _build_ui(self):
        self.manager.clear()

        pile_row = arcade.gui.UIBoxLayout(vertical=False, space_between=10)
        pile_row.add(arcade.gui.UILabel(text="Кучка:", width=60, height=30))
        for i in range(3):
            btn = arcade.gui.UIFlatButton(text=f"Кучка {i+1}", width=90, height=30)
            def make_pile_handler(idx):
                def handler(event):
                    self.selected_pile = idx
                    self.message = f"Выбрана кучка {idx+1}. Теперь выберите сколько взять."
                return handler
            btn.on_click = make_pile_handler(i)
            pile_row.add(btn)

        take_row = arcade.gui.UIBoxLayout(vertical=False, space_between=5)
        take_row.add(arcade.gui.UILabel(text="Взять:", width=60, height=30))
        for n in range(1, 8):
            btn = arcade.gui.UIFlatButton(text=str(n), width=44, height=30)
            def make_take_handler(count):
                def handler(event):
                    self._player_move(self.selected_pile, count)
                return handler
            btn.on_click = make_take_handler(n)
            take_row.add(btn)

        btn_back = arcade.gui.UIFlatButton(text="< Меню",    width=120, height=28)
        btn_new  = arcade.gui.UIFlatButton(text="Новая игра", width=140, height=28)
        btn_back.on_click = self._go_back
        btn_new.on_click  = self._restart

        bottom_row = arcade.gui.UIBoxLayout(vertical=False, space_between=20)
        bottom_row.add(btn_back)
        bottom_row.add(btn_new)

        layout = arcade.gui.UIBoxLayout(vertical=True, space_between=6)
        layout.add(pile_row)
        layout.add(take_row)
        layout.add(bottom_row)

        anchor = arcade.gui.UIAnchorLayout()
        anchor.add(child=layout, anchor_x="center_x", anchor_y="bottom", align_y=8)
        self.manager.add(anchor)

    def _player_move(self, pile_idx, count):
        if self.game_over or not self.player_turn:
            return
        if self.piles[pile_idx] == 0:
            self.message = "В этой кучке нет камней! Выберите другую."
            return
        if count > self.piles[pile_idx]:
            self.message = f"В кучке {pile_idx+1} только {self.piles[pile_idx]} камней!"
            return

        self.piles[pile_idx] -= count
        self.message = f"Вы взяли {count} из кучки {pile_idx+1}."

        if self._all_empty():
            self.message = "Вы взяли последний камень — вы победили!"
            self.game_over = True
            return

        self.player_turn = False
        self._computer_move()

    def _computer_move(self):
        nim_sum = self.piles[0] ^ self.piles[1] ^ self.piles[2]

        if random.random() < 0.3:
            valid_piles = [i for i in range(3) if self.piles[i] > 0]
            if valid_piles:
                i = random.choice(valid_piles)
                take = random.randint(1, self.piles[i])
                self.piles[i] -= take
                self.message = f"Компьютер задумался и взял {take} из кучки {i+1}."
        else:
            if nim_sum == 0:
                for i in range(3):
                    if self.piles[i] > 0:
                        self.piles[i] -= 1
                        self.message = f"Компьютер взял 1 из кучки {i+1}."
                        break
            else:
                for i in range(3):
                    target = self.piles[i] ^ nim_sum
                    if target < self.piles[i]:
                        take = self.piles[i] - target
                        self.piles[i] = target
                        self.message = f"Компьютер взял {take} из кучки {i+1}."
                        break

        if self._all_empty():
            self.message = "Компьютер взял последний камень — вы проиграли!"
            self.game_over = True
            return

        self.player_turn = True

    def _all_empty(self):
        return sum(self.piles) == 0

    def _restart(self, event=None):
        self.piles = list(PILES_START)
        self.selected_pile = 0
        self.player_turn = True
        self.message = "Выберите кучку и сколько камней взять."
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
            "ИГРА НИМ",
            SCREEN_WIDTH // 2, SCREEN_HEIGHT - 40,
            arcade.color.WHITE, font_size=24,
            anchor_x="center", bold=True
        )
        arcade.draw_text(
            "Берите любое кол-во камней из одной кучки. Кто возьмёт последний — выигрывает.",
            SCREEN_WIDTH // 2, SCREEN_HEIGHT - 65,
            arcade.color.LIGHT_GRAY, font_size=12,
            anchor_x="center"
        )

        self._draw_piles()

        arcade.draw_text(
            f"Выбрана: кучка {self.selected_pile + 1}",
            SCREEN_WIDTH // 2, 160,
            arcade.color.YELLOW, font_size=14,
            anchor_x="center"
        )

        msg_color = arcade.color.RED if self.game_over else arcade.color.WHITE
        arcade.draw_text(
            self.message,
            SCREEN_WIDTH // 2, 135,
            msg_color, font_size=12,
            anchor_x="center"
        )

        self.manager.draw()

    def _draw_piles(self):
        step = STONE_RADIUS * 2 + 4   
        top_y = SCREEN_HEIGHT - 120 

        for pile_idx, x_center in enumerate(PILE_X):
            count = self.piles[pile_idx]
            color = PILE_COLORS[pile_idx]

            label_color = arcade.color.YELLOW if pile_idx == self.selected_pile else arcade.color.LIGHT_GRAY
            
            arcade.draw_text(
                f"Кучка {pile_idx + 1}\n({count} шт.)",
                x_center, top_y + STONE_RADIUS + 8,
                label_color, font_size=11,
                anchor_x="center", align="center", multiline=True, bold=True, width=100
            )

            for i in range(count):
                y = top_y - i * step - 20 
                arcade.draw_circle_filled(x_center, y, STONE_RADIUS, color)
                arcade.draw_circle_outline(x_center, y, STONE_RADIUS, arcade.color.WHITE, 1)

    def on_hide_view(self):
        self.manager.disable()