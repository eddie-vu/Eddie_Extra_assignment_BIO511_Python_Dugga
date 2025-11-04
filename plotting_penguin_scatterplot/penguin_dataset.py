import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt
import sys

#For this assignment load this dataset in command line: penguins
#Assignment 4.1 and 4.2 
input_file = sys.argv[1] #This will take the name of dataset written after python file_name,
input_file2 = sys.argv[2] #Column one (X-axis)
input_file3 = sys.argv[3] #Column two (Y-axis)
input_file4 = sys.argv[4] #Figure title

def sct_plot(data, data2, data3, data4):
    ds = sns.load_dataset(data) #Load the dataset from Seaborn to this variable, need to specify the datset in Command line
    mod_ds = ds.dropna() #Remove any rows with missing values, store it into this new variable
    #x_value = mod_ds["flipper_length_mm"] #Store the values of column flipper_length_mm in this variable 
    #y_value = mod_ds["body_mass_g"] #Store the values of column body_mass_g in this variable
    plt.scatter(mod_ds[data2], mod_ds[data3]) #Plot a scatterplot with the x and y values
    plt.xlabel(data2) #Name of x-axis
    plt.ylabel(data3) #Name of y-axis
    plt.title(data4) #Title of the plot
    plt.show() #Show the plot

def sct_plot_save(data5, data6, data7, data8): #Does the exact same thing as the previous 
    ds = sns.load_dataset(data5) #Load the dataset from Seaborn to this variable
    mod_ds = ds.dropna() #Remove any rows with missing values, store it into this new variable
    #x_value = mod_ds["flipper_length_mm"]
    #y_value = mod_ds["body_mass_g"]
    plt.scatter(mod_ds[data6], mod_ds[data7])
    plt.xlabel(data6)
    plt.ylabel(data7)
    plt.title(data8)
    plt.savefig("matplotlib_scatter.png", dpi=300) #Save the plot

sct_plot(input_file, input_file2, input_file3, input_file4) #Shows the scatterplot for the dataset specified
sct_plot_save(input_file, input_file2, input_file3, input_file4) #Saves the scatterplot for the dataset specified