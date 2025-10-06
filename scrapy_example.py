
import time
import csv
from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import ElementClickInterceptedException, NoSuchElementException

arq_resultados = open("results_demo.csv", 'w', encoding='utf-8', newline='')
arq_resultados.write('nome;especialidades;endereco;crm;telefone;UF\n')

options = Options()
options.add_argument('--headless=new')  
driver = webdriver.Chrome("chromedriver", options=options) 
actions = ActionChains(driver)

link = "file:///CAMINHO/DO/HTML_DE_EXEMPLO.html" 
driver.get(link)
time.sleep(1.5) 

try:
    todos_btn = driver.find_element_by_xpath('//input[@id="todos"]')  # exemplo de seletor genérico
    driver.execute_script("arguments[0].click();", todos_btn)
except ElementClickInterceptedException:
    pass
except NoSuchElementException:
    pass

try:
    veja = driver.find_element_by_xpath('//a[@id="veja-mais"]')
    driver.execute_script("arguments[0].scrollIntoView();", veja)
    driver.execute_script("arguments[0].click();", veja)
except NoSuchElementException:
    pass

blocos_li = driver.find_elements_by_xpath('//ul/li[@class="profissional"]')
qtd_blocos_li = len(blocos_li)
numero_pag = 0

while numero_pag < 3: 
   
    numero_pag += 1
    print(f'\nPágina atual: {numero_pag}')

    for linha in range(1, qtd_blocos_li + 1):
        try:
         
            nome = f"Nome Exemplo {linha}"
            especialidade = "Especialidade Demo"
            crm = "00000"
            telefone = "+55999999999"
            estado = "UF"
            endereco = "Endereço Demo"

            print(f'{nome};{especialidade};{endereco};{crm};{telefone};{estado}')
            arq_resultados.write(f'{nome};{especialidade};{endereco};{crm};{telefone};{estado}\n')
            arq_resultados.flush()
            time.sleep(0.5)  

        except NoSuchElementException:
            pass

    try:
        prox_pag = driver.find_element_by_xpath('//button[@class="next-page"]')
        driver.execute_script("arguments[0].scrollIntoView();", prox_pag)
        driver.execute_script("arguments[0].click();", prox_pag)
        time.sleep(1.5)
    except NoSuchElementException:
        break

driver.quit()
arq_resultados.close()
print("Demo concluída. CSV gerado: results_demo.csv")
