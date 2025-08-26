# coding=utf-8
# -*- coding: utf-8 -*-

# Importa as classes necessárias do Kivy para construir a interface.
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.core.window import Window

# Define a cor de fundo da janela para um cinza claro.
# Isso melhora a visibilidade do aplicativo.
Window.clearcolor = (66, 135, 245)

class WelcomeApp(App):
    """
    Classe principal do aplicativo, que herda de kivy.app.App.
    Ela constrói a interface e gerencia a lógica da aplicação.
    """
    def build(self):
        """
        Este método é chamado para construir a interface do usuário.
        Ele retorna o widget raiz do aplicativo.
        """
        # Cria o layout principal, que é um BoxLayout com orientação vertical.
        # Ele irá empilhar os widgets um sobre o outro.
        self.root_layout = BoxLayout(orientation='vertical', spacing=10, padding=[30, 50, 30, 50])

        # Adiciona o título fixo no topo da tela, como solicitado no desafio extra.
        self.title_label = Label(
            text="App de Boas-Vindas",
            font_size='24sp',
            bold=True,
            color=(0.1, 0.1, 0.1, 1),
            size_hint_y=None,
            height=40
        )
        self.root_layout.add_widget(self.title_label)

        # Adiciona um campo de texto (TextInput) para o usuário digitar seu nome.
        self.name_input = TextInput(
            hint_text="Digite seu nome aqui",
            multiline=False, # Impede que o usuário digite em múltiplas linhas.
            font_size='18sp',
            padding_y=15, # Adiciona um padding vertical para melhor visualização.
            size_hint_y=None,
            height=50,
        )
        self.root_layout.add_widget(self.name_input)

        # Cria o botão "Enviar".
        self.send_button = Button(
            text="Enviar",
            font_size='18sp',
            bold=True,
            background_color=(0.2, 0.6, 0.86, 1), # Azul claro
            color=(1, 1, 1, 1), # Cor do texto branca
            size_hint_y=None,
            height=50,
            # Estilo para bordas arredondadas (comportamento nativo em certas plataformas).
            # Para um estilo mais robusto em todas as plataformas, poderia ser usado um kvlang.
            background_normal='',
        )
        # Associa o método 'on_press' do botão a uma função que será chamada quando ele for clicado.
        self.send_button.bind(on_press=self.update_message)
        self.root_layout.add_widget(self.send_button)

        # Adiciona o rótulo (Label) que exibirá a mensagem de boas-vindas ou de erro.
        # Ele tem um texto inicial vazio.
        self.message_label = Label(
            text="",
            font_size='22sp',
            halign='center', # Centraliza o texto horizontalmente.
            valign='middle', # Centraliza o texto verticalmente.
            color=(0.1, 0.1, 0.1, 1)
        )
        self.root_layout.add_widget(self.message_label)

        # Retorna o layout principal para que o Kivy o exiba.
  
        return self.root_layout

    def update_message(self, instance):
        """
        Esta função é chamada quando o botão "Enviar" é pressionado.
        Ela verifica o campo de texto e atualiza o rótulo da mensagem.
        """
        name = self.name_input.text.strip() # Pega o texto do input e remove espaços em branco.

        if name:
            # Se o nome não estiver vazio, exibe a mensagem de boas-vindas.
            self.message_label.text = f"Bem-vindo(a), {name}!"
            # Limpa o campo de texto após a mensagem ser exibida.
            self.name_input.text = ""
        else:
            # Se o campo de texto estiver vazio, exibe a mensagem de erro.
            self.message_label.text = "Por favor, digite seu nome."

# Ponto de entrada do aplicativo.
if __name__ == '__main__':
    WelcomeApp().run()
