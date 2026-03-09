class ExcecaoAplicacao(Exception):
    def __init__(self, mensagem: str, codigo_status: int = 400) -> None:
        super().__init__(mensagem)
        self.mensagem = mensagem
        self.codigo_status = codigo_status


class ExcecaoNaoEncontrado(ExcecaoAplicacao):
    def __init__(self, mensagem: str = "Recurso não encontrado") -> None:
        super().__init__(mensagem=mensagem, codigo_status=404)


class ExcecaoConflito(ExcecaoAplicacao):
    def __init__(self, mensagem: str = "Conflito de recurso") -> None:
        super().__init__(mensagem=mensagem, codigo_status=409)


class ExcecaoRequisicaoInvalida(ExcecaoAplicacao):
    def __init__(self, mensagem: str = "Requisição inválida") -> None:
        super().__init__(mensagem=mensagem, codigo_status=400)
