import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

pd.set_option('display.max_columns', None)
pd.set_option('display.width', 1000)
pd.set_option('display.max_rows', 1000)

def removeDuplicates(file):
    # print(file.duplicated())
    fixedDuplicates = file.drop_duplicates()
    return fixedDuplicates


def checkMissingValues(file):  # method for checking which column has nulls
    percentMissing = file.isnull().sum() / len(file) * 100
    # print(file.corr())  # get the sum and percentage of nulls from each column for analysis
    return percentMissing  # get the sum and percentage of nulls from each column


def fixMissingValues(formattedFile):  # nulls fix for cafe sales
    for col in formattedFile.columns:
        # fill all Nan's with 'Unknown'
        if formattedFile[col].dtype == "object":
            formattedFile[col] = formattedFile[col].fillna('')  # replace or Nan values with unknown COME BACK TO THIS!!!!
            formattedFile[col] = formattedFile[col].replace(['UNKNOWN', 'ERROR'], 'Unknown')  # to avoid biases amongst the items
            # \n sold, items paired with
            # to avoid biases amongst the items sold, items paired with
            # to avoid biases amongst the items sold, items paired with
            # other data such as the price per unit makes the rows useful to drop
        else:
            pass
           #skips the columns that are NOT of type object
    formattedFile = formattedFile.dropna(subset="Transaction Date")
    return formattedFile


def visualise(file):
    file["Quantity"].hist()
    plt.show()


def fixFormat(file):  # format fix
    numericColumns = ["Quantity", "Price Per Unit", "Total Spent"]  # list of columns that are numeric
    # identified numeric columns

    for col in numericColumns:
        # for each of the identified numeric columns
        file[col] = file[col].replace(["ERROR", "UNKNOWN", ""], np.nan)
        # first replace all unknown, error, and empty strings with nan null as they are considered string by the
        # \n program and not nulls and thus making it hard to replace with numerical values if left as is
        file[col] = pd.to_numeric(file[col], errors="coerce")
        file["Transaction Date"] = pd.to_datetime(file["Transaction Date"], errors="coerce")
        # not needed for loop but still seen as object by program so clean up format as data
    return file


try:  # running the cleaner app
    originalFile = pd.read_csv("dirty_cafe_sales.csv")  # open file
    cf = originalFile.copy()  # create a copy of file to avoid detrimental changes to original in cases of \n
    cf = removeDuplicates(cf)
    cf = fixFormat(cf)
    cf = fixMissingValues(cf)
    print(checkMissingValues(cf))


    # intDF = cf.copy()
    # intDF = intDF.select_dtypes(include="number")
    # # create a new dataframe with only real numbers for plotting and visualisation
    # visualise(intDF)

except Exception as e:
    print(e)
    # dirty_cafe_sales.csv

# reasons for missing locations could be an issue with a locations specific technology
# for payment method could be issues with recording certain payment methods
# since missing locations and payment method had the highest null values, it could indicate that specific locations were having issues with recording transactions
# for date could be down to a small technical error that occured on those days
# for items could be human error or refunds that may have been nullified

