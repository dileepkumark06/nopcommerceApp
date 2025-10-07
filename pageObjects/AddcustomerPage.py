import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class AddCustomer:
  linkCustomer_menu_xpath = "//a[@href='#']//p[contains(text(),'Customers')]"
  linkCustomer_menuitem_xpath = "//a[@href='/Admin/Customer/List']//p[contains(text(),'Customers')]"
  btnAddnew_xpath  = "//a[@class='btn btn-primary']"
  txtEmail_xpath = "//input[@id='Email']"
  txtPassword_xpath = "//input[@id='Password']"
  txtFirstName_xpath = "//input[@id='FirstName']"
  txtLastName_xpath = "//input[@id='LastName']"
  rdbtnMaleGender_xpath = "//input[@id='Gender_Male']"
  rdbtnFemaleGender_xpath = "//input[@id='Gender_Female']"
  txtCompanyName_xpath = "//input[@id='Company']"
  istaxExempt_chkbox_xpath = "//input[@id='IsTaxExempt']"
  txtNewsletter_xpath = "//div[@class='input-group-append']//input[@role='searchbox']"
  opt1Newsletter_xpath = "//li[contains(@class, 'select2-results__option') and contains(text(), 'nopCommerce admin demo store')]"
  txtCustomerRoles_xpath = "//label[contains(text(), 'Customer roles')]//following::span[@class='select2-selection select2-selection--multiple']"
  listitemAdministrators_xpath = "//li[contains(text(),'Administrators')]"
  listitemRegistered_xpath = "//li[contains(text(),'Registered')]"
  listitemGuests_xpath = "//li[contains(text(),'Guests')]"
  listitemVendors_xpath = "//li[contains(text(),'Vendors')]"
  listitemForumModerators_xpath = "//li[contains(text(),'Forum Moderators')]"
  removeRoleIcon_xpath = "//label[contains(text(), 'Customer roles')]//following::span[@class='select2-selection__choice__remove']"
  dropdownVendor_xpath = "//select[@id='VendorId']"
  drpd_managerofvendor_id = "VendorId"
  txtAdminComment_xpath = "//textarea[@id='AdminComment']"
  btnSave_xpath = "//button[@name='save']"
  selectedRoles_xpath = "//label[contains(text(), 'Customer roles')]//following::ul[@class='select2-selection__rendered']/li"
 
 
  def __init__(self,driver):
    self.driver = driver
    self.wait = WebDriverWait(self.driver, 10)
    
  def clickOnCustomerMenu(self):
    self.driver.find_element(By.XPATH,self.linkCustomer_menu_xpath).click()
    
  def clickOnCustomerMenuItem(self):
    self.driver.find_element(By.XPATH,self.linkCustomer_menuitem_xpath).click()
    
  def clickOnAddnew(self):
    self.driver.find_element(By.XPATH,self.btnAddnew_xpath).click()
    
  def setEmail(self,email):
    self.driver.find_element(By.XPATH,self.txtEmail_xpath).send_keys(email)
    
  def setPassword(self,password):
    self.driver.find_element(By.XPATH,self.txtPassword_xpath).send_keys(password)
    
  def setFirstName(self,firstname):
    self.driver.find_element(By.XPATH,self.txtFirstName_xpath).send_keys(firstname)
    
  def setLastName(self,lastname):
    self.driver.find_element(By.XPATH,self.txtLastName_xpath).send_keys(lastname)
    
  def setGender(self,gender):
    if gender == 'Male':
      self.driver.find_element(By.XPATH,self.rdbtnMaleGender_xpath).click()
    elif gender == 'Female':
      self.driver.find_element(By.XPATH,self.rdbtnFemaleGender_xpath).click()
      
  def setCompanyName(self,companyname):
    self.driver.find_element(By.XPATH,self.txtCompanyName_xpath).send_keys(companyname)
  
  def setIsTaxExempt(self):
    self.driver.find_element(By.XPATH,self.istaxExempt_chkbox_xpath).click()
    
  def setNewsletter(self):
    self.driver.find_element(By.XPATH,self.txtNewsletter_xpath).click()
    self.driver.find_element(By.XPATH,self.opt1Newsletter_xpath).click()
 
  def setCustomerRoles(self, role):
    self.wait.until(EC.element_to_be_clickable((By.XPATH, self.txtCustomerRoles_xpath))).click()
    if role == 'Registered':
      self.listitem = self.wait.until(EC.element_to_be_clickable((By.XPATH, self.listitemRegistered_xpath)))
    elif role == 'Administrators':
      self.listitem = self.wait.until(EC.element_to_be_clickable((By.XPATH, self.listitemAdministrators_xpath)))
    elif role == 'Guests':
      #Here user can be Registered or Guest, only one role at a time can be selected
      self.wait.until(EC.element_to_be_clickable((By.XPATH, self.removeRoleIcon_xpath))).click()
      self.wait.until(EC.element_to_be_clickable((By.XPATH, self.txtCustomerRoles_xpath))).click()
      self.listitem = self.wait.until(EC.element_to_be_clickable((By.XPATH, self.listitemGuests_xpath)))
    elif role == 'Vendors':
      self.listitem = self.wait.until(EC.element_to_be_clickable((By.XPATH, self.listitemVendors_xpath)))
    elif role == 'Forum Moderators':
      self.listitem = self.wait.until(EC.element_to_be_clickable((By.XPATH, self.listitemForumModerators_xpath)))
    else:
      self.listitem = self.wait.until(EC.element_to_be_clickable((By.XPATH, self.listitemRegistered_xpath)))
    self.listitem.click()
          
  def setManagerOfVendor(self,value):
    drpd = Select(self.driver.find_element(By.XPATH,self.dropdownVendor_xpath))
    drpd.select_by_visible_text(value)
    
  def setAdminComment(self,comment):
    self.driver.find_element(By.XPATH,self.txtAdminComment_xpath).send_keys(comment)

  def clickOnSave(self):
    self.driver.find_element(By.XPATH,self.btnSave_xpath).click()
