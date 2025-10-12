from selenium.webdriver.common.by import By

class SearchCustomer:
  TXT_EMAIL_ID = "SearchEmail"
  TXT_FIRST_NAME_ID = "SearchFirstName"
  TXT_LAST_NAME_ID = "SearchLastName"
  BTN_SEARCH_ID = "search-customers"
  TBL_SEARCH_RESULT_XPATH = "//table[@id='customers-grid']"
  TABLE_XPATH = "//table[@id='customers-grid']"
  TABLE_ROWS_XPATH = "//table[@id='customers-grid']//tbody//tr"
  TABLE_COLUMNS_XPATH = "//table[@id='customers-grid']//tbody//tr/td"
  
  def __init__(self,driver):
    self.driver = driver
    
  def setEmail(self,email):
    self.driver.find_element(By.ID,self.TXT_EMAIL_ID).clear()
    self.driver.find_element(By.ID,self.TXT_EMAIL_ID).send_keys(email)

  def setFirstName(self,firstname):
    self.driver.find_element(By.ID,self.TXT_FIRST_NAME_ID).clear()
    self.driver.find_element(By.ID,self.TXT_FIRST_NAME_ID).send_keys(firstname)

  def setLastName(self,lastname):
    self.driver.find_element(By.ID,self.TXT_LAST_NAME_ID).clear()
    self.driver.find_element(By.ID,self.TXT_LAST_NAME_ID).send_keys(lastname)

  def clickSearch(self):
    self.driver.find_element(By.ID,self.BTN_SEARCH_ID).click()

  def getNoofRows(self):
    return len(self.driver.find_elements(By.XPATH,self.TABLE_ROWS_XPATH))

  def getNoofColumns(self):
    return len(self.driver.find_elements(By.XPATH,self.TABLE_COLUMNS_XPATH))

  def searchCustomerByEmail(self,email):
    flag = False
    for r in range(1,self.getNoofRows()+1):
      table = self.driver.find_element(By.XPATH,self.TABLE_XPATH)
      emailid = table.find_element(By.XPATH,"//table[@id='customers-grid']/tbody/tr["+str(r)+"]/td[2]").text
      if emailid == email:
        flag = True
        break
    return flag

  def searchCustomerByName(self,Name):
    flag = False
    for r in range(1,self.getNoofRows()+1):
      table = self.driver.find_element(By.XPATH,self.TABLE_XPATH)
      name = table.find_element(By.XPATH,"//table[@id='customers-grid']/tbody/tr["+str(r)+"]/td[3]").text.strip()
      if name == Name:
        flag = True
        break
    return flag
