# hibrido_leonard

Repositório privado: [Marciopachecolab/hibrido_leonard](https://github.com/Marciopachecolab/hibrido_leonard).
É necessário acesso à conta ou permissão no repositório para abrir o link.

## Para entender os resultados e o tempo de uso

Comece pelo [guia de resultados e desempenho](GUIA_RESULTADOS_E_DESEMPENHO.md).
Consulte também as [definições dos agentes](DEFINICOES_DOS_AGENTES.md), que
explicam quem escolhe, escreve, verifica, encerra e avalia em cada arquitetura.
Ele explica, sem exigir formação em Linguística, o que o sistema entrega,
o significado de recall e precisão e as diferenças entre só código, Loop 6,
Qwen 8b/14b local e Colab. Cada número indica se foi medido ou permanece desconhecido.

O motor atual consulta somente código: escolher um Qwen não é uma opção já
implementada. Nas fichas históricas de Léonard, acertou 2/23 finais avaliados
e 67/320 intermediárias. Esses números não são o recall 0,47 do motor original
no dev do concurso. Os alvos e as métricas são diferentes.

## Propósito e estado

O objetivo é derivar uma palavra latina até o francês moderno, século a século,
seguindo Monique Léonard (*Exercices de phonétique historique*), com o código
decidindo e escrevendo cada forma. A implementação atual usa palavras cadastradas
e registra formas, regras, períodos e responsável. A página da fonte ainda não
é um campo de cada passo. O modelo de linguagem não participa da consulta atual.

Estado: há implementação histórica até a Fase 4, bloco A. Na retomada de
2026-12-20, a Fase 0 foi aprovada e a Fase 1 revisou a proteção e os documentos.
As fases seguintes dependem de nova aprovação. Veja `ESTADO.md` e `DECISOES.md` D-16.

Este sistema é separado da V3 e da V4 descritas no ADR 0001. As métricas e os
alvos históricos ainda precisam da revisão prevista na Fase 2 da retomada.

## Conferir que nada fora desta pasta mudou

```
python -X utf8 -B protecao/integridade.py verificar
```

Responde `OK` ou lista o que mudou (alterado, sumiu, novo, link, branch, HEAD, stash) e sai com código 1.
O manifesto original é preservado. No repositório principal, o verificador usa
somente `git status` e `git log`, com atualização opcional do índice desativada.
A exceção de proprietário (`safe.directory`) vale somente para o caminho
verificado e durante a chamada; nenhuma configuração Git é gravada.

## Rodar os testes

Use `C:\Users\marci\Desktop\venv\Scripts\python.exe`, sempre com `-X utf8 -B`.
Dentro desta pasta, para verificar a proteção e o congelamento:

```
python -X utf8 -B -m pytest tests/test_integridade.py tests/test_congelamento.py -q -p no:cacheprovider --basetemp=protecao/temporarios/<nome-novo>
```

Substitua `<nome-novo>` por um nome ainda inexistente em cada execução. Assim,
os testes temporários ficam nesta pasta. A validação, o dev e o test não fazem
parte desse comando. Não execute `pytest metas` sem revisar seus efeitos:
há teste que pode medir a validação.

As decisões e os motivos ficam em `DECISOES.md`. A Fase 1 foi aprovada;
a revisão da Fase 2 está [pendente de decisões de fonte](revisao/REVISAO_FASE2_RETORNO.md).
Confira a [tabela de alvos](revisao/ALVOS_FASE2_RETORNO_20261220.md).
Não iniciar a Fase 3 enquanto essas pendências não forem resolvidas.
