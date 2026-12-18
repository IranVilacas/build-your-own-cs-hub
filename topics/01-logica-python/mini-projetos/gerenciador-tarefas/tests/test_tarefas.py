import pytest

from tarefas import GerenciadorTarefas


def test_adicionar_e_listar():
    g = GerenciadorTarefas()
    g.adicionar("estudar pytest")
    g.adicionar("fazer prova de construção")
    assert [t.titulo for t in g.listar()] == ["estudar pytest", "fazer prova de construção"]


def test_concluir_e_filtrar_pendentes():
    g = GerenciadorTarefas()
    t1 = g.adicionar("a")
    g.adicionar("b")
    g.concluir(t1.id)
    assert [t.titulo for t in g.listar(apenas_pendentes=True)] == ["b"]


def test_erros():
    g = GerenciadorTarefas()
    with pytest.raises(ValueError):
        g.adicionar("   ")
    with pytest.raises(KeyError):
        g.concluir(999)
    with pytest.raises(KeyError):
        g.remover(999)
