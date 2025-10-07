import time
import pytest
from pageObjects.LoginPage import LoginPage
from pageObjects.AddcustomerPage import AddCustomer
from pageObjects.SearchCustomerPage import SearchCustomer
from utilities.customlogger import LogGen
from utilities.readProperties import ReadConfig

class Test_SearchCustomerByName_004:
  baseURL = ReadConfig.getApplicationURL()
  username = ReadConfig.getUseremail()
  password = ReadConfig.getPassword()
  logger = LogGen.loggen()
  
  @pytest.mark.regression
  def test_searchCustomerByName(self,setup):
    self.logger.info("************ SearchCustomerByName_004 **********")
    self.driver = setup
    self.driver.get(self.baseURL)
    self.driver.maximize_window()
    
    self.lp = LoginPage(self.driver)
    self.lp.setUserName(self.username)
    self.lp.setPassword(self.password)
    self.lp.clickLogin()
    
    self.logger.info("******** Login Successful ********")
    
    self.logger.info("******** Starting Search Customer By Name ********")
    
    self.addcust = AddCustomer(self.driver)
    self.addcust.clickOnCustomerMenu()
    self.addcust.clickOnCustomerMenuItem()
    
    self.logger.info("******** Searching Customer By Name ********")
    self.searchcust = SearchCustomer(self.driver)
    self.searchcust.setFirstName("Victoria")
    self.searchcust.setLastName("Terces")
    self.searchcust.clickSearch()
    time.sleep(3)
    status = self.searchcust.searchCustomerByName("Victoria Terces")
    assert True == status
    self.logger.info("******** Search Customer By Name is Passed ********")
    self.driver.close();
