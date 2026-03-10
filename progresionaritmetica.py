import pandas as pd


class ProgresionAritmetica:

    @staticmethod
    def verificar(lista_numeros):

        serie = pd.Series(lista_numeros)

        diferencias = serie.diff().dropna()

        return diferencias.nunique() == 1


numeros = [2, 4, 6, 8, 10]

resultado = ProgresionAritmetica.verificar(numeros)

if resultado:
    print("La lista es una progresión aritmética")
else:
    print("La lista NO es una progresión aritmética")