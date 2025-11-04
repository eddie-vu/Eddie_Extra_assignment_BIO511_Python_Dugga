import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt
import sys

#For this assignment load this dataset in command line: penguins
#Assignment 4.3 
input_file = sys.argv[1] #This take the name of the dataset specified in the command line
input_file2 = sys.argv[2] #X-axis
input_file3 = sys.argv[3] #Figure title
input_file4 = sys.argv[4] #Name of the saved plot

def hist_plot(data, data2, data3):
    df = sns.load_dataset(data) #Load the dataset from Seaborn to this variable, need to specify the datset in Command line
    mod_ds = df.dropna() #Remove any rows with missing values, store it into this new variable
    #wanted_value = mod_ds["flipper_length_mm"] #Store the values of column flipper_length_mm in this variable 
    plt.hist(mod_ds[data2]) #Plot a histogram the values, to change bins put bins=number_bins after wanted_value
    plt.xlabel(data2) #Name of x-axis
    plt.ylabel("Abundance") #Name of y-axis
    plt.title(data3) #Title of the plot
    plt.show() #Show the plot

def hist_plot_save(data4, data5, data6, data7): #Does the exact same thing as the previous except it only saves the plot
    df = sns.load_dataset(data4) #Load the dataset from Seaborn to this variable
    mod_ds = df.dropna() #Remove any rows with missing values, store it into this new variable
    #wanted_value = mod_ds["flipper_length_mm"]
    plt.hist(mod_ds[data5]) #Plot a histogram the values, to change bins put bins=number_bins after wanted_value
    plt.xlabel(data5) #Name of x-axis
    plt.ylabel("Abundace") #Name of y-axis
    plt.title(data6) #Title of the plot
    plt.savefig(data7, dpi=300) #Save the plot

hist_plot(input_file, input_file2, input_file3) #Shows the histogram for the dataset specified
hist_plot_save(input_file, input_file2, input_file3, input_file4) #Saves the histogram for the dataset specified