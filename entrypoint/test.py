from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker

# ==========================================
# 1. CONFIGURAÇÃO DO BANCO DE DADOS
# ==========================================
# Usando o seu banco local SQLite
DATABASE_URL = "sqlite:///./prod.db"

# O echo=True faz o SQLAlchemy imprimir o SQL gerado no console (ótimo para debug)
engine = create_engine(DATABASE_URL, echo=False)

Base = declarative_base()

# ==========================================
# 2. DEFINIÇÃO DA TABELA (MODELO)
# ==========================================
class Usuario(Base):
    __tablename__ = 'usuarios'

    id = Column(Integer, primary_key=True, autoincrement=True)
    nome = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)

# Este comando cria a tabela no banco de dados caso ela não exista
Base.metadata.create_all(engine)

# ==========================================
# 3. SALVANDO DADOS NO BANCO
# ==========================================
# Cria uma "fábrica" de sessões e inicia uma nova sessão
SessionLocal = sessionmaker(bind=engine)
sessao = SessionLocal()

try:
    # Cria uma instância do novo usuário
    novo_usuario = Usuario(nome="Eduardo", email="eduardo@email.com")
    
    # Adiciona o usuário na sessão
    sessao.add(novo_usuario)
    
    # Confirma (salva) a transação no banco de dados
    sessao.commit()
    print("\n✅ Usuário salvo com sucesso no banco de dados!")

except Exception as e:
    # Se der erro, desfaz qualquer alteração que ficou pendente
    sessao.rollback()
    print(f"\n❌ Erro ao salvar: {e}")

finally:
    # Sempre feche a sessão no final para liberar recursos
    sessao.close()