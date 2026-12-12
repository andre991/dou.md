---
id: "dou:52543394"
fonte: "dou"
categoria: "ato"
tipo: "Instrução Normativa"
titulo: "INSTRUÇÃO NORMATIVA ITI Nº 41, DE 4 DE DEZEMBRO DE 2026"
data: "2026-12-08"
orgao: "Presidência da República/Casa Civil/Comitê Gestor da Infraestrutura de Chaves Públicas Brasileira - ICP-Brasil"
resumo: "Aprova o documento Procedimentos para Identificação Biométrica na ICP-Brasil - DOC-ICP-05.03."
url: "http://pesquisa.in.gov.br/imprensa/jsp/visualiza/index.jsp?data=08/12/2026&jornal=515&pagina=13"
fonte_nome: "Imprensa Nacional - Diário Oficial da União"
id_xml: "52543394"
id_materia: "24721708"
secao: "DO1"
data_publicacao: "2026-12-08"
edicao: "230"
pagina: "13"
ementa: "Aprova o documento Procedimentos para Identificação Biométrica na ICP-Brasil - DOC-ICP-05.03."
url_pdf: "http://pesquisa.in.gov.br/imprensa/jsp/visualiza/index.jsp?data=08/12/2026&jornal=515&pagina=13"
---
# Instrução Normativa — DOU 08/12/2026

> **Órgão:** Presidência da República › Casa Civil › Comitê Gestor da Infraestrutura de Chaves Públicas Brasileira - ICP-Brasil

## INSTRUÇÃO NORMATIVA ITI Nº 41, DE 4 DE DEZEMBRO DE 2026

Aprova o documento Procedimentos para Identificação Biométrica na ICP-Brasil - DOC-ICP-05.03.

O DIRETOR-PRESIDENTE DO INSTITUTO NACIONAL DE TECNOLOGIA DA INFORMAÇÃO, no uso das atribuições que lhe foram conferidas pelo inciso VI do art. 13 do anexo I do Decreto nº 12.103, de 8 de julho de 2024, pelo art. 1º da Resolução nº 33 do Comitê Gestor da ICP-Brasil, de 21 de outubro de 2004, e pelo art. 2º da Resolução nº 163 do Comitê Gestor da ICP-Brasil, de 17 de abril de 2020, resolve:

Art. 1º Esta Instrução Normativa aprova o documento Procedimentos para Identificação Biométrica na ICP-Brasil - DOC-ICP-05.03, na forma do Anexo a este ato.

Art. 2º Ficam revogados:

I - a Instrução Normativa ITI nº 05, de 20 de abril de 2020;

II - a Instrução Normativa ITI nº 09, de 22 de outubro de 2020;

III - a Instrução Normativa ITI nº 05, de 22 de fevereiro de 2021;

IV - a Instrução Normativa ITI nº 16, de 07 de julho de 2021;

V - a Instrução Normativa ITI nº 24, de 27 de maio de 2022;

VI - a Instrução Normativa ITI nº 37, de 29 de abril de 2026; e

VII - os arts. 2º e 3º da Instrução Normativa ITI nº 38, de 19 de outubro de 2026.

Art. 3º Esta Instrução Normativa entra em vigor na data de sua publicação.

ENYLSON FLAVIO MARTINEZ CAMOLESI

ANEXO

Infraestrutura de Chaves Públicas Brasileira

**PROCEDIMENTOS PARA IDENTIFICAÇÃO BIOMÉTRICA NA ICP-BRASIL**

**DOC-ICP-05.03**

**Versão 5.0**

4 de dezembro de 2026

**SUMÁRIO**

CONTROLE DE ALTERAÇÕES - 3

LISTA DE SIGLAS E ACRÔNIMOS - 5

1 INTRODUÇÃO - 7

1.1 CONCEITOS PRINCIPAIS - 7

1.2 ENTIDADES - 7

1.3 ANONIMATO DA BASE BIOMÉTRICA ICP-BRASIL - 8

1.4 GERAÇÃO DO IDN - 8

2 COLETA E PROCEDIMENTO BIOMÉTRICOS - 9

3 PRESTADOR DE SERVIÇO BIOMÉTRICO - PSBIO - 12

3.1 DEFINIÇÃO DO PSBIO - 12

3.2 MONITORAMENTO DO PSBIO - 12

3.3 SERVIÇOS DO PSBIO - 13

3.4 BASE BIOMÉTRICA ICP-BRASIL - 14

3.5 COMUNICAÇÃO COM A AC - 15

