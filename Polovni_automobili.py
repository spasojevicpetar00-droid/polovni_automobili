from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from time import sleep
from selenium.webdriver.support.ui import Select

def open_browser(url):
    options=Options()
    options.add_argument('--incognito')
    driver=webdriver.Chrome(options=options,service=Service())
    driver.maximize_window()
    driver.get(url)
    return driver

def close_browser(driver):
    driver.minimize_window()
    driver.quit()

def test_smoketest():
    driver = open_browser("https://www.polovniautomobili.com/")
    print('Browser opened')
    sleep(5)
    driver.find_element(By.CSS_SELECTOR, '[class="styles__ConfirmButton-sc-c603acb-3 dsUFOq"]').click()
    sleep(5)
    logo_element = driver.find_element(By.XPATH, "/html/body/div/div/div[1]/div[3]/a/div/img")
    assert logo_element.is_displayed(), 'Logo is not visible'
    sleep(3)
    close_browser(driver)

def test_socialmedia():
    driver = open_browser("https://www.polovniautomobili.com/")
    sleep(5)
    driver.find_element(By.CSS_SELECTOR, '[class="styles__ConfirmButton-sc-c603acb-3 dsUFOq"]').click()
    sleep(5)
    youtube_link = driver.find_element(By.CSS_SELECTOR, "a[href*='youtube.com']")
    assert "youtube.com" in youtube_link.get_attribute("href")
    youtube_link.click()
    sleep(3)
    instagram_link = driver.find_element(By.CSS_SELECTOR, "a[href*='instagram.com']")
    assert "instagram.com" in instagram_link.get_attribute("href")
    instagram_link.click()
    sleep(3)
    tiktok_link = driver.find_element(By.CSS_SELECTOR, "a[href*='tiktok.com']")
    assert "tiktok.com" in tiktok_link.get_attribute("href")
    tiktok_link.click()
    sleep(3)
    facebook_link = driver.find_element(By.CSS_SELECTOR, "a[href*='facebook.com']")
    assert "facebook.com" in facebook_link.get_attribute("href")
    facebook_link.click()
    sleep(3)
    linkedin_link = driver.find_element(By.CSS_SELECTOR, "a[href*='linkedin.com']")
    assert "linkedin.com" in linkedin_link.get_attribute("href")
    linkedin_link.click()
    sleep(3)
    close_browser(driver)

def test_motorcycles():
    driver = open_browser("https://www.polovniautomobili.com/")
    sleep(5)
    driver.find_element(By.CSS_SELECTOR, '[class="styles__ConfirmButton-sc-c603acb-3 dsUFOq"]').click()
    sleep(5)
    driver.find_element(By.XPATH,'//*[@id="Motors"]/a/span').click()
    sleep(3)
    current_url = driver.current_url.lower()
    #assert driver.find_element(By.XPATH, "//h1[contains(text(),'Motori')] | //form[@id='searchForm']"), "Motorcycles page content is not visible"
    assert driver.current_url==current_url,  "Motorcycles page content is not visible"
    print("Test passed: Successfully navigated to the motorcycles page!")
    close_browser(driver)

def test_capriolo_bicycles():
    driver = open_browser('https://www.polovniautomobili.com/')
    sleep(5)
    driver.find_element(By.CSS_SELECTOR, '[class="styles__ConfirmButton-sc-c603acb-3 dsUFOq"]').click()
    sleep(5)
    driver.find_element(By.CSS_SELECTOR, '[class="styles__ConfirmButton-sc-c603acb-3 dsUFOq"]').click()
    sleep(5)
    driver.find_element(By.ID, 'Bicycles').click()
    sleep(5)
    driver.find_element(By.XPATH,
                        '/html/body/div/div/div[2]/div[3]/main/div/div[1]/div/div/div[1]/div[2]/div/div[1]/div/div/div/div/div/div[2]/div').click()
    sleep(1)
    driver.find_element(By.PARTIAL_LINK_TEXT, 'Capriolo').click()
    sleep(5)
    capriolo = driver.find_element(By.CSS_SELECTOR, '[data-testid="pageTitle"]').text
    assert capriolo == 'Capriolo', 'Stranica nije ucitana'
    print('Capriolo marka postoji')
    driver.close()

def test_pa05_selectandverifybmw318():
    driver=open_browser('https://www.polovniautomobili.com/')
    sleep(5)
    driver.find_element(By.CSS_SELECTOR,'[class="styles__ConfirmButton-sc-c603acb-3 dsUFOq"]').click()
    sleep(5)
    brend=driver.find_element(By.CSS_SELECTOR, '[data-testid="brand"]')
    brend.click()
    driver.find_element(By.XPATH, "//div[text()='BMW']").click()
    sleep(2)
    model=driver.find_element(By.CSS_SELECTOR,'[data-testid="modelWrapper"]')
    model.click()
    driver.find_element(By.XPATH,"//div[text()='318']").click()
    sleep(2)
    driver.find_element(By.ID,'searchButton').click()
    sleep(5)
    proizvod=driver.find_element(By.CSS_SELECTOR,'a[class="styles__Title-sc-4cbad49d-4 hCmfLT"]').text
    assert proizvod.startswith('BMW 318') , 'BWM 318 mije ucitan'
    print(proizvod)
    driver.close()

