from selenium import webdriver
from selenium.webdriver.common.by import By

class LoginPage:
  TEXTBOX_USERNAME_ID = 'Email'
  TEXTBOX_PASSWORD_ID = 'Password'
  BUTTON_LOGIN_XPATH = "//button[@class='button-1 login-button']"
  LINK_LOGOUT_LINKTEXT = 'Logout'
  
  def __init__(self,driver):
    self.driver = driver
    
  def setUserName(self,username):
    self.driver.find_element(By.ID,self.TEXTBOX_USERNAME_ID).clear()
    self.driver.find_element(By.ID,self.TEXTBOX_USERNAME_ID).send_keys(username)

  def setPassword(self,password):
    self.driver.find_element(By.ID,self.TEXTBOX_PASSWORD_ID).clear()
    self.driver.find_element(By.ID,self.TEXTBOX_PASSWORD_ID).send_keys(password)

  def clickLogin(self):
    self.driver.find_element(By.XPATH,self.BUTTON_LOGIN_XPATH).click()

  def clickLogout(self):
    self.driver.find_element(By.LINK_TEXT,self.LINK_LOGOUT_LINKTEXT).click()
