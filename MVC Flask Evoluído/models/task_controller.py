from flask import render_template, request, redirect, url_for
from models import db
from models.task import Task
from models.user import User

class TaskController:

    @staticmethod
    def list_tasks():
        # Buscar todas as tarefas do banco de dados
        tasks = Task.query.all()
        return render_template("tasks.html", tasks=tasks)

    @staticmethod
    def create_task():
        if request.method == "POST":
            # Capturar dados do formulário
            title = request.form.get("title")
            description = request.form.get("description")
            user_id = request.form.get("user_id")

            # Criar novo objeto Task
            new_task = Task(title=title, description=description, user_id=user_id, status="Pendente")

            # Salvar no banco
            db.session.add(new_task)
            db.session.commit()

            return redirect(url_for("list_tasks"))

        # Buscar todos os usuários para exibir no <select>
        users = User.query.all()
        return render_template("create_task.html", users=users)
    
    @staticmethod
    def update_task_status(task_id):
        # Buscar a tarefa pelo id
        task = Task.query.get(task_id)
        
        if task:
            # Alternar status
            if task.status == "Pendente":
                task.status = "Concluído"
            else:
                task.status = "Pendente"
            
            db.session.commit()

        return redirect(url_for("list_tasks"))

    @staticmethod
    def delete_task(task_id):
        # Buscar a tarefa pelo id
        task = Task.query.get(task_id)

        if task:
            db.session.delete(task)
            db.session.commit()
    
        return redirect(url_for("list_tasks"))
