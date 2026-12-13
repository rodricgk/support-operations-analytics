import unittest
from importlib import import_module
import pandas as pd

fila = import_module("scripts.10_idade_fila_diaria")


class Modelo(unittest.TestCase):
    def test_limites(self):
        fila.testar_limites()

    def test_integridade(self):
        dias = pd.DataFrame({"data": pd.date_range("2020-01-01", periods=3)})
        foto = pd.DataFrame(dict(data=dias.data[:1], number="INC1", classe_estado="pendente",
                                 idade_valida=True, sinalizado_temporal=False))
        fila.validar_modelo(foto, dias)
        for coluna, valor in [("number", None), ("classe_estado", "erro"), ("sinalizado_temporal", 1)]:
            with self.subTest(coluna=coluna), self.assertRaises(ValueError):
                fila.validar_modelo(foto.assign(**{coluna: valor}), dias)
        for calendario in [dias.iloc[:0], dias.iloc[::-1], dias.drop(1)]:
            with self.assertRaises(ValueError):
                fila.validar_modelo(foto, calendario)
