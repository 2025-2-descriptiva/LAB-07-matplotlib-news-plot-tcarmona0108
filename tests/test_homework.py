"""Autograding script."""

import os

from homework import pregunta_01 as pregunta


def test_01():
    """Test homework: si existe el archivo está  correcto, de lo contrario falla."""

    pregunta.pregunta_01()
    assert os.path.isfile("./files/plots/news.png")
