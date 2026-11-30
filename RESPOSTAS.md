# Respostas — Reflexão sobre os paradigmas

**Nome:** MURILO DA SILVA CORDEIRO
**Matrícula:** 2529347

## 1. Orientação a objetos
Quais foram as vantagens e as dificuldades de resolver o problema com classes (semanas 1 e 2)?

A maior vantagem foi organizar o código de um jeito parecido com a vida real: criei um modelo para cada tipo de produto e um carrinho que guarda e soma esses produtos. Além disso, deu para proteger os dados logo na entrada, impedindo preços negativos ou quantidades inválidas. A dificuldade foi ter mais trabalho para montar toda a estrutura de classes.

## 2. Programação funcional
Quais foram as vantagens e as dificuldades de resolver o problema com funções puras, sem classes e sem laços (semanas 3 e 4)?

A vantagem foi deixar o código mais direto, porque cada função recebe os dados, faz a conta e devolve um resultado novo sem bagunçar ou modificar a lista original. Também ficou fácil juntar pequenas funções para montar o relatório final. A dificuldade foi ter que pensar de um jeito para resolver tudo sem usar repetições

## 3. Comparação
Se o governo criasse uma nova categoria de produto (por exemplo, "redução de 30%"), o que você precisaria mudar em cada versão? Qual delas seria mais fácil de alterar? Por quê?

Na versão com classes, seria preciso criar uma nova classe inteira para representar esse novo tipo de produto e definir a regra de imposto dela. Na versão funcional, bastaria adicionar o nome e o valor da nova taxa na tabela de alíquotas e atualizar o relatório. A versão funcional seria mais fácil de alterar porque a mudança é apenas adicionar um dado novo em uma lista/tabela, sem precisar criar uma nova estrutura no código.

## 4. Alíquota zero
Explique, com suas palavras, por que um produto da cesta básica ainda executa o método `imposto()` em vez de "pular" o cálculo.

Porque ter alíquota zero não significa que o imposto não existe, e sim que a conta é feita normalmente usando o valor 0%, dando R$ 0,00 como resultado. Na lei, essa diferença permite que o supermercado mantenha os créditos de impostos pagos antes e não repasse custos escondidos para o cliente. No código, fazer todos os produtos passarem pelo cálculo `imposto()` mantém o sistema padronizado, sem precisar criar exceções separadas para a cesta básica.