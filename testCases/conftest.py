from selenium import webdriver
import pytest

@pytest.fixture()
def setup(browser):
  if browser == "chrome":
    driver = webdriver.Chrome()
    print("Launching Chrome browser.....")
  elif browser == "edge":
    driver = webdriver.Edge()
    print("Launching Edge browser.....")
  else:
    driver = webdriver.Chrome()
    print("Launching Chrome browser.....")
  return driver

def pytest_addoption(parser):
  parser.addoption("--browser")
  
@pytest.fixture()
def browser(request):
  return request.config.getoption("--browser")  