"""Testes dos desafios de lógica (src/logic_python), via pytest na raiz."""

import pytest

from logic_python import (
    binary_search,
    busca_binaria,
    contar_vogais,
    count_vowels,
    eh_palindromo,
    fibonacci,
    fizzbuzz,
    is_palindrome,
    two_sum,
)
from logic_python.challenges import fizzbuzz as fizzbuzz_modulo
from src.logic_python.challenges import is_valid_parentheses, moving_average


def test_fizzbuzz_basico():
    assert fizzbuzz(5) == ["1", "2", "Fizz", "4", "Buzz"]
    assert fizzbuzz(15)[-1] == "FizzBuzz"
    assert fizzbuzz(0) == []
    assert fizzbuzz_modulo(3) == ["1", "2", "Fizz"]


def test_palindromo_com_acentos_e_pontuacao():
    assert eh_palindromo("Socorram-me, subi no ônibus em Marrocos")
    assert is_palindrome("arara")
    assert not eh_palindromo("python")


def test_two_sum():
    assert two_sum([2, 7, 11, 15], 9) == (0, 1)
    assert two_sum([3, 2, 4], 6) == (1, 2)
    assert two_sum([1, 2, 3], 99) is None


def test_contar_vogais_e_alias():
    assert contar_vogais("programação") == 5
    assert count_vowels("xyz") == 0
    assert contar_vogais("") == 0


def test_fibonacci():
    assert [fibonacci(n) for n in range(8)] == [0, 1, 1, 2, 3, 5, 8, 13]
    with pytest.raises(ValueError):
        fibonacci(-1)


def test_busca_binaria_e_alias():
    dados = [1, 3, 5, 7, 9, 11]
    assert busca_binaria(dados, 7) == 3
    assert binary_search(dados, 1) == 0
    assert busca_binaria(dados, 4) == -1
    assert binary_search([], 1) == -1


@pytest.mark.parametrize(
    "expression,expected",
    [("()", True), ("{[()]}", True), ("([)]", False), ("(((", False), ("", True)],
)
def test_is_valid_parentheses(expression, expected):
    assert is_valid_parentheses(expression) is expected


def test_moving_average():
    assert moving_average([10, 20, 30, 40], 2) == [15, 25, 35]
    assert moving_average([10, 20], 5) == []


def test_moving_average_janela_invalida():
    with pytest.raises(ValueError):
        moving_average([10, 20, 30], 0)
