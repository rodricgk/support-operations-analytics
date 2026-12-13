# Support Operations Analytics

Metade dos 23.362 chamados com duração válida levou até **22,10 horas** para chegar à resolução registrada. Já o percentil 90 ficou em **381,55 horas**, quase 16 dias. Essa distância ajuda a entender por que vale olhar também para os chamados que continuavam abertos ao fim de cada dia.

Reconstruí a fila a partir de 141.712 eventos de 24.918 chamados de TI. No Power BI, a página **Duração** acompanha os chamados resolvidos e a página **Fila** mostra o que ainda estava pendente em cada data.

| Indicador | Resultado |
| --- | ---: |
| Chamados elegíveis para a análise de duração | 23.362 |
| Mediana do tempo até a resolução informada | 22,10 h |
| P90 do tempo até a resolução informada | 381,55 h |
| Maior fila diária observada | 1.869 chamados |

[Relatório em PDF](power_bi/support-operations-analytics.pdf) · [Arquivo PBIX](power_bi/support-operations-analytics.pbix) · [Projeto PBIP](power_bi/support-operations-analytics.pbip) · [Roteiro de demonstração](docs/apresentacao-portfolio.md)

![Página Duração do relatório Power BI](docs/imagens/duracao.png)

## Como ler os resultados

Na página **Duração**, o relógio corre da abertura até a resolução informada, inclusive fora do expediente. Os filtros usam os atributos finais do chamado. Ao comparar meses, vale conferir quantos chamados foram resolvidos e que tipos de caso entraram na conta. A base não permite avaliar o cumprimento de SLA.

Na página **Fila**, cada chamado aparece com os atributos que tinha no fim daquele dia. O pico ocorreu em 16/03/2016, quando 1.869 chamados ainda estavam pendentes. Naquela data, a mediana do tempo desde a abertura era de 157,45 horas.

O cartão mostra a última data do período selecionado com dados disponíveis. Se não havia pendências, a fila aparece como zero e a idade mediana fica em branco. Se faltam dados para o dia, os dois campos ficam em branco.

[Regras de duração](docs/indicadores-duracao.md) · [Regras de fila e idade](docs/idade-fila.md) · [Dicionário de indicadores](docs/dicionario-indicadores.md)

## Preparar o ambiente

Baixe o ZIP da [UCI](https://archive.ics.uci.edu/dataset/498/incident+management+process+enriched+event+log) e extraia `incident_event_log.csv` para `data/raw/`. Mantenha o CSV original nessa pasta. O Git ignora os dados de entrada e os arquivos gerados em `data/processed/`.

Ambiente usado na análise: Python 3.14.5 e pandas 3.0.5. No Windows, execute os comandos abaixo na raiz do projeto.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe scripts/01_inspecionar_base.py
```

## Reproduzir a análise

Execute os scripts a partir da raiz do projeto com o Python do ambiente virtual.

| Etapa | Código | Documentação e evidência |
| --- | --- | --- |
| Inspecionar a ordem dos eventos e o contador de atualizações | [Histórico](scripts/02_verificar_historico.py) · [Contador](scripts/03_validar_contador.py) | [Diagnóstico](docs/qualidade-historico.md) · [Validação do contador](docs/validacao-contador.md) |
| Investigar inconsistências e comparar cenários de fila | [Investigação](scripts/04_investigar_inconsistencias.py) · [Comparação](scripts/05_comparar_fila.py) | [Inconsistências temporais](docs/investigacao-inconsistencias.md) · [Sensibilidade da fila](docs/sensibilidade-fila.md) |
| Gerar o modelo local a partir das etapas 04 e 05 | [Modelagem](scripts/06_modelar_tabelas.py) | [Tabelas e regras](docs/modelo-local.md) |
| Reconstruir e validar o modelo no PostgreSQL | [SQL de reconstrução](sql/03_gerar_fotografias.sql) · [Checksums locais](scripts/08_preparar_conferencia_integridade.py) | [Carga e reprodução no Supabase](docs/modelo-supabase.md) · [Resultados da validação](docs/validacao-supabase.json) |
| Recalcular e conferir a duração | [Python](scripts/09_indicadores_duracao.py) · [SQL](sql/04_indicadores_duracao.sql) · [Notebook](notebooks/09_indicadores_duracao.ipynb) | [Saída SQL](docs/duracao-sql.json) |
| Recalcular e conferir a idade da fila | [Python](scripts/10_idade_fila_diaria.py) · [SQL](sql/05_idade_fila_diaria.sql) · [Notebook](notebooks/10_idade_fila_diaria.ipynb) | [Saída SQL](docs/idade-fila-sql.json) |
| Preparar os CSVs do Power BI | [Exportação local](scripts/11_preparar_power_bi.py) | [Importação e relacionamentos](docs/modelo-power-bi.md) |

A etapa 05 lê os extratos da etapa 04. As etapas 09 e 10 comparam a saída local com os resultados SQL versionados. Há [notebooks de apoio](notebooks/) para a inspeção do histórico, o contador, as inconsistências e os cenários de fila.

Comparei os resultados do Python com os do PostgreSQL. Os 14 testes passaram e os cinco checksums coincidiram. Para a fila e sua idade, conferi 710 resultados, um para cada combinação de 355 dias e dois cenários. O [script de conferência da entrega](scripts/12_validar_entrega.py) reúne as principais verificações locais.

## Abrir o relatório Power BI

Para explorar o relatório, abra o [PBIX](power_bi/support-operations-analytics.pbix) no Power BI Desktop. Os dados já estão no arquivo.

Para reconstruir o [PBIP](power_bi/support-operations-analytics.pbip), execute a etapa 11 e ajuste `PastaDados` para o caminho local de `data/processed/power_bi`. O relatório lê os CSVs dessa pasta. Usei o Supabase para modelar e validar os dados em PostgreSQL.

O PDF mostra Duração com todos os meses e Fila no intervalo de 01/01/2016 a 16/03/2016. As tabelas do PDF exibem apenas as linhas visíveis na exportação. As nove medidas DAX e as conferências do relatório estão no [guia do Power BI](docs/relatorio-power-bi.md).

![Página Fila do relatório Power BI](docs/imagens/fila.png)

## Fonte e licença

Amaral, C., Fantinato, M., & Peres, S. (2018). *Incident management process enriched event log*. UCI Machine Learning Repository. O CSV contém dados históricos públicos e anonimizados, com 36 colunas. A base é externa e está sob licença CC BY 4.0. [Fonte e DOI](https://doi.org/10.24432/C57S4H)

O código e a documentação do repositório estão sob a [licença MIT](LICENSE). O [diário de aprendizado](docs/diario.md) registra a evolução do projeto.
