import pandas as pd
pd.set_option('display.max_columns', None)
pd.set_option('display.width', 1000)

# badData = {
#     "names": ["John", "Alto", "Malika", "Brady", "Chioma"],
#     "age": [28, 22, 23, 27, 32],
#     "inUK": [True, False, True, True, False]
# }
# input("Please enter file")
# print(badData)

def initialFile(file):
    currentFile = pd.read_csv(file)  # open file
    return currentFile.head(15) # brief understanding of dataset



def nullsCheck(file):  # method for checking which column has nulls
    currentFile = pd.read_csv(file)  # open file
    currentFile.isnull().sum()  # count the number of nulls in each column/field
    nullfix = ""

    return nullfix


def fixNulls(file):  # nulls fix
    currentFile = pd.read_csv(file)
    nullfix = ""

    if currentFile["Calories"].isnull().sum() > 3:
        nullfix = currentFile.fillna({"Calories": currentFile["Calories"].mean()})
    else:
        nullfix = currentFile.dropna()
    return nullfix


def fixFormat(file):  #format fix
    currentFile = pd.read_csv(file)
    nullfix = ""
    return nullfix


def checkFormat(file):
    currentFile = pd.read_csv(file)
    nullfix = ""

    nullfix = currentFile.dtypes
    return nullfix


try: # running the cleaner app
    dataInput = input("Enter csv file")
    print(initialFile(dataInput))
    # nullsCheck(dataInput)  # check inputted file
    # initialFile(dataInput)
    # checkFormat(dataInput)
    # fixNulls(dataInput)  # fix null values for inputted file

except:
    print("Something went wrong")
# hotel_bookings.csv