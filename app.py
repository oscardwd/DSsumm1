# import modules
import pandas as pd
import numpy as np
import requests
import seaborn as sns
import matplotlib.pyplot as plt
from shiny import App, ui, render, reactive
import os 


appui = ui.page_fluid( # creating ui
    ui.h1("Attendance Rate"),  # giving page a title
    ui.output_plot("attendplot") # specifying output plot
)


def server(input, output, session):
        @render.plot
        def attendplot():
                df = pd.read_csv("rates.csv") # read csv
                fig, ax = plt.subplots(figsize=(10, 6)) # specifying figure size
                ax = sns.lineplot(df, x="Date", y="Has Attended") # creating lineplot
                ax.set(ylabel='Attendance Rate (%)') # setting labels
                plt.xticks(rotation=90) # rotating labels
                plt.grid(True) # adding grid
                return fig


app = App(appui, server)