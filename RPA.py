from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from tabulate import tabulate
from faker import Faker
import time
import os

faker = Faker('pt_BR')
dados_gerados = []

opcoes = Options()
opcoes.add_argument('--headless')

site = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=opcoes)
site.get('https://docs.google.com/forms...')

time.sleep(5)

def preencher_formulario():

    nome = site.find_element(By.XPATH, '//*[@id="mG61Hd"]/div[2]/div/div[2]/div[1]/div/div/div[2]/div/div[1]/div/div[1]/input')
    nome_gerado = (faker.name())
    nome.send_keys(nome_gerado)

    time.sleep(2)

    numero = site.find_element(By.XPATH, '//*[@id="mG61Hd"]/div[2]/div/div[2]/div[2]/div/div/div[2]/div/div[1]/div/div[1]/input')
    numero_gerado = (faker.phone_number())
    numero.send_keys(numero_gerado)

    time.sleep(2)

    email = site.find_element(By.XPATH, '//*[@id="mG61Hd"]/div[2]/div/div[2]/div[3]/div/div/div[2]/div/div[1]/div[2]/textarea')
    email_gerado = (faker.email())
    email.send_keys(email_gerado)

    time.sleep(2)

    dados_gerados.append({

        'Nome' : nome_gerado,
        'Email' : email_gerado,
        'Número' : numero_gerado
    })

    clicar = site.find_element(By.XPATH, '//*[@id="mG61Hd"]/div[2]/div/div[3]/div[1]/div[1]/div/span/span')
    clicar.click()

    time.sleep(2)

    site.get('https://docs.google.com/forms...')

    time.sleep(2)

def exibir_tabela():

    print('\n')
    print('--- Exibindo Dados... ---')
    print('\n')
    print(tabulate(dados_gerados, headers='keys', tablefmt='grid'))
    print('\n')

def limpar_terminal():
    os.system('cls')

while True:

    print('--- Gerador de Dados ---')
    print('\n')
    print('--- 1. Gerar dados ---')
    print('--- 2. Exibir dados ---')
    print('--- 3. Sair ---')
    print('\n')
    print('--- Gerador de Dados ---')
    print('\n')
    
    escolha = int(input('Qual opção deseja?: '))

    if escolha == 1:

        limpar_terminal()

        for i in range(10):

            print('\n')
            print(f'⚙️ Gerando dado {i+1} de 10...')
            print('\n')
            preencher_formulario()

        print('\n')
        print('✅ Dados gerados com sucesso!')
        print('\n')

    elif escolha == 2:

        limpar_terminal()
        exibir_tabela()

    elif escolha == 3:

        print('Saindo...')

        break

    else:

        break
        

        

    

        



   

    
            












