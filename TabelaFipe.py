
import time
from selenium import webdriver
from selenium.webdriver.chrome import service
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.common.by import By
import json
from selenium.webdriver.common.keys import Keys





webdriver_service = service.Service(r"D:\operadriver_win64\operadriver_win64\operadriver.exe")
webdriver_service.start()

options = webdriver.ChromeOptions()
options.binary_location = r"C:\Users\alelu\AppData\Local\Programs\Opera GX\opera.exe"
options.add_experimental_option("w3c", True)


driver = webdriver.Remote(webdriver_service.service_url, options=options)

driver.get('https://veiculos.fipe.org.br')
driver.maximize_window()
elemento=WebDriverWait(driver,10).until(ec.presence_of_element_located(
    (By.XPATH,'//*[@id="front"]/div[1]/div[2]/ul/li[1]/a/div[2]'
))).click()
carros={}
numero_carro=0
time.sleep(1)
def seleciona_mes_ano():
 driver.find_element(By.XPATH,'//*[@id="selectTabelaReferenciacarro_chosen"]/a/div/b').click()
 options_mes_ano=driver.find_elements(By.XPATH,'//*[@id="selectTabelaReferenciacarro_chosen"]/div/ul')
 return options_mes_ano[0].find_elements(By.CSS_SELECTOR,'li')



def marca_carro(indice):
 element_clique=WebDriverWait(driver,10).until(ec.presence_of_element_located((By.XPATH,'//*[@id="selectMarcacarro_chosen"]/a/div/b'))).click()
 
 options_marca=driver.find_elements(By.XPATH,'//*[@id="selectMarcacarro_chosen"]/div/ul')
 lista_marca= options_marca[0].find_elements(By.CSS_SELECTOR,'li')
 lista_marca[indice].click()


  
def modelo_carro():
 time.sleep(1)
 driver.find_element(By.XPATH,'//*[@id="selectAnoModelocarro_chosen"]/a/div/b').click()
 options_modelo_carro=driver.find_elements(By.XPATH,'//*[@id="selectAnoModelocarro_chosen"]/div/ul')
 return options_modelo_carro[0].find_elements(By.CSS_SELECTOR,'li')


def ano_carro():
 time.sleep(1)
 driver.find_element(By.XPATH,'//*[@id="selectAnocarro_chosen"]/a/div/b').click()
 options_ano_modelo=driver.find_elements(By.XPATH,'//*[@id="selectAnocarro_chosen"]/div/ul')
 return options_ano_modelo[0].find_elements(By.CSS_SELECTOR,'li')

def move_telas(times):
  for x in range(0,times):
    driver.find_element(By.TAG_NAME,'body').send_keys(Keys.ARROW_UP)
lista_mes_ano= seleciona_mes_ano()
for mes_ano in range(0,1):
  lista_mes_ano[mes_ano].click()

  marca_carro(2)#indice de escolha da marca
  lista_modelos=modelo_carro()
  print(f' quantidade de modelos{len(lista_modelos)}\n') 

  for modelo in range(0, len(lista_modelos)):
    print(f'modelo{modelo}')
    
    lista_modelos[modelo].click()
    lista_ano_modelo= ano_carro()
    
    
    for ano_modelo in range(0, len(lista_ano_modelo)):
        lista_ano_modelo[ano_modelo].click()
        time.sleep(1)






        driver.find_element(By.LINK_TEXT,'Pesquisar').click()
        tabela=driver.find_elements(By.XPATH,'//*[@id="resultadoConsultacarroFiltros"]/table/tbody')
        linhas= tabela[0].find_elements(By.CSS_SELECTOR,'td')

        carro={}

        for item in range(0,len(linhas)-1,2):
            carro[linhas[item].text]=linhas[item+1].text

        carros[numero_carro]=carro
        print(f'carro: ,{carros[numero_carro]}')
        print(15*'-')
        numero_carro+=1
        time.sleep(1)
        move_telas(3)
        time.sleep(1)
        lista_ano_modelo=ano_carro()
    time.sleep(1)

    move_telas(7)

    time.sleep(1)

    marca_carro(1)

    time.sleep(1)

    marca_carro(2)

    lista_modelos=modelo_carro()

  time.sleep(1)

  move_telas(7)

  time.sleep(1)

  marca_carro(1)

  lista_mes_ano=seleciona_mes_ano()


driver.close
object_json= json.dumps(carros, indent=2, ensure_ascii= False)
with open('carro.json','w') as file:
    file.write(object_json)

print(carro)
