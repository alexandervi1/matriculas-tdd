import pytest
from matricula import CalculadoraMatricula


def test_descuento_20():
    calculadora = CalculadoraMatricula()
    resultado = calculadora.calcular(9.5)
    assert resultado == 400


def test_descuento_10():
    calculadora = CalculadoraMatricula()
    resultado = calculadora.calcular(8.5)
    assert resultado == 450


def test_sin_descuento():
    calculadora = CalculadoraMatricula()
    resultado = calculadora.calcular(7.5)
    assert resultado == 500


def test_promedio_superior_a_10():
    calculadora = CalculadoraMatricula()
    with pytest.raises(ValueError):
        calculadora.calcular(11)


def test_promedio_negativo():
    calculadora = CalculadoraMatricula()
    with pytest.raises(ValueError):
        calculadora.calcular(-1)


def test_limite_promedio_9():
    calculadora = CalculadoraMatricula()
    assert calculadora.calcular(9) == 400


def test_limite_promedio_8():
    calculadora = CalculadoraMatricula()
    assert calculadora.calcular(8) == 450


def test_limite_inferior():
    calculadora = CalculadoraMatricula()
    assert calculadora.calcular(0) == 500


def test_limite_superior():
    calculadora = CalculadoraMatricula()
    assert calculadora.calcular(10) == 400
