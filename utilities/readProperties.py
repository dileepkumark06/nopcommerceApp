import configparser

config = configparser.RawConfigParser()
config.read(".\\Configurations\\config.ini")

class ReadConfig:
  @staticmethod
  def getApplicationURL():
    url = config.get("Common info","baseURL")
    return url
    
  @staticmethod  
  def getUseremail():
    username = config.get('Common info','username')
    return username  
  
  @staticmethod
  def getPassword():
    password = config.get("Common info", 'password')
    return password