3.6 SLA (SERVICE LEVEL AGREEMENT) - 15

3.7 HUB BIOMÉTRICO - 16

3.8 DIRETÓRIO DE REGISTROS BIOMÉTRICOS - 17

3.9 TRATAMENTO DE PENDÊNCIAS - 18

3.10 PRAZO PARA RESOLVER O ERRO DE NEGÓCIO - 18

3.11 REMOÇÃO DE REGISTROS - 19

3.12 CACHE BIOMÉTRICO - 19

3.13 BASE DE FRAUDADORES - 20

3.14 TRATAMENTO DE ERROS ASSÍNCRONOS - 20

4 FLUXO DE TRANSAÇÕES BIOMÉTRICAS - 22

4.1 FLUXO DE COLETA - 22

4.2 RECEBIMENTO DE NIST - 22

4.3 IDN_CACHE, IDN QUERY E IDN LIST - 24

4.4 FLUXOS DE PROCESSAMENTO DE TRANSAÇÃO - 25

4.5 FLUXO DE CONSULTA DE LISTA NEGATIVA - 32

4.6 FLUXO DE PROCESSAMENTO DE PENDÊNCIAS - 33

5 TRANSAÇÕES BIOMÉTRICAS - 35

5.1 TIPOS DE TRANSAÇÕES PARA PSBIOS - 35

5.2 FORMATOS DAS TRANSAÇÕES BIOMÉTRICAS PARA PSBIOS - 39

5.3 DESCRIÇÃO DAS TRANSAÇÕES PARA PSBIOS - 40

5.4 TRANSAÇÕES PARA BASES OFICIAIS NACIONAIS - 52

6 DOCUMENTOS DA ICP-BRASIL - 53

7 REFERÊNCIAS - 54

CONTROLE DE ALTERAÇÕES

|  |  |  |
|---|---|---|
| **Ato que aprovou a alteração** | **Item alterado** | **Descrição da alteração** |
| Instrução Normativa ITI nº 41, de 04.12.2026 Versão 5.0 | Aprovação de nova versão consolidada | Revisão e consolidação conforme Decreto nº 12.002, de 22 de abril de 2024. |
| Instrução Normativa ITI nº 38, de 19.10.2026 Versão 4.1 | 2.4.2.d | Alteração do score do padrão NFIQ 2.0, de 70 para 40. |
| Instrução Normativa ITI nº 37, de 29.04.2026 Versão 4.0 | 1.2 a, 2.4.2 d, 2.5.4, 2.5.4.1, 2.5.4.2, 2.6.5, 2.6.6, 3.4.2, 3.6.3 a, b, c, 3.6.5, 3.13.1, 4.1.2 a, b, 4.1.6.1 Revogado: 1.5 | Alterações decorrentes do processo de revisão e consolidação das normas sobre identificação do requerente de certificado digital. |
| Instrução Normativa ITI nº 24, de 27.05.2022 Versão 3.1 | 2.1, 2.4, 2.4.1, 2.6.3.1, 2.6.8, 2.6.9, 3.6.4, 3.6.5, 3.7.3, 3.7.3.1, 3.10.5, 3.14.1, 3.14.5, 4.1.6 | Melhorias nos procedimentos de coleta e verificação da qualidade de biometrias. |
| Instrução Normativa ITI nº 05, de 22.02.2021 Versão 3.0 |  | Regulamentação da videoconferência na emissão primária. |
| Instrução Normativa ITI nº 09, de 22.10.2020 Versão 2.0 | Aprovação de nova versão integral | Revisão e consolidação com base em análise de PSBios e provedores de solução biométrica, e conforme Decreto nº 10.139, de 28 de novembro de 2019. |
| Instrução Normativa nº 03, de 20.02.2018 Versão 1.8 | 3 | Procedimento de monitoramento e comunicação de erros. |
| Instrução Normativa nº 01, de 26.01.2018 Versão 1.7 | 3.4, 4, 8.3.1.1.4 (tabela) | Atualização dos procedimentos para identificação biométrica. |
| Instrução Normativa nº 11, de 18.12.2017 Versão 1.6 | 2.2, 3.2, 3.2.2, 3.3.6.8, 3.4, 5, 8.1, 8.3, 8.3.1.1.1, 8.3.1.2.1, 8.3.2.1.1, 8.3.2.2.1, 8.3.2.3.1, 8.3.3.1.1, 8.3.3.1.5, 8.3.4.1. | Atualização dos procedimentos para identificação biométrica. |

