from collections import namedtuple
from functools import reduce

ALIQUOTA_PADRAO = 0.25
ALIQUOTAS = {
    "cesta_basica": 0.0,
    "reduzido": 0.10,
    "padrao": 0.25,
}

Item = namedtuple("Item", ["nome", "preco", "categoria", "quantidade"], defaults=[1])

def aliquota(categoria: str) -> float:
    if categoria not in ALIQUOTAS:
        raise ValueError(f"Categoria desconhecida: '{categoria}'.")
    return ALIQUOTAS[categoria]


def imposto_item(item: Item) -> float:
    aliq = aliquota(item.categoria)
    imposto_unitario = round(item.preco * aliq, 2)
    return round(imposto_unitario * item.quantidade, 2)


def total_impostos(itens: list[Item] | tuple[Item, ...]) -> float:
    impostos = map(imposto_item, itens)
    return round(sum(impostos), 2)


def total_compra(itens: list[Item] | tuple[Item, ...]) -> float:
    valores_brutos = map(lambda it: it.preco * it.quantidade, itens)
    return round(sum(valores_brutos) + total_impostos(itens), 2)


def filtrar_por_categoria(
    itens: list[Item] | tuple[Item, ...],
    categoria: str,
) -> list[Item]:
    return list(filter(lambda it: it.categoria == categoria, itens))


def ordenar_por_preco(
    itens: list[Item] | tuple[Item, ...],
    decrescente: bool = False,
) -> list[Item]:
    return sorted(list(itens), key=lambda it: it.preco, reverse=decrescente)


def economia_total(itens: list[Item] | tuple[Item, ...]) -> float:
    hipotetico = sum(
        map(lambda it: round(it.preco * ALIQUOTA_PADRAO, 2) * it.quantidade, itens)
    )
    return round(hipotetico - total_impostos(itens), 2)


def criar_calculadora(aliquota_padrao: float):
    if aliquota_padrao < 0:
        raise ValueError("A alíquota padrão não pode ser negativa.")

    tabela = {
        "cesta_basica": 0.0,
        "reduzido": round(aliquota_padrao * 0.40, 6),
        "padrao": aliquota_padrao,
    }

    def calcular(item: Item) -> float:
        if item.categoria not in tabela:
            raise ValueError(f"Categoria desconhecida: '{item.categoria}'.")
        imposto_unitario = round(item.preco * tabela[item.categoria], 2)
        return round(imposto_unitario * item.quantidade, 2)

    return calcular


def compor(*funcoes):
    def identidade(x):
        return x

    if not funcoes:
        return identidade

    return reduce(lambda acc, f: lambda x: acc(f(x)), funcoes)


def gerar_relatorio(itens: list[Item] | tuple[Item, ...]) -> dict:
    categorias = ("cesta_basica", "reduzido", "padrao")

    def valor_final_categoria(cat: str) -> float:
        sub_itens = filtrar_por_categoria(itens, cat)
        bruto = sum(map(lambda it: it.preco * it.quantidade, sub_itens))
        imp = total_impostos(sub_itens)
        return round(bruto + imp, 2)

    por_categoria = {
        cat: valor_final_categoria(cat)
        for cat in categorias
    }

    return {
        "por_categoria": por_categoria,
        "total_impostos": total_impostos(itens),
        "total": total_compra(itens),
        "economia": economia_total(itens),
    }
