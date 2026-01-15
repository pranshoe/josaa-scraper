from selenium import webdriver
from selenium.webdriver.common.by import By
import variables

def select(dropID, reqItem):
    dropNum=0
    dropIndex=0
    try:
        variables.browser.find_element(By.ID, dropID).click()

        variables.browser.find_element(By.CSS_SELECTOR, "div#{} input".format(dropID)).send_keys(reqItem)

        listItems = variables.browser.find_elements(By.CSS_SELECTOR, "div#{} li.active-result".format(dropID))

        for i in range(len(listItems)):
            if reqItem in listItems[dropNum].text:
                dropIndex=listItems[i].get_attribute("data-option-array-index")
                break
    except:
        print("That Branch Not Found")
        variables.skipIteration=True
        return None
    else:
            variables.skipIteration=False
            element = variables.browser.find_element(By.CSS_SELECTOR, "div#{} li[data-option-array-index='{}']" .format(dropID,dropIndex))
            variables.browser.execute_script("arguments[0].scrollIntoView(true);", element)
            element.click()
            return variables.browser.find_element(By.CSS_SELECTOR, "div#{} a.chosen-single span".format(dropID)).text
    

def selectNoItem(dropID):
    variables.browser.find_element(By.ID, dropID).click()
    listItems = variables.browser.find_elements(By.CSS_SELECTOR, "div#{} li.active-result".format(dropID))
    select(dropID, listItems[-1].text)
     



