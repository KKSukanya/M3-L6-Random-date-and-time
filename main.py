# 1) Import modules
import random
import time

# 3) Define function
def getRandomDate(startDate, endDate):
    
    # 4) Print range
    print("Random date between", startDate, "and", endDate)
    
    # 5) Random number between 0 and 1
    randomGenerator = random.random()
    
    # 6) Date format
    dateFormat = '%m/%d/%Y'
    
    # 7) Convert start date to epoch time
    startTime = time.mktime(time.strptime(startDate, dateFormat))
    
    # 8) Convert end date to epoch time
    endTime = time.mktime(time.strptime(endDate, dateFormat))
    
    # 9) Generate random time
    randomTime = startTime + randomGenerator * (endTime - startTime)
    
    # 10) Convert back to date string
    randomDate = time.strftime(dateFormat, time.localtime(randomTime))
    
    # 11) Return result
    return randomDate

# 12) Call function and print result
print("Generated Random Date:", getRandomDate("1/1/2016", "12/12/2018"))