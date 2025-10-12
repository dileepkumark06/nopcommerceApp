import pytest
import time
from selenium.webdriver.common.by import By
from pages.login_page import LoginPage
from pages.add_customer_page import AddCustomerPage
from utilities.read_properties import ReadConfig
from utilities.customlogger import LogGen
import string
import random

class Test_002_AddCustomer:
  baseURL = ReadConfig.getApplicationURL()
  username = ReadConfig.getUseremail()
  password = ReadConfig.getPassword()
  logger = LogGen.loggen()
  
  @pytest.mark.sanity
  def test_addCustomer(self,setup):
    self.logger.info("********** Test_002_AddCustomer **********")
    self.driver = setup
    self.driver.get(self.baseURL)
    self.driver.maximize_window()
    
    self.lp = LoginPage(self.driver)
    self.lp.setUserName(self.username)
    self.lp.setPassword(self.password)
    self.lp.clickLogin()
    self.logger.info("************* Login successful *************")
    
    self.logger.info("******** Starting Add Customer Test **********")
    
    self.addcust = AddCustomerPage(self.driver)
    self.addcust.clickOnCustomerMenu()
    self.addcust.clickOnCustomerMenuItem()
    self.addcust.clickOnAddnew()
    time.sleep(2)

    self.logger.info("**********Providing customer info*************")
    
    self.email = random_generator() + "@gmail.com"
    self.addcust.setEmail(self.email)
    self.addcust.setPassword("test123")
    self.addcust.setFirstName("Dileep")
    self.addcust.setLastName("Kumar")
    self.addcust.setGender("Male")
    self.addcust.setCompanyName("TestLabs")
    self.addcust.setIsTaxExempt()
    self.addcust.setNewsletter()
    self.addcust.setCustomerRoles("Guests")
    self.addcust.setManagerOfVendor("Vendor 2")
    self.addcust.setAdminComment("This is for testing purpose")
    self.addcust.clickOnSave()
    time.sleep(3)

    self.logger.info("********** Saving customer info *************")

    self.logger.info("********** Add customer validation started *************")

    self.msg = self.driver.find_element(By.TAG_NAME, "body").text
    
    print(self.msg) 
    if 'The new customer has been added successfully.' in self.msg:
      assert True == True
      self.logger.info("********** Add customer Test Passed *************")
    else:
      self.driver.save_screenshot("..\\Screenshots\\"+"test_addCustomer.png")
      self.logger.error("********** Add customer Test Failed *************")
      assert True == False
      
    self.driver.close()
    self.logger.info("********** Ending Add Customer Test *************")  
      
def random_generator(size=6, chars = string.ascii_lowercase + string.digits):
    return ''.join(random.choice(chars) for x in range(size))
