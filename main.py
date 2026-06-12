import arcade
import arcade.gui

SCREEN_WIDTH = 600
SCREEN_HEIGHT = 560
SCREEN_TITLE = "Игры: Баше и Ним"

class MenuView(arcade.View):

    def __init__(self):
        super().__init__()
        self.manager = arcade.gui.UIManager()

        btn_bashe = arcade.gui.UIFlatButton(text="Играть в Баше", width=200)
        btn_bashe.on_click = self.start_bashe

        btn_nim = arcade.gui.UIFlatButton(text="Играть в Ним", width=200)
        btn_nim.on_click = self.start_nim

        btn_exit = arcade.gui.UIFlatButton(text="Выход", width=200)
        btn_exit.on_click = self.exit_game

        box = arcade.gui.UIBoxLayout(vertical=True, space_between=20)
        box.add(btn_bashe)
        box.add(btn_nim)
        box.add(btn_exit)

        anchor = arcade.gui.UIAnchorLayout()
        anchor.add(child=box, anchor_x="center_x", anchor_y="center_y")
        self.manager.add(anchor)

    def on_show_view(self):
        self.manager.enable()
        self.window.set_size(SCREEN_WIDTH, SCREEN_HEIGHT)
        arcade.set_background_color(arcade.color.DARK_BLUE_GRAY)

    def on_draw(self):
        self.clear()
        arcade.draw_text(
            "Добро пожаловать!",
            SCREEN_WIDTH // 2, SCREEN_HEIGHT - 80,
            arcade.color.WHITE, font_size=28,
            anchor_x="center"
        )
        arcade.draw_text(
            "Выберите игру:",
            SCREEN_WIDTH // 2, SCREEN_HEIGHT - 130,
            arcade.color.LIGHT_GRAY, font_size=18,
            anchor_x="center"
        )
        self.manager.draw()

    def start_bashe(self, event):
        from bashe import BasheView
        view = BasheView(back_view=MenuView)
        self.window.show_view(view)

    def start_nim(self, event):
        from nim import NimView
        view = NimView(back_view=MenuView)
        self.window.show_view(view)

    def exit_game(self, event):
        arcade.exit()

    def on_hide_view(self):
        self.manager.disable()

def main():
    window = arcade.Window(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)
    menu = MenuView()
    window.show_view(menu)
    arcade.run()

if __name__ == "__main__":
    main()