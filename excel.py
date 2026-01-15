from openpyxl import Workbook
import variables

currentRow=2

wb=Workbook()
ws=wb.active

def newWb():
    yearIndex=3
    ws['A1'] = "Institute"
    ws['B1'] = 'Branch'
    for year in variables.inputArray[-1]:
        ws.cell(row=1, column=yearIndex).value = year
        yearIndex = yearIndex + 1
    wb.save("result.xlsx")


def writeData(tempArray):
    currentColumn = 3
    global currentRow
    ws.cell(row=currentRow, column=1).value = tempArray[1]
    ws.cell(row=currentRow, column=2).value = tempArray[2]
    for year in variables.inputArray[-1]:
        ws.cell(row=currentRow, column= currentColumn).value ="{}-{}".format(tempArray[0][year][0], tempArray[0][year][1])
        currentColumn = currentColumn +1
    currentRow= currentRow+1
    wb.save("result.xlsx")