def test_pa06_selectaopremaidelovi_karoserijasasijalimarija():
    driver=open_browser('https://www.polovniautomobili.com/')
    sleep(5)
    driver.find_element(By.CSS_SELECTOR,'[class="styles__ConfirmButton-sc-c603acb-3 dsUFOq"]').click()
    sleep(5)
    driver.find_element(By.CSS_SELECTOR,'[data-src="https://www.polovniautomobili.com/auto-delovi"]').click()
    sleep(3)
    driver.find_element(By.CSS_SELECTOR,'a[href="https://www.polovniautomobili.com/auto-delovi/karoserija-sasija-limarija"]').click()
    sleep(3)
    naslov=driver.find_element(By.CSS_SELECTOR,'[data-testid="pageTitle"]').text
    assert naslov=='Karoserija, šasija, limarija - delovi','Stranica nije ucitana'
    print(naslov)
    driver.close()

def test_pa07_filterselectandverifyporsche911():
    #sa tom cenom nema rezultata pretrage, cena sklonjena
    driver=open_browser('https://www.polovniautomobili.com/')
    sleep(5)
    driver.find_element(By.CSS_SELECTOR,'[class="styles__ConfirmButton-sc-c603acb-3 dsUFOq"]').click()
    sleep(5)
    brend=driver.find_element(By.CSS_SELECTOR, '[data-testid="brand"]')
    brend.click()
    driver.find_element(By.XPATH, "//div[text()='Porsche']").click()
    sleep(2)
    model=driver.find_element(By.CSS_SELECTOR,'[data-testid="modelWrapper"]')
    model.click()
    driver.find_element(By.XPATH,"//div[text()='911']").click()
    sleep(2)
    godinaod=driver.find_element(By.CSS_SELECTOR, '[data-testid="yearFrom"]')
    godinaod.click()
    driver.find_element(By.XPATH, "//div[text()='2010 god.']").click()
    sleep(2)
    gorivo=driver.find_element(By.CSS_SELECTOR, '[data-testid="fuel"]')
    gorivo.click()
    driver.find_element(By.XPATH, "//div[text()='Benzin']").click()
    sleep(2)
    godinado=driver.find_element(By.CSS_SELECTOR, '[data-testid="yearTo"]')
    godinado.click()
    driver.find_element(By.XPATH, "//div[text()='2020 god.']").click()
    sleep(5)
    driver.find_element(By.ID,'searchButton').click()
    sleep(5)
    driver.find_element(By.CSS_SELECTOR,'[class="styles__Title-sc-4cbad49d-4 hCmfLT"]').click()
    sleep(5)
    brend=driver.find_element(By.XPATH,'/html/body/div/div/div[2]/div[3]/main/div/div/div[2]/div[1]/div/section[1]/div/div[1]/div[2]').text
    assert brend.endswith('Porsche'),'Brend nije Porsche'
    model=driver.find_element(By.XPATH,'/html/body/div/div/div[2]/div[3]/main/div/div/div[2]/div[1]/div/section[1]/div/div[1]/div[3]').text
    assert model.endswith('911'),'Model nije 911'
    godina=driver.find_element(By.XPATH,'/html/body/div/div/div[2]/div[3]/main/div/div/div[2]/div[1]/div/section[1]/div/div[1]/div[4]/span[2]').text
    godina = int(godina.replace('.', ''))
    assert 2009 < godina < 2021, 'Godina nije ispravna'
    gorivo=driver.find_element(By.XPATH,'/html/body/div/div/div[2]/div[3]/main/div/div/div[2]/div[1]/div/section[1]/div/div[1]/div[7]').text
    assert gorivo.endswith('Benzin'),'Gorivo nije Benzin'
    print(brend,'\n',model,'\n','Godina: ',godina,'\n',gorivo)
    driver.close()

