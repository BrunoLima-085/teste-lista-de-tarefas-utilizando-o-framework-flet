import flet as ft

def main(page: ft.Page):
    page.title = "Lista de Tarefas 📝"
    page.vertical_alignment = ft.MainAxisAlignment.START

    lista_tarefas = ft.ListView(expand=True, spacing=10)

    campo_tarefa = ft.TextField(label="Digite uma tarefa", width=300)

    def adicionar_tarefa(e):
        if campo_tarefa.value.strip():  
            nova_tarefa = ft.Text(campo_tarefa.value)
            lista_tarefas.controls.append(nova_tarefa)
            campo_tarefa.value = ""  
            page.update()

    botao_adicionar = ft.ElevatedButton("Adicionar", on_click=adicionar_tarefa)

    page.add(
        ft.Row([campo_tarefa, botao_adicionar]),
        lista_tarefas
    )

ft.app(target=main)
