"""Gerenciador de tarefas em memória (mini-projeto do tópico 01)."""
from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class Tarefa:
    id: int
    titulo: str
    concluida: bool = False


@dataclass
class GerenciadorTarefas:
    _tarefas: list[Tarefa] = field(default_factory=list)
    _proximo_id: int = 1

    def adicionar(self, titulo: str) -> Tarefa:
        titulo = titulo.strip()
        if not titulo:
            raise ValueError("título não pode ser vazio")
        tarefa = Tarefa(id=self._proximo_id, titulo=titulo)
        self._proximo_id += 1
        self._tarefas.append(tarefa)
        return tarefa

    def listar(self, apenas_pendentes: bool = False) -> list[Tarefa]:
        if apenas_pendentes:
            return [t for t in self._tarefas if not t.concluida]
        return list(self._tarefas)

    def concluir(self, tarefa_id: int) -> Tarefa:
        for tarefa in self._tarefas:
            if tarefa.id == tarefa_id:
                tarefa.concluida = True
                return tarefa
        raise KeyError(f"tarefa {tarefa_id} não encontrada")

    def remover(self, tarefa_id: int) -> None:
        antes = len(self._tarefas)
        self._tarefas = [t for t in self._tarefas if t.id != tarefa_id]
        if len(self._tarefas) == antes:
            raise KeyError(f"tarefa {tarefa_id} não encontrada")