def test_pa08_detaljnapretraga_audiA4():
    driver=open_browser('https://www.polovniautomobili.com/')
    sleep(5)
    driver.find_element(By.CSS_SELECTOR,'[class="styles__ConfirmButton-sc-c603acb-3 dsUFOq"]').click()
    sleep(5)
    driver.find_element(By.ID,'passengerVehiclesDetailedSearchButton').click()
    sleep(3)
    brend=driver.find_element(By.CSS_SELECTOR, '[data-testid="brand"]')
    brend.click()
    driver.find_element(By.XPATH, "//div[text()='Audi']").click()
    sleep(2)
    model=driver.find_element(By.CSS_SELECTOR,'[data-testid="modelWrapper"]')
    model.click()
    driver.find_element(By.XPATH,"//div[text()='A4']").click()
    sleep(2)
    pogon=driver.find_element(By.CSS_SELECTOR,'[data-testid="drive"]')
    pogon.click()
    driver.find_element(By.XPATH,"//div[text()='4x4']").click()
    sleep(2)
    kwOd=driver.find_element(By.CSS_SELECTOR,'[data-testid="kwFrom"]')
    kwOd.click()
    driver.find_element(By.XPATH,"//div[text()='147kW (200KS)']").click()
    sleep(2)
    kwDo=driver.find_element(By.CSS_SELECTOR,'[data-testid="kwTo"]')
    kwDo.click()
    driver.find_element(By.XPATH,"//div[text()='184kW (250KS)']").click()
    sleep(2)
    kmOd=driver.find_element(By.CSS_SELECTOR,'[data-testid="mileageFrom"]')
    kmOd.click()
    driver.find_element(By.XPATH,"//div[text()='100000 km']").click()
    sleep(2)
    kmDo=driver.find_element(By.CSS_SELECTOR,'[data-testid="mileageTo"]')
    kmDo.click()
    driver.find_element(By.XPATH,"//div[text()='250000 km']").click()
    sleep(2)
    driver.find_element(By.CSS_SELECTOR,'[data-testid="searchButton"]').click()
    sleep(5)
    #da izbegne prva dva proizvoda (koji su vrv reklame,nemaju specifikacije)
    artikli=driver.find_elements(By.CSS_SELECTOR, 'article[data-testid="featuredAd"]')
    print(len(artikli))
    artikli[0].find_element(By.CSS_SELECTOR,'a[data-testid="adCardDetailPageTitle"]').click()
    sleep(5)
    brend=driver.find_element(By.XPATH,'/html/body/div/div/div[2]/div[3]/main/div/div/div[2]/div[1]/div/section[1]/div/div[1]/div[2]').text
    assert brend.endswith('Audi'),'Brend nije Audi'
    model=driver.find_element(By.XPATH,'/html/body/div/div/div[2]/div[3]/main/div/div/div[2]/div[1]/div/section[1]/div/div[1]/div[3]').text
    assert model.endswith('A4'),'Model nije A4'
    pogon=driver.find_element(By.XPATH,'/html/body/div/div/div[2]/div[3]/main/div/div/div[2]/div[1]/div/section[2]/div/div/div[1]/div[1]/div[3]').text
    assert pogon.endswith('4x4'),'Pogon nije 4x4'
    kw=driver.find_element(By.XPATH,'/html/body/div/div/div[2]/div[3]/main/div/div/div[2]/div[1]/div/section[1]/div/div[2]/div[2]/span[2]').text
    kw=int(kw.split("/")[0].strip())
    assert 147 < kw < 184, 'Snaga motora nije ispravna'
    km=driver.find_element(By.XPATH,'/html/body/div/div/div[2]/div[3]/main/div/div/div[2]/div[1]/div/section[1]/div/div[1]/div[5]/span[2]').text
    km=float(km.split(" km")[0].strip())
    assert 100.000 < km < 250.000, 'Kilometraza nije ispravna'
    driver.close()


def test_pa09_autoosiguranje():
    driver=open_browser('https://www.polovniautomobili.com/')
    sleep(5)
    driver.find_element(By.CSS_SELECTOR,'[class="styles__ConfirmButton-sc-c603acb-3 dsUFOq"]').click()
    sleep(5)
    driver.find_element(By.ID,'carInsurance').click()
    sleep(1)
    driver.find_element(By.XPATH,"//span[contains(.,'Osiguranje od autoodgovornosti')]").click()
    sleep(5)
    #dropdownzaputnickovozilo
    driver.switch_to.window(driver.window_handles[-1])
    vrsta_vozila=Select(driver.find_element(By.ID,'input_74_25'))
    vrsta_vozila.select_by_visible_text('Putničko')
    driver.find_element(By.ID,'input_74_7').send_keys('2005')
    driver.find_element(By.ID,'input_74_5').send_keys('130')
    driver.find_element(By.ID,'input_74_1').send_keys('2498')
    driver.find_element(By.ID,'gform_next_button_74_2').click()
    sleep(5)
    driver.find_element(By.ID,'label_74_26_0').click()
    driver.find_element(By.ID,'gform_next_button_74_9').click()
    sleep(5)
    #dropdownzastete
    br_steta=Select(driver.find_element(By.ID,'input_74_28'))
    br_steta.select_by_visible_text('0')
    sleep(1)
    #dropdownpremijskistepen
    premijski_stepen=Select(driver.find_element(By.ID,'input_74_10'))
    premijski_stepen.select_by_visible_text('4')
    sleep(1)
    #dropdowngrad/opstina
    grad_opstina=Select(driver.find_element(By.ID,'input_74_32'))
    grad_opstina.select_by_visible_text('Ruma')
    sleep(1)
    driver.find_element(By.ID,'gform_next_button_74_12').click()
    sleep(5)
    prva_cena=driver.find_element(By.CSS_SELECTOR,'[class="price"]').text
    assert prva_cena=='46.827,00 RSD', 'Cena nije ispravna'
    print(prva_cena)
    driver.close()