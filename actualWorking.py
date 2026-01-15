import variables
from actualWebScraping import select, selectNoItem
from selenium.webdriver.common.by import By
from excel import writeData

uniqueTempData=[{"None":None}, None, None]

def  work():
     workIIT()
     workNIT()

def searchToScrape(kalejName):
    afterRound(kalejName)
                

def workIIT():
    if len(variables.inputArray[0])!=0:
        for iitName in variables.inputArray[0]:
            searchToScrape(iitName)

def workNIT():
     variables.currentInstitureType=2
     if len(variables.inputArray[1])!=0:
        for nitName in variables.inputArray[1]:
            searchToScrape(nitName)
    
def afterRound(kalejName):
    for branch in variables.inputArray[2]:
        skipBranch = False
        uniqueTempData=uniqueTempData=[{"None":None}, None, None]   
        for year in variables.inputArray[3]:
                
                tempYear=select(variables.dropYearID, year) 
                if tempYear not in uniqueTempData[0]:
                    uniqueTempData[0][tempYear]=[]
                for roundNum in [1,5]:

                    select(variables.dropRoundID, "{}".format(roundNum)) if roundNum == 1 else selectNoItem(variables.dropRoundID)
                    select(variables.dropInstitueTypeID, variables.instituteTypes[variables.currentInstitureType])
                    uniqueTempData[1]=select(variables.dropInstitueNameID, kalejName)
                    
                    try:
                        uniqueTempData[2]=select(variables.dropBranchID, branch)
                        select(variables.dropCategoryID, "OPEN")
                    except:
                        skipBranch=True
                        break
                    else:
                        variables.browser.find_element(By.ID, "ctl00_ContentPlaceHolder1_btnSubmit").click()
                        uniqueTempData[0][tempYear].append(
                        iitRank(roundNum) if variables.currentInstitureType==1 else nitRank(roundNum))
        if skipBranch == True:
            continue
        writeData(uniqueTempData)
                    
            

def iitRank(roundNum):
    if roundNum == 1:
        return variables.browser.find_element(By.ID, "ctl00_ContentPlaceHolder1_GridView1_ctl02_lblOpenRank").text
    if roundNum == 5:
        return variables.browser.find_element(By.ID, "ctl00_ContentPlaceHolder1_GridView1_ctl02_lblCloseRank").text


def nitRank(roundNum):
    if roundNum == 1:
        return variables.browser.find_element(By.ID, "ctl00_ContentPlaceHolder1_GridView1_ctl04_lblOpenRank").text
    if roundNum ==5:
        return variables.browser.find_element(By.ID, "ctl00_ContentPlaceHolder1_GridView1_ctl04_lblCloseRank").text