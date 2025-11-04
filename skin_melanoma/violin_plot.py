import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt
import sys

input_data = sys.argv[1] #This will take the data file name from the command line, put the full path for it to work
input_data2 = sys.argv[2] #First column name (X-axis)
input_data3 = sys.argv[3] #Second column name (Y-axis)
input_data4 = sys.argv[4] #Figure title name (Without any changes)
input_data5 = sys.argv[5] #Figure title name (With changes)

#Used df.dropna(), no changes seen -> no rows with no data
def mod_violin(data, data2, data3, data4):
    df = pd.read_csv(data) #Turn the CSV into a pandas dataframe
    df_x = df[df[data2] == "X"] #Store the chromosome that is X
    df_num = df[df[data2] != "X"] #Store the chromosome that is numerical
    df_num[data2] = pd.to_numeric(df_num[data2]) #Turn the string numbers in the numerical only, into numerical    
    df_num.sort_values(data2, inplace=True) #Sort the values of the chromosomes numerically, inplace = True tells pandas to change the order in our dataframe
    df = pd.concat([df_num, df_x], ignore_index=True) #Stack the values of df_num and df_x on each other in our dataframe, ignore_index tells pandas to ignore the seperate (df_nums and df_x) dataframes row numbers 
    #print(df.to_string())
    sns.violinplot(x=data2, y=data3, data=df) #Use these columns in the pd dataframe for the plot
    plt.xticks(rotation=45) #To see the values better, rotate the X-axis labels
    plt.xlabel(data2)
    plt.ylabel(data3)
    plt.title(data4)
    plt.show()
    #plt.savefig("Violinplot Numerical Order", dpi=300)

def initial_violin(data5, data6, data7, data8):
    df = pd.read_csv(data5) 
    sns.violinplot(x=data6, y=data7, data=df)
    plt.xlabel(data6)
    plt.ylabel(data7)
    plt.title(data8)
    #plt.show()
    plt.savefig("Initial_violinplot.png", dpi=300)
    plt.close() #Properly close the figure before exiting the function

initial_violin(input_data, input_data2, input_data3, input_data4)
mod_violin(input_data, input_data2, input_data3, input_data5)