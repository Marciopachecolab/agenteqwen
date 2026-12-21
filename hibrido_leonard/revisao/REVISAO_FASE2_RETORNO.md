# Fase 2 da retomada: revisão interrompida para decisões

## Resultado

A proteção está íntegra, mas as fichas e a avaliação históricas ainda não
atendem ao pedido atual. A Fase 2 foi iniciada após a aprovação da Fase 1 e
fica pendente. Não é correto declarar os alvos revisados ou iniciar a Fase 3.

Não foram alterados motor, fichas, curadorias, métricas, metas ou hashes
congelados. O novo verificador apenas identifica divergências e registra uma
auditoria. Não executa os motores nem avalia validação, dev ou test.

## Evidências executadas

Dentro de hibrido_leonard, com o Python do venv:

```powershell
rtk C:/Users/marci/Desktop/venv/Scripts/python.exe -X utf8 -B revisao/verificar_contrato_fase2.py
```

Saída essencial, código 1 esperado enquanto os bloqueios existirem:

```text
construcao_palavras: 24
formas_guardadas: 347
finais_com_alvo: 23
formas_excluidas_por_duvida: 5
quantidades_incertas_construcao: 16
palavras_com_quantidade_incerta: 13
validacao_fichas: 65
validacao_medidas_historicas: 64
contaminadas_no_congelado: 41
contaminadas_com_overlay: 52
sem_marca_nas_duas_listas: 13
analogicas_com_alvo_moderno: 4
congelados iguais: 7
```

Foram apontados sete bloqueios: finais incompletos, meta histórica diferente,
cinco formas excluídas, denominador reduzido, quantidades incertas preenchidas
como breves, marcas de contaminação separadas e alvos modernos de formas
refeitas por analogia.

Registro preservado:
[auditoria em JSON](../medicoes/auditoria_contrato_fase2_20261220T112929394560Z.json).
Esse registro contém totais, não previsões individuais da validação.

```powershell
rtk C:/Users/marci/Desktop/venv/Scripts/python.exe -X utf8 -B -m pytest tests/test_congelamento.py tests/test_avaliacao.py -q -p no:cacheprovider --basetemp=protecao/temporarios/fase2_revisao_20261220
```

```text
22 passed in 0.95s
```

Esses testes verificam a preservação dos congelados e o comportamento da
métrica histórica em cadeias de teste. Passar não demonstra que essa métrica
é a exigida no pedido atual. Não foi executado `pytest metas`: ele contém
um teste que avaliaria novamente a validação.

## Antes e depois desta revisão

| Item | Registro anterior | Situação nesta revisão |
|---|---|---|
| Meta final no pedido | 20/24 | Mantida; nenhum rebaixamento |
| Teste histórico de finais | 19/23 | Divergência identificada; teste preservado |
| Alvos finais disponíveis | 23 | 23; AMATUM segue INCERTO |
| Cinco formas intermediárias duvidosas | Excluídas | Exclusão exposta; sem alteração silenciosa |
| Percentual principal histórico | Acertos / (acertos + erros) | Denominador reduzido identificado; nenhuma troca de métrica |
| Quantidades ainda desconhecidas | 16 em 13 palavras, preenchidas como breves na entrada | INCERTO explicitado no relatório; entrada não alterada |
| Contaminação no arquivo congelado | 41/65 | União com registro posterior: 52/65 |
| Restantes sem marca | Pareciam 24 | São 13; ainda não certificadas como limpas |
| Validação histórica | 64/65 avaliáveis | Preservada; não executada novamente |
| Alvos marcados como refeitos por analogia | Quatro usam formas modernas | Não atendem automaticamente ao alvo fonético solicitado |

Não houve nova medição de acertos. Os 2/23 finais e 67/320 intermediárias
continuam apenas a linha de referência histórica reproduzida na Fase 0.

## Alvos entregues para revisão

A [tabela de alvos desta retomada](ALVOS_FASE2_RETORNO_20261220.md) contém:

- as 24 palavras de construção, páginas e finais históricos;
- as cinco formas excluídas por dúvida;
- as 16 quantidades incertas e o preenchimento usado pelo motor;
- as 65 fichas de validação, com alvos históricos e união das marcas conhecidas.

As tabelas não aprovam os alvos e não exibem erros individuais da validação.
Foram conferidos nesta rodada os trechos trabalhados de SACRAMENTUM,
MANDUCARE, AMATUM, POTET, SAPIATIS, CIVITATEM e CONSILIUM. A reconferência
das demais transcrições permanece pendente. Não completar lacunas pelo resultado
do motor nem por palavras reservadas.

## Decisões que precisam de fonte ou esclarecimento

### 1. Finais e quantidades latinas

