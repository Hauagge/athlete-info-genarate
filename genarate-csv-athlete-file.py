import pandas as pd
import random

# Dados de exemplo para faixas, academias e nomes
belts = ['Branca','Cinza', 'Amarela' ,'Laranja','Verde','Azul', 'Roxa', 'Marrom', 'Preta']
children_belts = ['Branca', 'Cinza', 'Amarela', 'Laranja', 'Verde', 'Azul']
academies = ['Gracie Barra', 'Checkmat', 'Alliance', 'Nova União', 'GFTeam']
first_names = ['João', 'Maria', 'Carlos', 'Ana', 'Pedro', 'Fernanda', 'Bruno', 'Juliana', 'Rafael', 'Camila', 'Viviane', 'Lucas', 'Isabela', 'Gabriel', 'Larissa', 'Eduardo', 'Patrícia', 'Thiago', 'Mariana', 'Roberto']
last_names = ['Silva', 'Souza', 'Oliveira', 'Pereira', 'Lima', 'Ferreira', 'Almeida', 'Gomes', 'Ribeiro', 'Costa', 'Martins', 'Rocha', 'Barbosa', 'Cardoso', 'Mendes', 'Pinto', 'Teixeira', 'Castro', 'Nogueira', 'Santos']

# Função para gerar atletas
def generate_athletes(num=200):
    athletes = []
    for _ in range(num):
        name = f"{random.choice(first_names)} {random.choice(last_names)}"
        age = random.randint(6, 16)  # idade entre 7 e 45 anos

        if age < 10:
            # Se for criança, escolher apenas faixas infantis
            weight = random.randint(16, 40)
        if age < 15:
            # Se for criança, escolher apenas faixas infantis
            belt = random.choice(children_belts)
            weight = random.randint(16, 40)

        else:
            # Se for adulto, escolher de todas as faixas
            belt = random.choice(belts)
            weight = round(random.uniform(20, 40.0), 2)  # peso entre 50kg e 120kg
        academy = random.choice(academies)
        athletes.append({
            'nome': name,
            'faixa': belt,
            'peso': weight,
            'academia': academy,
            'idade': age
        })
    return athletes

# Gerar os atletas
athletes_data = generate_athletes(200)

# Criar DataFrame
df = pd.DataFrame(athletes_data)

# Salvar como CSV
file_path = './athletes_sample.csv'
df.to_csv(file_path, index=False)

file_path
