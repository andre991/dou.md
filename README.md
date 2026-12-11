# dou.md

DOU.md: o Diário Oficial da União em Markdown, organizado para ser lido por IAs.

Todas as matérias do DOU viram arquivos `.md`, um por matéria, com metadados em YAML no topo. A fonte é o XML
oficial da Imprensa Nacional, por um destes caminhos:

- [INLABS](https://inlabs.in.gov.br): um `.zip` por dia e seção. Precisa de conta gratuita, cadastrada nos
  secrets `INLABS_EMAIL` e `INLABS_SENHA` do repositório. Quando os secrets existem, é a fonte usada.
- [Base de Dados de Publicações do DOU](https://www.in.gov.br/acesso-a-informacao/dados-abertos/base-de-dados):
  um `.zip` por mês e seção, sem login (fora do ar desde a migração do site para o gov.br, dez/2026).

O andamento da migração está em **[PROGRESS.md](PROGRESS.md)**.

## Onde estão os dados

| O quê | Onde |
|---|---|
| Mês atual | Pasta [`dados/`](dados/), em `AAAA/MM/DD/<seção>/<idMateria>-<título>.md` (matérias longas divididas em partes ganham o `id` de cada parte no fim do nome) |
| Histórico completo | [Releases](../../releases): uma release por mês (`dou-AAAA-MM`), com um `.zip` de Markdown por dia e seção |
| Inventário (o que existe na fonte e o que já foi migrado) | [`estado/inventario.csv`](estado/inventario.csv) |

Um mês convertido tem cerca de 340 MB e 73 mil arquivos, e o histórico inteiro tem centenas de GB. Por isso só o
mês atual fica no git, e os meses anteriores ficam nas Releases.

**Período disponível:** o INLABS guarda só os últimos ~4 meses (em dez/2026, desde 11/08/2026). Os meses
anteriores dependem da volta da Base de Dados; quando ela voltar, o mapeamento os encontra sozinho.

## Formato de cada matéria

```markdown
---
id: "dou:12345678"
fonte: "dou"
categoria: "ato"
tipo: "Portaria"
titulo: "PORTARIA MF Nº 123, DE 26 DE NOVEMBRO DE 2026"
data: "2026-11-27"
orgao: "Ministério da Fazenda/Gabinete do Ministro"
resumo: "Dispõe sobre ..."
url: "http://pesquisa.in.gov.br/imprensa/jsp/visualiza/index.jsp?..."
fonte_nome: "Imprensa Nacional - Diário Oficial da União"
id_xml: "12345678"
id_materia: "98765432"
secao: "DO1"
data_publicacao: "2026-11-27"
edicao: "226"
pagina: "45"
ementa: "Dispõe sobre ..."
url_pdf: "http://pesquisa.in.gov.br/imprensa/jsp/visualiza/index.jsp?..."
---
# Portaria — DOU 27/11/2026

> **Órgão:** Ministério da Fazenda › Gabinete do Ministro

## PORTARIA MF Nº 123, DE 26 DE NOVEMBRO DE 2026

Texto da matéria, com negrito e tabelas em Markdown.
```

O frontmatter segue o formato comum dos repositórios de documentos oficiais (`dou.md`, `bcb.md`, `cvm.md`): primeiro os
campos comuns (`id`, `fonte`, `categoria`, `tipo`, `titulo`, `data`, `orgao`, `resumo`, `url`, `fonte_nome`), sempre com os
mesmos nomes e na mesma ordem em todas as fontes; depois os campos próprios do DOU. O `id` é `dou:` mais o id do XML
(guardado também em `id_xml`). O DOU não diz se um ato está vigente nem traz o número separado, por isso `situacao` e
`numero` não aparecem. Arquivos das Releases publicados antes de dez/2026 estão no formato antigo; para convertê-los
depois de extrair: `python -m dou_md.normalizar pasta/`.

Seções: `secao-1` (atos normativos), `secao-2` (atos de pessoal), `secao-3` (contratos, editais e avisos) e
as edições extras (`secao-1-extra` etc.). Suplementos que vêm só com páginas escaneadas (ex.: DO1A, em `.jpg`)
não têm texto e são registrados como processados, com zero matérias.

## Como funciona

| Workflow | Quando | O que faz |
|---|---|---|
| **Mapear DOU** | manual | Percorre os meses pedidos (padrão: de 2002 até hoje; meses fora do período da fonte são pulados) e registra cada `.zip` (dia × seção no INLABS, mês × seção na Base de Dados) em `estado/inventario.csv` |
| **Migrar histórico do DOU** | a cada 3 horas | Pega um lote de arquivos pendentes (do mais recente para o mais antigo), converte e publica nas Releases |
| **Bot diário do DOU** | todo dia, 13h de Brasília | Remapeia o mês atual e o anterior, converte o que mudou, atualiza `dados/` e o `PROGRESS.md` |

Na Base de Dados, a Imprensa Nacional regrava o `.zip` do mês corrente todos os dias; quando o tamanho muda, o
arquivo volta a ficar pendente e é convertido de novo. O INLABS aceita uma sessão por conta, então os workflows
que o usam não rodam ao mesmo tempo.

### Rodando localmente

```bash
export INLABS_EMAIL=... INLABS_SENHA=...             # conta gratuita do INLABS
python -m dou_md mapear --de 2026-09 --ate 2026-09   # mapeia um mês
python -m dou_md migrar --mes 2026-09 --janela 999   # baixa e converte (sem tirar de dados/)
python -m dou_md progresso                           # regera o PROGRESS.md
python -m dou_md converter arquivo.zip saida/        # converte um .zip local
python -m dou_md.normalizar dados                    # leva o frontmatter ao formato comum
python -m pytest -q                                  # testes
```

Só usa a biblioteca padrão do Python (3.10+).

## Licença e uso

- Código: MIT (veja [LICENSE](LICENSE)).
- Conteúdo: atos oficiais não são protegidos por direito autoral (Lei 9.610/98, art. 8º, IV); a fonte é
  publicada pela Imprensa Nacional como dado aberto.
- As Seções 2 e 3 contêm nomes e outros dados pessoais publicados por força de lei. Quem reutilizar esses dados
  deve respeitar a LGPD (Lei 13.709/18), em especial a finalidade da publicação original.
- Este projeto não tem vínculo com a Imprensa Nacional. A versão oficial e válida é sempre a publicada em
  [in.gov.br](https://www.in.gov.br).
