from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button

class AdventureGame(App):
    def build(self):
        self.layout = BoxLayout(
            orientation="vertical",
            padding=20,
            spacing=15
        )
        self.story = Label(
            text="Welcome to my adventure!\nYou are in a dark room.",
            font_size=22
        )
        self.layout.add_widget(self.story)
        self.show_start()
        return self.layout

    def clear_buttons(self):
        for item in self.layout.children[:]:
            if isinstance(item, Button):
                self.layout.remove_widget(item)

    def add_button(self, text, action):
        btn = Button(text=text, font_size=20, size_hint_y=0.3)
        btn.bind(on_press=lambda x: action())
        self.layout.add_widget(btn)

    def show_start(self):
        self.add_button("1 - Turn on flashlight", self.flashlight)
        self.add_button("2 - Open the window", self.window)

    def flashlight(self):
        self.clear_buttons()
        self.story.text = "You found a secret door!"
        self.add_button("1 - Open the door", self.treasure)
        self.add_button("2 - Go back", self.back)

    def treasure(self):
        self.clear_buttons()
        self.story.text = "You found a treasure!\nCongratulations!"
        self.add_button("Play again", self.restart)

    def back(self):
        self.clear_buttons()
        self.story.text = "You went back to the dark room."
        self.show_start()

    def window(self):
        self.clear_buttons()
        self.story.text = "Fresh air entered the room!\nThe end!"
        self.add_button("Play again", self.restart)

    def restart(self):
        self.clear_buttons()
        self.story.text = "Welcome to my adventure!\nYou are in a dark room."
        self.show_start()

AdventureGame().run()
