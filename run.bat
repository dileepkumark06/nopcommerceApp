pytest -v -s testCases/test_login.py --browser chrome
rem pytest -v -s -m sanity and regression testCases/test_login.py --browser chrome
rem pytest -v -s -m sanity --html=./Reports/report.html testCases/ --browser chromerem pytest -v -s -m regression testCases/test_searchCustomerByEmail.py --browser chrome
rem pytest -v -s -m regression testCases/test_searchCustomerByName.py --browser chrome
rem pytest -v -s -m sanity --html=./Reports/report.html testCases/ --browser chrome
rem pytest -v -s -m sanity --html=./Reports/report.html testCases/ --browser chrome
rem pytest -v -s -m sanity or regression testCases/test_login.py --browser chrome
rem pytest -v -s --html=Reports/report.html --metadata Project "nopCommerce" --metadata Tester "Dileep" --metadata Module "Customers"