|  |  |  |
|---|---|---|
| **Ato que aprovou a alteração** | **Item alterado** | **Descrição da alteração** |
| Instrução Normativa nº 05, de 19.06.2017 Versão 1.5 | 3.3.6.4, 3.3.6.5, 3.3.6.6, 3.3.6.8 e 8.3 | Atualização de formatos e padrões das mensagens para os serviços de HUB Biométrico da ICP-Brasil. |
| Instrução Normativa nº 09, de 13.09.2016 Versão 1.4 | 6.1 | Define parâmetros para geração do IDN. |
| Instrução Normativa nº 04, de 07.06.2016 Versão 1.3 | 2, 2.1 e 2.2 | Altera os parâmetros mínimos para coleta das biometrias. |
| Instrução Normativa nº 01, de 31.03.2016 Versão 1.2 | 3.2.1, 3.2.2, 3.2.2.1, 3.2.3, 3.3, 3.3.2, 3.3.3, 3.3.4, 3.3.7, 5 (novo), 5.1 e 6 | Inclusão de Formatos e padrões das mensagens para os serviços de HUB, tratamento de erros e procedimentos para Autenticação e segurança. |
| Instrução Normativa nº 08, de 10.12.2015 Versão 1.1 | 1.2, 2.2.1, 3, 5 | Suplementa os procedimentos biométricos da ICP-Brasil. |
| Resolução nº 114, de 30.09.2015 Versão 1.0 |  | Aprova a versão 1.0 do Documento Procedimentos para Identificação Biométrica. |

**LISTA DE SIGLAS E ACRÔNIMOS**

|  |  |
|---|---|
| **SIGLA** | **DESCRIÇÃO** |
| AC | Autoridade Certificadora |
| AC RAIZ | Autoridade Certificadora Raiz da ICP-Brasil |
| ANSI | American National Standards Institute |
| AGR | Agente de Registro |
| CN | Common name |
| CPF | Cadastro de Pessoa Física |
| DOC-ICP | Documentos Principais da ICP-BRASIL |
| FQDN | Fully Qualified Domain Name |
| HSM | Hardware Security Module ou Módulo de Segurança Criptográfica |
| HTTP | Hypertext Transfer Protocol |
| ICN | Identificação Civil Nacional |
| ICP-Brasil | Infraestrutura de Chaves Públicas Brasileira |
| IDN | Identificador de registro biométrico |
| ITI | Instituto Nacional de Tecnologia da Informação |
| ISO | International Organization for Standardization |
| IEC | International Engineering Consortium |
| IV | Inicialization Vector |
| NIST | National Institute for Standards |
| NFIQ | NIST Fingerprint Image Quality |
| PKCS | Public Key Cryptography Standards |
| PSBio | Prestador de Serviço Biométrico credenciado pela ICP-BRASIL |
| PSS | Prestadores de Serviço de Suporte |

|  |  |
|---|---|
| **SAF** | **Serviço de Lista Negativa do Sistema de Comunicação de Fraude** |
| SLA | Service Level Agreement |
| TCN | Número Único da Transação |
| TSE | Tribunal Superior Eleitoral |
| XML | EXtensible Markup Language |
| WSQ | Wavelet Scalar Quantization |

**1 INTRODUÇÃO**

O Sistema Biométrico da ICP-Brasil, associado com as verificações em bases oficiais nacionais, tem por objetivo aumentar a segurança na identificação dos titulares e responsáveis por certificados digitais, reduzindo o risco de fraudes, e permitir a simplificação do processo de emissão de certificados digitais por meio da verificação biométrica do requerente.

**1.1 Conceitos principais**

a) rede PSBio: conjunto de entidades e sistemas que operam os processos de identificação

biométrica na ICP-Brasil;

b) dados biométricos: imagens capturadas de face e/ou dedos, bem como templates extraídos das

imagens;

c) dados biográficos: dados que permitem a identificação da pessoa física/titular de certificado

digital relacionada a um conjunto de dados biométricos;

d) identificador de registro biométrico (IDN): identificador que identifica unicamente um

registro biométrico de uma pessoa física na Rede PSBio, gerado de forma que não permita a identificação de seus dados biográficos;

e) transação biométrica: a transação biométrica é um conjunto de dados, em formato eletrônico,

contendo dados biométricos e que tem um propósito, como cadastramento, atualização, verificação e identificação. Cada transação no sistema biométrico da ICP-Brasil é identificada por um código único (TCN);

