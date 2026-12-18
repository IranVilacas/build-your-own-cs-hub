import pytest

from logica import (
    busca_binaria,
    contar_vogais,
    eh_palindromo,
    fibonacci,
    fizzbuzz,
    two_sum,
)


def test_fizzbuzz_basico():
    assert fizzbuzz(5) == ["1", "2", "Fizz", "4", "Buzz"]
    assert fizzbuzz(15)[-1] == "FizzBuzz"
    assert fizzbuzz(0) == []


def test_palindromo_com_acentos_e_pontuacao():
    assert eh_palindromo("Socorram-me, subi no ônibus em Marrocos")
    assert eh_palindromo("arara")
    assert not eh_palindromo("python")


def test_two_sum():
    assert two_sum([2, 7, 11, 15], 9) == (0, 1)
    assert two_sum([3, 2, 4], 6) == (1, 2)
    assert two_sum([1, 2, 3], 99) is None


def test_contar_vogais():
    assert contar_vogais("programação") == 5
    assert contar_vogais("xyz") == 0
    assert contar_vogais("") == 0


def test_fibonacci():
    assert [fibonacci(n) for n in range(8)] == [0, 1, 1, 2, 3, 5, 8, 13]
    with pytest.raises(ValueError):
        fibonacci(-1)


def test_busca_binaria():
    dados = [1, 3, 5, 7, 9, 11]
    assert busca_binaria(dados, 7) == 3
    assert busca_binaria(dados, 1) == 0
    assert busca_binaria(dados, 4) == -1
    assert busca_binaria([], 1) == -1
