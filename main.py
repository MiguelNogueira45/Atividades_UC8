# main.py
import kivy

# Importa a classe App, que é a base para qualquer aplicação Kivy
from kivy.app import App

# Importa a classe Label, que é um widget para exibir texto
from kivy.uix.label import Label

# Define a classe principal da sua aplicação.
# O nome da classe deve terminar com "App"
class HelloWorldApp(App):

    # O método 'build' é o ponto de entrada da sua aplicação.
    # Ele retorna o widget raiz, que será exibido na tela.
    def build(self):
        # Aqui, criamos um Label com o texto "Hello, World!"
        return Label(text='Hello, World!')

# Garante que a aplicação só rode se o arquivo for executado diretamente
if __name__ == '__main__':
    HelloWorldApp().run()