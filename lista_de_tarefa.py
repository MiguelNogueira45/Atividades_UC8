from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.label import Label
from kivy.metrics import dp
from kivy.utils import get_color_from_hex

class TodoApp(App):
    """
    Esta classe representa a aplicação Kivy.
    Ela herda de App e contém a lógica principal.
    """

    def build(self):
        """
        Este método constrói a interface do usuário do aplicativo.
        Ele é chamado automaticamente pelo Kivy ao iniciar a aplicação.
        """
        # Criamos uma lista para armazenar as tarefas. Isso é como o "cérebro" da sua lista.
        self.tasks = []
           
        # O BoxLayout organiza os widgets em uma linha ou coluna.
        # Definimos 'vertical' para que os componentes sejam empilhados.
        main_layout = BoxLayout(orientation='vertical', padding=dp(10), spacing=dp(10))

        # --- Desafio Extra: Adicionando um título ---
        title_label = Label(
            text="Minha Lista de Tarefas",
            size_hint_y=None,  # Não expande na vertical
            height=dp(50),      # Altura fixa
            font_size='24sp',
            color=get_color_from_hex('#333333'),
            # Centralizamos o texto para um bom alinhamento
            halign='center',
            valign='middle'
        )
        main_layout.add_widget(title_label)

        # O TextInput é onde o usuário vai digitar a tarefa.
        self.task_input = TextInput(
            hint_text="Digite uma nova tarefa...",
            size_hint_y=None,
            height=dp(48),
            font_size='18sp',
            multiline=False, # Impede múltiplas linhas
            padding=dp(10)
        )
        main_layout.add_widget(self.task_input)

        # O botão "Adicionar" para acionar a ação de adicionar uma tarefa.
        # Conectamos o botão à função que você precisa implementar.
        add_button = Button(
            text="Adicionar",
            size_hint_y=None,
            height=dp(48),
            font_size='18sp',
            # --- Desafio Extra: Estilo de botão ---
            background_normal='',
            background_color=get_color_from_hex('#4CAF50'), # Cor verde para o botão
            color=get_color_from_hex('#FFFFFF')
        )
        add_button.bind(on_press=self.add_task)
        main_layout.add_widget(add_button)

        # O Label é a área para exibir as tarefas.
        # Usamos uma referência para poder atualizar o texto depois.
        self.tasks_label = Label(
            text="",
            text_size=(main_layout.width, None), # Permite que o texto se quebre
            halign='left', # Alinhamos o texto para a esquerda
            valign='top'
        )
        main_layout.add_widget(self.tasks_label)

        # Retornamos o layout principal que o Kivy irá exibir na tela.
        return main_layout

    def add_task(self, instance):
        """
        Função chamada quando o botão 'Adicionar' é pressionado.
        --- AQUI VOCÊ DEVE IMPLEMENTAR A LÓGICA DO SEU APP! ---
        1. Pegue o texto do self.task_input.text.
        2. Verifique se o texto não está vazio.
        3. Se não estiver vazio, adicione-o à sua lista self.tasks.
        4. Chame uma função para atualizar o texto do self.tasks_label.
        5. Se estiver vazio, atualize o self.tasks_label com a mensagem de erro.
        6. Limpe o texto do self.task_input para a próxima entrada.
        """
        task = self.task_input.text.strip()
        if task:
            # Adicione a tarefa à lista.
            self.tasks.append(task)
            # Limpe o campo de entrada após adicionar.
            self.task_input.text = ''
            # Agora, atualize o Label que exibe as tarefas.
            self.update_task_display()
        else:
            # Exiba uma mensagem de erro se a entrada estiver vazia.
            self.tasks_label.text = "Insira uma tarefa válida."
            self.tasks_label.color = get_color_from_hex('#FF0000') # Cor vermelha para o erro

    def update_task_display(self):
        """
        Esta função atualiza o Label com todas as tarefas da lista.
        """
        # Formate a lista de tarefas para exibição.
        # Por exemplo, "1. Tarefa A\n2. Tarefa B"
        display_text = ""
        for i, task in enumerate(self.tasks, 1):
            display_text += f"{i}. {task}\n"

        self.tasks_label.text = display_text
        self.tasks_label.color = get_color_from_hex('#000000') # Cor preta para o texto normal

    # --- Desafio Extra: Adicionando o botão de limpar lista ---
    # Adicione uma nova função aqui para lidar com o clique do botão "Limpar lista".
    # Esta função deve limpar a lista self.tasks e o texto do self.tasks_label.

# Isso inicia o aplicativo.
if __name__ == '__main__':
   TodoApp().run()