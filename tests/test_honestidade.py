"""
Honestidade do assistente sem chamar a IA de verdade (roda em todo CI).

Garante duas coisas:
1. Perguntas sobre uma tecnologia que não está no portfólio chegam ao modelo
   (não são capturadas por um atalho de resposta fixa).
2. Qualquer modelo escolhido recebe o mesmo prompt, com a regra de só usar os dados
   do conhecimento.py e admitir quando a informação não existe.
O teste com modelos reais fica em tests/eval/.
"""

import json
import os

import pytest

os.environ.pop("GROQ_API_KEY", None)

from app import assistente, conhecimento  # noqa: E402

TECNOLOGIAS_FORA = ["Kubernetes", "Rust", "Angular", "Elixir", "Kotlin", "AWS Lambda"]
PERGUNTAS = [
    "Ele sabe {t}?",
    "O Gabriel sabe {t}",
    "Gabriel conhece {t}?",
    "Ele usa a tecnologia {t}",
    "Qual o nível dele em {t}?",
    "Does Gabriel know {t}?",
]


def test_tecnologias_de_teste_realmente_nao_estao_no_conhecimento():
    texto = conhecimento.PERFIL.lower()
    for t in TECNOLOGIAS_FORA:
        assert t.lower() not in texto, f"{t} está no conhecimento.py: escolha outra tecnologia para o teste"


@pytest.mark.parametrize("pergunta", PERGUNTAS)
@pytest.mark.parametrize("tecnologia", TECNOLOGIAS_FORA)
def test_pergunta_sobre_tecnologia_desconhecida_vai_para_o_modelo(pergunta, tecnologia):
    assert assistente.atalho(pergunta.format(t=tecnologia)) is None


def test_prompt_tem_a_regra_de_admitir_falta_de_informacao():
    p = assistente.PROMPT_SISTEMA
    assert "Use SOMENTE as informações abaixo" in p
    assert "tecnologias" in p and "Se não tiver a informação" in p
    assert conhecimento.PERFIL in p


class _ClienteFalso:
    """Imita o cliente Groq: guarda o que recebeu e devolve uma resposta honesta."""

    def __init__(self, disponiveis):
        self.recebido = []
        cliente = self

        class _Models:
            def list(self):
                return type("L", (), {"data": [type("M", (), {"id": m}) for m in disponiveis]})

        class _Completions:
            def create(self, **kw):
                cliente.recebido.append(kw)
                conteudo = json.dumps({"resposta": "Isso não aparece nas informações que tenho.", "eh_vaga": False})
                msg = type("Msg", (), {"content": conteudo})
                return type("Saida", (), {"choices": [type("C", (), {"message": msg, "finish_reason": "stop"})]})

        self.models = _Models()
        self.chat = type("Chat", (), {"completions": _Completions()})


@pytest.mark.parametrize("indisponiveis", [0, 1, 2, 3])
def test_troca_de_modelo_mantem_o_mesmo_prompt(monkeypatch, indisponiveis):
    """Se os primeiros modelos saem do ar, o próximo da lista é usado, com o mesmo prompt."""
    disponiveis = assistente.MODELOS_PREFERIDOS[indisponiveis:]
    falso = _ClienteFalso(disponiveis)
    monkeypatch.setattr(assistente, "_cliente_groq", lambda: falso)
    monkeypatch.setattr(assistente, "_modelos_disponiveis", None)
    monkeypatch.delenv("GROQ_MODEL", raising=False)

    r = assistente.responder_com_ia([], "Ele sabe Kubernetes?")

    assert r is not None and r.extras["modelo"] == disponiveis[0]
    sistema = falso.recebido[0]["messages"][0]
    assert sistema["role"] == "system" and sistema["content"] == assistente.PROMPT_SISTEMA
