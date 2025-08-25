from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
import random

filmes = [
    ("Aves de Rapina", 2020),
    ("Invocação do mal", 2013),
    ("A mulher no jardim", 2025),
    ("Mortal Kombat", 2021)
]

class SugestaoFilmeApp(App):
    def build(self):
        self.layout = BoxLayout(orientation='vertical', padding=20, spacing=10)

        self.label_titulo = Label(text="Sugestão de Filme", font_size=32, bold=True)
        self.layout.add_widget(self.label_titulo)

        self.input_nome = TextInput(hint_text="Digite seu nome", multiline=False, font_size=20)
        self.layout.add_widget(self.input_nome)

        self.botao_sugerir = Button(text="Sugerir Filme", font_size=20, background_color=(0.2, 0.6, 0.8, 1))
        self.botao_sugerir.bind(on_press=self.sugerir_filme)
        self.layout.add_widget(self.botao_sugerir)

        self.label_resultado = Label(text="", font_size=20)
        self.layout.add_widget(self.label_resultado)

        return self.layout

    def sugerir_filme(self, instance):
        nome = self.input_nome.text.strip()
        if not nome:
            self.label_resultado.text = "Por favor, digite seu nome."
        else:
            filme, ano = random.choice(filmes)
            self.label_resultado.text = f"Olá, {nome}! Sua sugestão de filme é: {filme} ({ano}). 🍿"

if __name__ == "__main__":
    SugestaoFilmeApp().run()
