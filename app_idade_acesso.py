# -*- coding: utf-8 -*-

import kivy
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.core.window import Window
from kivy.utils import get_color_from_hex

# Define a versão mínima do Kivy
kivy.require('2.1.0')

# Define a cor de fundo da janela para um tom claro
Window.clearcolor = get_color_from_hex('#F0F4C3')

# Define a classe principal do aplicativo, que herda de App
class IdadeAcessoApp(App):

    # Método para construir a interface do aplicativo
    def build(self):
        # Cria um layout principal vertical com espaçamento e padding
        main_layout = BoxLayout(orientation='vertical', spacing=15, padding=30)
        
        # Define a cor de fundo do layout
        main_layout.canvas.before.add(
            kivy.graphics.Color(0.95, 0.95, 0.95, 1)
        )
        main_layout.canvas.before.add(
            kivy.graphics.Rectangle(pos=main_layout.pos, size=main_layout.size)
        )

        # Rótulo de instrução com texto e fonte personalizada
        self.instruction_label = Label(
            text='Insira seu nome e idade para verificar o acesso',
            font_size='22sp',
            color=get_color_from_hex('#558B2F'),
            size_hint_y=None,
            height=40
        )

        # Campo para inserir o nome do usuário
        self.name_input = TextInput(
            hint_text='Digite seu nome',
            multiline=False,
            font_size='18sp',
            size_hint_y=None,
            height=40,
            padding=[10, 10, 10, 10]
        )
        
        # Campo para inserir a idade do usuário. Apenas números são permitidos.
        self.age_input = TextInput(
            hint_text='Digite sua idade',
            multiline=False,
            input_filter='int',
            font_size='18sp',
            size_hint_y=None,
            height=40,
            padding=[10, 10, 10, 10]
        )

        # Botão para enviar os dados
        self.send_button = Button(
            text='Enviar',
            font_size='20sp',
            background_normal='',
            background_color=get_color_from_hex('#8BC34A'),
            size_hint_y=None,
            height=50,
        )
        # Associa a ação do botão ao método 'on_press_button'
        self.send_button.bind(on_press=self.on_press_button)

        # Rótulo para exibir a mensagem personalizada
        self.result_label = Label(
            text='',
            font_size='20sp',
            color=get_color_from_hex('#558B2F'),
            bold=True,
            halign='center',
            valign='middle'
        )
        
        # Adiciona todos os widgets ao layout principal
        main_layout.add_widget(self.instruction_label)
        main_layout.add_widget(self.name_input)
        main_layout.add_widget(self.age_input)
        main_layout.add_widget(self.send_button)
        main_layout.add_widget(self.result_label)
        
        return main_layout

    # Método para manipular o evento de clique do botão
    def on_press_button(self, instance):
        # Obtém o nome e a idade digitados pelo usuário
        name = self.name_input.text.strip()
        age_text = self.age_input.text.strip()
        
        # Limpa o rótulo de resultado para a nova verificação
        self.result_label.text = ''

        # Verifica se o nome ou a idade estão em branco
        if not name or not age_text:
            self.result_label.text = "Por favor, preencha todos os campos."
            self.result_label.color = get_color_from_hex('#D32F2F')  # Cor de erro
            return

        try:
            # Tenta converter a idade para um número inteiro
            age = int(age_text)

            # Implementa a lógica condicional para a mensagem
            if age >= 60:
                self.result_label.text = f"Olá, {name}! Você é idoso e merece muito respeito ❤."
                self.result_label.color = get_color_from_hex('#FFC107') # Cor amarela para destaque
            elif age >= 18:
                self.result_label.text = f"Olá, {name}! Você é maior de idade."
                self.result_label.color = get_color_from_hex('#388E3C') # Cor verde de sucesso
            else:
                self.result_label.text = f"Olá, {name}! Você é menor de idade."
                self.result_label.color = get_color_from_hex('#D32F2F') # Cor vermelha de aviso

        except ValueError:
            # Se a conversão falhar (idade não é um número), exibe uma mensagem de erro
            self.result_label.text = "Por favor, insira uma idade válida (apenas números)."
            self.result_label.color = get_color_from_hex('#D32F2F') # Cor de erro

# Executa o aplicativo
if __name__ == '__main__':
    IdadeAcessoApp().run()
