from git import Repo

# Coloque aqui o caminho do seu repositório local
repo_path = '/home/will/projects/treino_py'
repo = Repo(repo_path)

print("Últimos 5 commits:")
for commit in list(repo.iter_commits('main', max_count=5)):
    print(f"Commit: {commit.hexsha}")
    print(f"Autor: {commit.author.name} - {commit.author.email}")
    print(f"Data: {commit.committed_datetime}")
    print(f"Mensagem: {commit.message.strip()}")
    print("-" * 40)
