import pytest
from pageObjects.LoginPage import LoginPage
from utilities.readProperties import ReadConfig
from utilities.customlogger import LogGen

class Test_001_Login:
  baseURL = ReadConfig.getApplicationURL()
  username = ReadConfig.getUseremail()
  password = ReadConfig.getPassword()
  logger = LogGen.loggen()  # Logger
  
  @pytest.mark.sanity
  @pytest.mark.regression
  def test_homepageTitle(self,setup):
    self.logger.info("********** Test_001_Login **********")
    self.logger.info("********** Verifying Home Page Title **********")
    self.driver = setup
    self.driver.get(self.baseURL)
    act_title = self.driver.title
    if act_title == "nopCommerce demo store. Login":
      assert True
      self.driver.close()
      self.logger.info("********** Home Page Title Test Passed **********")
    else:
      self.driver.save_screenshot(".\\Screenshots\\"+"test_homepageTitle.png")
      self.driver.close()
      self.logger.error("********** Home Page Title Test Failed **********")
      assert False
      
  @pytest.mark.sanity
  @pytest.mark.regression    
  def test_login(self,setup):
    self.logger.info("********** Verifying Login Test **********")
    self.driver = setup
    self.driver.get(self.baseURL)
    self.lp = LoginPage(self.driver)    
    self.lp.setUserName(self.username)
    self.lp.setPassword(self.password)
    self.lp.clickLogin()
    act_title = self.driver.title
    if act_title == "Dashboard / nopCommerce administration":
      assert True
      self.logger.info('********** Login Test is Passed **********')
      self.driver.close()
    else:
      self.driver.save_screenshot(".\\Screenshots\\"+"test_login.png")
      self.logger.error('********** Login Test is Failed **********')
      self.driver.close()
      assert False
