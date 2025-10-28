"""
Escriba el codigo que ejecute la accion solicitada en cada pregunta.
"""

# pylint: disable=import-outside-toplevel


def pregunta_01():
    """
    Siga las instrucciones del video https://youtu.be/qVdwpxG_JpE para
    generar el archivo `files/plots/news.png`.

    Un ejemplo de la grafica final esta ubicado en la raíz de
    este repo.

    El gráfico debe salvarse al archivo `files/plots/news.png`.

    """
    import pandas as pd
    import matplotlib.pyplot as plt
    import os

    colors = {"Television": 'dimgray', "Newspaper": 'dimgray', "Internet": 'tab:orange', "Radio": 'dimgray'}
    zorder = {"Television": 1, "Newspaper": 1, "Internet": 2, "Radio": 1}   
    linewidth = {"Television": 1, "Newspaper": 1, "Internet": 3, "Radio": 1}


    df = pd.read_csv('./files/input/news.csv', index_col=0)
    for col in df.columns:
        plt.plot(df[col], label=col, color=colors[col], zorder=zorder[col], linewidth=linewidth[col])

    plt.title('News Data Over Time', fontsize=16)
    plt.gca().spines['top'].set_visible(False)
    plt.gca().spines['right'].set_visible(False)
    plt.gca().spines['left'].set_visible(False)
    plt.gca().axes.get_yaxis().set_visible(False)

    for col in df.columns:
        first_year = df.index[0]
        plt.scatter(x=first_year, y=df[col][first_year], color=colors[col], zorder=zorder[col], s=50)

        plt.text(first_year - 0.3, df[col][first_year], col + " " + str(df[col][first_year]) + "%", va='center', ha='right', fontsize=10, color=colors[col])

        last_year = df.index[-1]
        plt.scatter(x=last_year, y=df[col][last_year], color=colors[col], zorder=zorder[col], s=50)
        plt.text(last_year + 0.3, df[col][last_year], str(df[col][last_year]) + "%", va='center', ha='left', fontsize=10, color=colors[col])

    # ensure the output directory exists before saving
    os.makedirs('./files/plots', exist_ok=True)
    plt.savefig('./files/plots/news.png', bbox_inches='tight', dpi=300)
    return plt.show()

pregunta_01()