f) base biométrica ICP-Brasil: base distribuída entre os PSBio da ICP-Brasil. Contém todas as

biometrias e seus respectivos identificadores de registro biométrico (IDN);

g) base biométrica local da AC: base de dados biométricos de cada AC, que relaciona dados

biográficos de cada pessoa ao seu respectivo IDN e, consequentemente, aos dados biométricos;

h) exceção biométrica: notificação recebida pela AC de um conflito de biometria com outro IDN

(em processo de identificação) ou não coincidência de biometria com a conhecida para aquele IDN (em processo de verificação);

i) bases oficiais nacionais: bases de dados de amplitude nacional e de grande abrangência de cidadãos, que contenham dados biométricos e biográficos, regulamentadas no âmbito da ICP-Brasil para uso na confirmação da identidade de requerentes de certificados digitais.

**1.2 Entidades**

As seguintes entidades participam do procedimento de Identificação Biométrica de um titular de certificado digital:

a) AR: Autoridade de Registro responsável pela identificação do requerente de um certificado

digital. Entre outros procedimentos de identificação, deve coletar e submeter à AC uma ou

mais biometrias para permitir a validação ou cadastro de uma biometria na Rede PSBio e verificação em Base Oficial Nacional;

b) AC: Autoridade Certificadora responsável pela emissão do certificado digital. No processo de

identificação biométrica, tem como responsabilidades principais assegurar a anonimidade das biometrias na Rede PSBio por meio da associação a um IDN, submissão das biometrias para um PSBio credenciado, verificação biométrica em base oficial nacional e a tomada de providências quando a Rede PSBio indica uma exceção (possível fraude ou erro); e

c) PSBio: Prestador de Serviço Biométrico, responsável pela execução das operações

biométricas com os dados de titulares, operando em uma base distribuída e anonimizada em conjunto com os demais PSBios credenciados, recebendo e respondendo transações de suas ACs vinculadas e de outros PSBios.

**1.3 Anonimato da base biométrica ICP-Brasil**

1.3.1 A base biométrica ICP-Brasil, sob responsabilidade dos PSBios credenciados, é anônima. Esse anonimato é garantido pelo fato dos registros biométricos estarem associados ao identificador de registro biométrico (IDN) único para cada pessoa, não sendo possível ao PSBio relacionar esse identificador a nenhum dado biográfico da pessoa.

1.3.2 A responsabilidade de geração do IDN é de cada AC, conforme processos descritos neste documento. É proibida a divulgação da chave secreta utilizada neste processo, sendo que essa é armazenada, com propriedade de não exportável, dentro dos HSMs de cada AC recebedora da mesma. A AC deve zelar pela proteção e não divulgação de qualquer relação dos dados biográficos com os respectivos IDNs.

1.3.3 A AC pode, por meio de uma empresa do mesmo grupo ou PSS, operar também um PSBio. Nesse caso a AC e o PSBio devem garantir a segregação entre os sistemas e entre a base biométrica local da AC e a base biométrica do PSBio, visando manter o anonimato da base no PSBio.

**1.4 Geração do IDN**

1.4.1 O IDN (identificador de registro biométrico) será gerado a partir do CPF da pessoa física, de forma não a existir dois IDNs para um mesmo CPF e nem tão pouco dois CPFs com mesmo IDN.

1.4.2 O serviço de geração e distribuição da chave simétrica utilizada para a geração do IDN será mantido pelo ITI, conforme descrito no DOC-ICP-05.04 [1]. Em hipótese alguma uma AC deve transmitir a chave gerada para o PSBio contratado.

1.4.3 As ACs devem guardar trilha de auditoria das operações de entrada e saída do respectivo HSM, em relação a cada requisição para cálculo do IDN, pelo período mínimo de 7 (sete) anos, conforme DOC-ICP-05 [2].

1.4.4 O IDN deve ser uma sequência de caracteres do tipo alfanumérico, gerados a partir de função criptográfica simétrica, com tamanho de 64 caracteres. A geração do IDN utilizará a chave armazenada em HSM, da seguinte forma:

a) o CPF é criptografado utilizando algoritmo AES-256 (modo CBC¹), como especificado no

DOC-ICP-01.01 [3];

b) em seguida o hash SHA256 (32 bytes) é calculado para o CPF criptografado no passo (a);

c) resultado de (b) é concatenado com o cálculo do hash SHA256(32 bytes) do resultado de (b);

d) por fim, o resultado do passo (c) é codificado em BASE64 (RFC 4648) para gerar o IDN.
