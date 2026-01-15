global inputArray, currentInstitue, browser, skipIteration
from selenium import webdriver

dropYearID= "ctl00_ContentPlaceHolder1_ddlYear_chosen"
dropRoundID= "ctl00_ContentPlaceHolder1_ddlroundno_chosen"
dropInstitueTypeID= "ctl00_ContentPlaceHolder1_ddlInstype_chosen"
dropInstitueNameID= "ctl00_ContentPlaceHolder1_ddlInstitute_chosen"
dropBranchID= "ctl00_ContentPlaceHolder1_ddlBranch_chosen"
dropCategoryID= "ctl00_ContentPlaceHolder1_ddlSeatType_chosen"
instituteTypes= {1: "Indian Institute of Technology", 2:"National Institute of Technology"}
currentInstitureType=1
skipIteration=False

inputArray=[[],[],[],[]]
browser = webdriver.Firefox()
browser.get('https://josaa.admissions.nic.in/applicant/seatmatrix/openingclosingrankarchieve.aspx')

def init():
    input = open("input.txt")
    inputArrayIndex=-1
    headers = ["IITs:", "NITs:", "Years:", "Branches:"]

    for option in input.readlines():
        line = option.strip('\n')
        if line == '':
            continue
        if line in headers:
            inputArrayIndex = inputArrayIndex + 1
            continue
        inputArray[inputArrayIndex].append(line)

    input.close()
