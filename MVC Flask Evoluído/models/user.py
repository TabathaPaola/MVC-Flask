from models import db  # Importa a instância do banco de dados

# Cada classe que herda de db.Model se torna uma tabela no banco de dados.
class User(db.Model):
    # Define o nome da tabela no banco de dados como "users"
    __tablename__ = 'users'

    # Colunas da tabela
    id = db.Column(db.Integer, primary_key=True)  # Corrigido: primary_key com "p" minúsculo
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)

    # TODO: Definir o relacionamento 1:N entre Usuário e Tarefa (User -> Task)
    # tarefas = db.relationship('Task', backref='user', lazy=True)

    def __repr__(self):
        return f"<User {self.name}>"
