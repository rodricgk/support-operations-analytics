# Support Operations Analytics

Quanto tempo os chamados de TI levaram para ser resolvidos? Quantos continuavam pendentes no fim de cada dia? Este projeto responde a essas perguntas com um histórico público de 141.712 eventos de 24.918 chamados. O relatório Power BI tem duas páginas, **Duração** e **Fila**.

| Indicador | Resultado |
| --- | ---: |
| Chamados elegíveis para a análise de duração | 23.362 |
| Mediana do tempo até a resolução informada | 22,10 h |
| P90 do tempo até a resolução informada | 381,55 h |
| Maior fila diária observada | 1.869 chamados |

[Relatório em PDF](power_bi/support-operations-analytics.pdf) · [Arquivo PBIX](power_bi/support-operations-analytics.pbix) · [Projeto PBIP](power_bi/support-operations-analytics.pbip) · [Roteiro de demonstração](docs/apresentacao-portfolio.md)

![Página Duração do relatório Power BI](docs/imagens/duracao.png)

## Como ler os resultados

A duração usa horas corridas até a resolução informada e atributos finais do chamado. As comparações mensais dependem do volume e dos casos resolvidos em cada mês. A base não permite medir cumprimento de SLA.

A fila usa uma fotografia ao fim de cada dia, com os atributos observados naquele momento. Os 1.869 pendentes foram observados em 16/03/2016, com idade mediana de 157,45 horas desde a abertura. O cartão mostra a última data elegível do período selecionado. Dias cobertos sem pendentes têm fila zero e idade mediana em branco. Dias sem cobertura ficam em branco.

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

Na reconciliação entre Python e PostgreSQL, passaram 14 testes e conferiram cinco checksums. A fila e sua idade foram conferidas em 710 resultados, de 355 dias em dois cenários. O [script de conferência da entrega](scripts/12_validar_entrega.py) reúne as principais verificações locais.

## Abrir o relatório Power BI

O [PBIX](power_bi/support-operations-analytics.pbix) contém os dados incorporados e pode ser aberto no Power BI Desktop. Para reproduzir a camada de dados do [PBIP](power_bi/support-operations-analytics.pbip), execute a etapa 11 e ajuste o parâmetro `PastaDados` para o caminho local de `data/processed/power_bi`. O relatório importa esses CSVs. O Supabase foi usado para modelagem e validação em PostgreSQL.

O PDF mostra Duração com todos os meses e Fila no intervalo de 01/01/2016 a 16/03/2016. As tabelas do PDF exibem apenas as linhas visíveis na exportação. As nove medidas DAX e as conferências do relatório estão no [guia do Power BI](docs/relatorio-power-bi.md).

![Página Fila do relatório Power BI](docs/imagens/fila.png)

## Fonte e licença

Amaral, C., Fantinato, M., & Peres, S. (2018). *Incident management process enriched event log*. UCI Machine Learning Repository. O CSV contém dados históricos públicos e anonimizados, com 36 colunas. A base é externa e está sob licença CC BY 4.0. [Fonte e DOI](https://doi.org/10.24432/C57S4H)

O código e a documentação do repositório estão sob a [licença MIT](LICENSE). O [diário de aprendizado](docs/diario.md) registra a evolução do projeto.