AMATUM, cap. 9, pp. 115–116, tem na skill um percurso que termina em
`[amę́]`, nos séculos IX–XI. O comentário diz que aimé é posterior e refeito
por analogia. Isso não sustenta atribuir automaticamente uma forma francesa
moderna nem reduzir a meta. É necessário confirmar no livro qual alvo deve
valer para essa ficha; até lá, manter INCERTO e a meta 20/24.

O cadastro também tem 16 quantidades sem fonte em 13 palavras de construção.
Por exemplo, a quantidade de e em SACRAMENTUM (pp. 21–22) está incerta,
mas `forma_motor` a escreve como breve. O mesmo ocorre com u final de
AMATUM e e final de POTET. A lista completa está na tabela de revisão.
Uma breve presumida não pode ser apresentada como quantidade confirmada.

**Pergunta:** pode conferir os alvos/quantidades na fonte e indicar os valores
com página? Quando a fonte não permitir decidir, o valor deve continuar INCERTO,
sem preenchimento silencioso por breve.

### 2. Timbre dos finais átonos

O padrão desta retomada é e/o finais átonos sem marca de timbre. Entretanto,
a skill registra, por exemplo, `[sayramẹ́ntọ]` em SACRAMENTUM (pp. 21–22)
e `[sapțšátẹs]` em SAPIATIS (pp. 160–161). A D-4 histórica preserva essas
marcas quando provêm de ŭ e ĭ, distinguindo-as de e/o já escritos sem marca.

Não foi alterada a escolha atual do usuário. O conflito precisa ser resolvido
como convenção geral de apresentação, preservando a transcrição literal e a
origem dos segmentos, e não como exceção inventada para cada palavra.

**Pergunta:** a retirada de timbre deve alcançar também ọ/ẹ provenientes de
ŭ/ĭ nesses finais, apenas na escrita apresentada e comparada, mantendo a
informação interna e a transcrição literal da fonte?

### 3. Cinco transcrições intermediárias

MANDUCARE, pp. 107–108, contém três grafias cuja tônica/glide precisa ser
conferida: `[mandži̯ę́re]`, `[mandžị́ęr]`, `[mãndžị́ęr]`.
CIVITATEM, pp. 184–185, contém `[țsiftáęδə]` e `[țsiftę̄́δə]`, com o
e central final que motivou a exclusão histórica. Nenhuma correção foi inferida.

**Pergunta:** o livro traz essas cinco formas assim? Se houver erro na skill,
informar a transcrição do livro e a página. Enquanto isso, elas permanecem
pendentes e sua exclusão não pode tornar-se uma aprovação da meta de 80%.

### 4. Validação e palavras refeitas por analogia

Os alvos históricos de PRECARE (pp. 67–68) e NEGARE (pp. 57–58) usam prier
e nier modernos. O pedido exige o resultado fonético da fonte, antes da
reforma por analogia. Também há marca de analogia em CORRUPTIATUS
(pp. 146–148) e PREHENSIONEM (pp. 187–188), que precisam da mesma revisão.
Foram consultados apenas seus metadados/alvos históricos, não erros do motor.

**Pergunta:** pode confirmar os resultados fonéticos indicados nessas páginas?
Não proponho aproveitar os erros da validação para escolhê-los. Uma eventual
correção precisa de decisão e hash próprios; a medição antiga permanece como
histórico e não será repetida automaticamente.

## Contaminação: limite do que foi demonstrado

A união de 41 marcas com as 11 registradas depois resulta em 52. É uma
contagem documental, não uma nova medida de qualidade. Não garante que as 13
restantes sejam independentes: o gerador histórico trata a presença nos
capítulos como informação separada e não demonstra, sozinho, o critério de
“apareceu numa derivação dos capítulos” exigido no pedido.

O escopo desta parada não inclui ler novas derivações de validação para
construir regras. A revisão de contaminação deve prosseguir com critérios e
proveniência claros, preservando os arquivos congelados e sem abrir previsões.

## Integridade e retomada

Os sete congelados coincidem com os hashes registrados. A proteção inicial
confirmou 755 arquivos, 0 links e branch/HEAD/stash iguais. O espaço livre
medido foi 27.249.414.144 bytes, acima do limite de parada de 5 GB.

**Medido:** contagens e verificações acima. **Estimado:** nenhum novo valor.
**Não verificado:** livro original, revisão completa das 24 transcrições,
alvos fonéticos corrigidos e independência das 13 fichas sem marca.

Próximo passo: receber as decisões e as transcrições da fonte. Continuar a
Fase 2, sem avançar para a Fase 3. Não registrar “Fase 2 concluída” enquanto
essas pendências impedirem o aceite.
