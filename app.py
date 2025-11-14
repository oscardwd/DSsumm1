import pandas as pd
import numpy as np
import requests
import seaborn as sns
import matplotlib.pyplot as plt
from shiny import App, ui, render, reactive
import os

appui = ui.page_fluid(
    ui.h1("Attendance Rate"),
    ui.output_plot("attendplot")
)


def server(input, output, session):
        @render.plot
        def attendplot():
                df = pd.read_csv("rates.csv")
                fig, ax = plt.subplots(figsize=(10, 6))
                ax = sns.lineplot(df, x="Date", y="Has Attended")
                ax.set(ylabel='Attendance Rate (%)')
                plt.xticks(rotation=90)
                plt.grid(True)
                return fig


app = App(appui, server)