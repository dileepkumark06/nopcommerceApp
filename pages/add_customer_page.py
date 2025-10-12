import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class AddCustomerPage:
  LINK_CUSTOMER_MENU_XPATH = "//a[@href='#']//p[contains(text(),'Customers')]"
  LINK_CUSTOMER_MENUITEM_XPATH = "//a[@href='/Admin/Customer/List']//p[contains(text(),'Customers')]"
  BTN_ADD_NEW_XPATH  = "//a[@class='btn btn-primary']"
  TXT_EMAIL_XPATH = "//input[@id='Email']"
  TXT_PASSWORD_XPATH = "//input[@id='Password']"
  TXT_FIRST_NAME_XPATH = "//input[@id='FirstName']"
  TXT_LAST_NAME_XPATH = "//input[@id='LastName']"
  RDBTN_MALE_GENDER_XPATH = "//input[@id='Gender_Male']"
  RDBTN_FEMALE_GENDER_XPATH = "//input[@id='Gender_Female']"
  TXT_COMPANY_NAME_XPATH = "//input[@id='Company']"
  IS_TAX_EXEMPT_CHKBOX_XPATH = "//input[@id='IsTaxExempt']"
  TXT_NEWSLETTER_XPATH = "//div[@class='input-group-append']//input[@role='searchbox']"
  OPT1_NEWSLETTER_XPATH = "//li[contains(@class, 'select2-results__option') and contains(text(), 'nopCommerce admin demo store')]"
  TXT_CUSTOMER_ROLES_XPATH = "//label[contains(text(), 'Customer roles')]//following::span[@class='select2-selection select2-selection--multiple']"
  LISTITEM_ADMINISTRATORS_XPATH = "//li[contains(text(),'Administrators')]"
  LISTITEM_REGISTERED_XPATH = "//li[contains(text(),'Registered')]"
  LISTITEM_GUESTS_XPATH = "//li[contains(text(),'Guests')]"
  LISTITEM_VENDORS_XPATH = "//li[contains(text(),'Vendors')]"
  LISTITEM_FORUM_MODERATORS_XPATH = "//li[contains(text(),'Forum Moderators')]"
  REMOVE_ROLE_ICON_XPATH = "//label[contains(text(), 'Customer roles')]//following::span[@class='select2-selection__choice__remove']"
  DROPDOWN_VENDOR_XPATH = "//select[@id='VendorId']"
  DRPD_MANAGER_OF_VENDOR_ID = "VendorId"
  TXT_ADMIN_COMMENT_XPATH = "//textarea[@id='AdminComment']"
  BTN_SAVE_XPATH = "//button[@name='save']"
  SELECTED_ROLES_XPATH = "//label[contains(text(), 'Customer roles')]//following::ul[@class='select2-selection__rendered']/li"


  def __init__(self,driver):
    self.driver = driver
    self.wait = WebDriverWait(self.driver, 10)

  def clickOnCustomerMenu(self):
    self.driver.find_element(By.XPATH,self.LINK_CUSTOMER_MENU_XPATH).click()

  def clickOnCustomerMenuItem(self):
    self.driver.find_element(By.XPATH,self.LINK_CUSTOMER_MENUITEM_XPATH).click()

  def clickOnAddnew(self):
    self.driver.find_element(By.XPATH,self.BTN_ADD_NEW_XPATH).click()

  def setEmail(self,email):
    self.driver.find_element(By.XPATH,self.TXT_EMAIL_XPATH).send_keys(email)

  def setPassword(self,password):
    self.driver.find_element(By.XPATH,self.TXT_PASSWORD_XPATH).send_keys(password)

  def setFirstName(self,firstname):
    self.driver.find_element(By.XPATH,self.TXT_FIRST_NAME_XPATH).send_keys(firstname)

  def setLastName(self,lastname):
    self.driver.find_element(By.XPATH,self.TXT_LAST_NAME_XPATH).send_keys(lastname)

  def setGender(self,gender):
    if gender == 'Male':
      self.driver.find_element(By.XPATH,self.RDBTN_MALE_GENDER_XPATH).click()
    elif gender == 'Female':
      self.driver.find_element(By.XPATH,self.RDBTN_FEMALE_GENDER_XPATH).click()

  def setCompanyName(self,companyname):
    self.driver.find_element(By.XPATH,self.TXT_COMPANY_NAME_XPATH).send_keys(companyname)

  def setIsTaxExempt(self):
    self.driver.find_element(By.XPATH,self.IS_TAX_EXEMPT_CHKBOX_XPATH).click()

  def setNewsletter(self):
    self.driver.find_element(By.XPATH,self.TXT_NEWSLETTER_XPATH).click()
    self.driver.find_element(By.XPATH,self.OPT1_NEWSLETTER_XPATH).click()

  def setCustomerRoles(self, role):
    self.wait.until(EC.element_to_be_clickable((By.XPATH, self.TXT_CUSTOMER_ROLES_XPATH))).click()
    if role == 'Registered':
      self.listitem = self.wait.until(EC.element_to_be_clickable((By.XPATH, self.LISTITEM_REGISTERED_XPATH)))
    elif role == 'Administrators':
      self.listitem = self.wait.until(EC.element_to_be_clickable((By.XPATH, self.LISTITEM_ADMINISTRATORS_XPATH)))
    elif role == 'Guests':
      #Here user can be Registered or Guest, only one role at a time can be selected
      self.wait.until(EC.element_to_be_clickable((By.XPATH, self.REMOVE_ROLE_ICON_XPATH))).click()
      self.wait.until(EC.element_to_be_clickable((By.XPATH, self.TXT_CUSTOMER_ROLES_XPATH))).click()
      self.listitem = self.wait.until(EC.element_to_be_clickable((By.XPATH, self.LISTITEM_GUESTS_XPATH)))
    elif role == 'Vendors':
      self.listitem = self.wait.until(EC.element_to_be_clickable((By.XPATH, self.LISTITEM_VENDORS_XPATH)))
    elif role == 'Forum Moderators':
      self.listitem = self.wait.until(EC.element_to_be_clickable((By.XPATH, self.LISTITEM_FORUM_MODERATORS_XPATH)))
    else:
      self.listitem = self.wait.until(EC.element_to_be_clickable((By.XPATH, self.LISTITEM_REGISTERED_XPATH)))
    self.listitem.click()

  def setManagerOfVendor(self,value):
    drpd = Select(self.driver.find_element(By.XPATH,self.DROPDOWN_VENDOR_XPATH))
    drpd.select_by_visible_text(value)

  def setAdminComment(self,comment):
    self.driver.find_element(By.XPATH,self.TXT_ADMIN_COMMENT_XPATH).send_keys(comment)

  def clickOnSave(self):
    self.driver.find_element(By.XPATH,self.BTN_SAVE_XPATH).click()
