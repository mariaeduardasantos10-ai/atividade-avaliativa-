# Desafio 
#Crie uma Calcuradora De etegibilidade para um benefício social, como o Auxilio Jovem Aprendiz

#O programa deve:
 #Coletar dados de usuario
#Verificar os criterios exigidos
#Informar se a pessoa pode ou não receber o beneficio

# Solicitando as informações do usuário
nome = input("Digite o seu nome: ")

# Convertendo a idade para número inteiro
idade = int(input("Digite a sua idade: "))

# Guardando a cidade (convertendo para minúsculas para facilitar a comparação)
cidade = input("Digite a sua cidade: ")

# Convertendo a renda para número decimal (float)
renda_mensal = float(input("Digite a sua renda mensal (R$): "))

print("\nEscolha o seu status:")
print("1 - Trabalhador")
print("2 - Estudante")
print("3 - Ambos (Trabalhador e Estudante)")
opcao = input("Digite o número correspondente ao seu status: ")

# Definindo o status com base na opção escolhida
if opcao == "1":
    status = "Trabalhador"
elif opcao == "2":
    status = "Estudante"
elif opcao == "3":
    status = "Ambos (Trabalhador e Estudante)"
else:
    status = "Não informado"

# --- VALIDAÇÃO DAS CONDIÇÕES DA IMAGEM ---

# 1. Condição de Idade: Ter entre 14 e 24 anos
validar_idade = 14 <= idade <= 24

# 2. Condição de Cidade: São Paulo, Campinas, Salvador ou Recife
cidades_permitidas = ["são paulo", "sao paulo", "campinas", "salvador", "recife"]
validar_cidade = cidade in cidades_permitidas

# 3. Condição de Renda: Ter renda mensal de até R$ 2.000,00
validar_renda = renda_mensal <= 2000.00

# 4. Condição de Status: Ser estudante ou ambos (não pode ser apenas trabalhador)
validar_status = (status == "Estudante" or status == "Ambos (Trabalhador e Estudante)")

# O utilizador só é elegível se passar em TODAS as condições ao mesmo tempo (operador AND)
if validar_idade and validar_cidade and validar_renda and validar_status:
    resultado_elegibilidade = "ELEGÍVEL"
else:
    resultado_elegibilidade = "NÃO ELEGÍVEL"


# --- EXIBIÇÃO DO RELATÓRIO FINAL ---
print("\n" + "="*40)
print("          PERFIL E RESULTADO")
print("="*40)
print(f"Nome: {nome}")
print(f"Idade: {idade} anos")
print(f"Cidade: {cidade.title()}")  # .title() coloca a primeira letra em maiúscula
print(f"Renda Mensal: R$ {renda_mensal:.2f}")
print(f"Status Ocupacional: {status}")
print("-"*40)
print(f"STATUS DE ELEGIBILIDADE: {resultado_elegibilidade}")
print("="*40)
