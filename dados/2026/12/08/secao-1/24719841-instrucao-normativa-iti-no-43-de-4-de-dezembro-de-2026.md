---
id: "dou:52539706"
fonte: "dou"
categoria: "ato"
tipo: "Instrução Normativa"
titulo: "INSTRUÇÃO NORMATIVA ITI Nº 43, DE 4 DE DEZEMBRO DE 2026"
data: "2026-12-08"
orgao: "Presidência da República/Casa Civil/Comitê Gestor da Infraestrutura de Chaves Públicas Brasileira - ICP-Brasil"
resumo: "Aprova o documento Perfil de Uso Geral para Assinaturas Digitais na ICP-Brasil - DOC-ICP-15.02."
url: "http://pesquisa.in.gov.br/imprensa/jsp/visualiza/index.jsp?data=08/12/2026&jornal=515&pagina=30"
fonte_nome: "Imprensa Nacional - Diário Oficial da União"
id_xml: "52539706"
id_materia: "24719841"
secao: "DO1"
data_publicacao: "2026-12-08"
edicao: "230"
pagina: "30"
ementa: "Aprova o documento Perfil de Uso Geral para Assinaturas Digitais na ICP-Brasil - DOC-ICP-15.02."
url_pdf: "http://pesquisa.in.gov.br/imprensa/jsp/visualiza/index.jsp?data=08/12/2026&jornal=515&pagina=30"
---
# Instrução Normativa — DOU 08/12/2026

> **Órgão:** Presidência da República › Casa Civil › Comitê Gestor da Infraestrutura de Chaves Públicas Brasileira - ICP-Brasil

## **INSTRUÇÃO NORMATIVA ITI Nº 43, DE 4 DE DEZEMBRO DE 2026**

Aprova o documento Perfil de Uso Geral para Assinaturas Digitais na ICP-Brasil - DOC-ICP-15.02.

O DIRETOR-PRESIDENTE DO INSTITUTO NACIONAL DE TECNOLOGIA DA INFORMAÇÃO, no uso das atribuições que lhe foram conferidas pelo inciso VI do art. 13 do anexo I do Decreto nº 12.103, de 8 de julho de 2024, pelo art. 1º Resolução nº 33 do Comitê Gestor da ICP-Brasil, de 21 de outubro de 2004, e pelo art. 2º da Resolução nº 163 do Comitê Gestor da ICP-Brasil, de 17 de abril de 2020, resolve:

Art. 1º Esta Instrução Normativa aprova o documento Perfil de Uso Geral para Assinaturas Digitais na ICP-Brasil - DOC-ICP-15.02, na forma do Anexo a este ato.

Art. 2º Fica revogada a Instrução Normativa ITI nº 02, de 12 de fevereiro de 2021.

Art. 3º Esta Instrução Normativa entra em vigor na data de sua publicação.

ENYLSON FLÁVIO MARTINEZ CAMOLESI

ANEXO

Infraestrutura de Chaves Públicas Brasileira

**PERFIL DE USO GERAL PARA ASSINATURAS DIGITAIS NA ICP-BRASIL**

**DOC-ICP-15.02**

Versão 5.0

4 de dezembro de 2026

**SUMÁRIO**

CONTROLE DE ALTERAÇÕES - 4

LISTA DE SIGLAS E ACRÔNIMOS - 6

LISTA DE TABELAS - 7

1 INTRODUÇÃO - 8

2 PERFIL DE ASSINATURA DIGITAL COM BASE NOS PADRÕES CMS/CADES - 9

2.1 ATRIBUTOS ASSINADOS - 9

2.2 ATRIBUTOS NÃO ASSINADOS - 10

3 PERFIL DE ASSINATURA DIGITAL COM BASE NOS PADRÕES XMLDSIG/XADES - 12

3.1 PROPRIEDADES ASSINADAS - 12

3.2 PROPRIEDADES NÃO ASSINADAS - 13

4 PERFIL DE ASSINATURA DIGITAL COM BASE NOS PADRÕES PDF/PADES - 15

4.1 ATRIBUTOS ASSINADOS - 15

4.2 ATRIBUTOS NÃO ASSINADOS - 16

4.3 ENTRADAS DO DICIONÁRIO DE ASSINATURAS - 18

4.4 DICIONÁRIOS DE VALIDAÇÃO - 20

5 DOCUMENTOS ICP-BRASIL REFERENCIADOS - 24

6 BIBLIOGRAFIA - 25

CONTROLE DE ALTERAÇÕES

|  |  |  |
|---|---|---|
| **Ato que aprovou a alteração** | **Item alterado** | **Descrição da alteração** |
| IN ITI nº 43, de 04.12.2026Versão 5.0 | Aprovação de nova versão consolidada | Revisão e consolidação conforme o Decreto nº 12.002, de 22 de abril de 2024. |
| IN ITI nº 02, de 12.02.2021Versão 4.0 |  | Revisão e consolidação, conforme Decreto nº 10.139, de 28 de novembro de 2019. |
| IN nº 03, de 01.06.2016Versão 3.1 |  | Ajustes na nomenclatura utilizada no PAdES. |
| IN nº 06, de 25.08.2015Versão 3.0 | Alteração itens 1 e 1.4. Inclusão item 4 esubitens. | Regulamentação do PAdES. |
| IN nº 09, de 05.07.2012.Versão 2.1 | Tabela 3.1, referência 7.2.5 | Acrescenta a coluna "Requisitos adicionais /Observações". Inclui o texto "Caso sejacodificado, recomenda-se a identificação do conteúdo com o preenchimento do campoMimeType". |
|  | Tabela 2.2 e 3.2, referências 5.9.2 e 7.2.4 | Inclui o texto "Contra-assinaturas NÃO DEVEM ser empregadas após a aposição de qualquercarimbo do tempo de arquivamento, devido à interferência no processo de validação". |
| IN nº 02, de 31.03.2010Versão 2.0 | Estrutura do documento | O documento foi remodelado. |
|  | Tabela 2.1 | O item "terminologia" foi suprimido. |
|  | Tabela 3.1 | O atributo id-aasigningCertificateV2 foi removido da tabela de atributos assinados. Apropriedade CommitmentTypeIndication foi removida da tabela de propriedades assinadas. |
| IN nº 02-2009, 09.01.2009Versão 1.0 | Versão inicial | Aprovação da versão 1.0 do DOC-ICP-15.02 |

**LISTA DE SIGLAS E ACRÔNIMOS**

|  |  |
|---|---|
| **SIGLA** | **DESCRIÇÃO** |
| AC | Autoridade Certificadora |
| CAdES | CMS Advanced Electronic Signatures |
| CMS | Cryptgraphic Message Syntax |
| DSS | Document Security Store |
| ETSI | European Telecommunication Standard Institute |
| ICP-Brasil | Infraestrutura de Chaves Públicas Brasileira |
| ITI | Instituto Nacional de Tecnologia da Informação |
| LCR | Lista de Certificados Revogados |
| OCSP | Online Certificate Status Protocol |
| PAdES | PDF Advanced Electronic Signatures |
| PDF | Portable Document Format |
| RFC | Request For Comments |
| VRI | Validation Related Information |
| XAdES | XML Advanced Electronic Signatures |
| XML | EXtensible Markup Language |

**LISTA DE TABELAS**

Tabela 1: Atributos assinados para assinaturas no formato CAdES - 9

Tabela 2: Atributos não assinados para assinaturas no formato CAdES - 10

Tabela 3: Propriedades assinadas para assinaturas em formato XAdES. - 12

Tabela 4: Propriedades não assinadas para assinaturas no formato XAdES. - 13

Tabela 5: Atributos assinados para assinaturas no formato PAdES - 15

Tabela 6: Atributos não assinados para assinaturas no formato PAdES - 16

Tabela 7: Relação de entradas do dicionário de assinatura e atributos com conteúdos similares - 17

Tabela 8: Entradas do dicionário de assinatura - 18

Tabela 9: Entradas do dicionário DSS - 20

Tabela 10: Entradas do dicionário VRI - 21

Tabela 11: Entradas do dicionário Document Time-stamp - 22

**1 INTRODUÇÃO**

1.1 Este documento define um perfil para assinatura digital na Infraestrutura de Chaves Públicas Brasileira - ICP-Brasil que contém um subconjunto dos atributos, propriedades ou entrada de dicionários definidos respectivamente nos padrões CMS Advanced Electronic Signatures - CAdES [1], XML Advanced Electronic Signatures - XAdES [2] e PDF Advanced Electronic Signatures - PAdES [9]. Tal perfil foi criado com o objetivo de minimizar as diferenças entre implementações e maximizar a interoperabilidade das aplicações para geração e verificação de assinaturas digitais.

1.2 Este documento está associado a um conjunto de normativos criados para regulamentar a geração e verificação de assinaturas digitais no âmbito da ICP-Brasil. Tal conjunto se compõe de:

a) Visão Geral sobre Assinaturas Digitais na ICP-Brasil - DOC-ICP-15 [3];

b) Requisitos para Geração e Verificação de Assinaturas Digitais na ICP-Brasil - DOC-ICP-15.01 [4];

c) Perfil de Uso Geral para Assinaturas Digitais na ICP-Brasil - DOC-ICP-15.02 (este documento);

d) Requisitos das Políticas de Assinatura na ICP-Brasil - DOC-ICP-15.03 [5].

1.3 As diretrizes aqui constantes DEVEM ser observadas por todas as entidades da ICP-Brasil, em especial pelos desenvolvedores de aplicações para geração/verificação de assinatura digital.

1.4 O restante deste documento está organizado da seguinte forma. O capítulo 2 apresenta o perfil de assinatura digital com base no CAdES; o capítulo 3 apresenta o perfil de assinatura digital com base no XAdES e o capítulo 4 o perfil de assinatura digital com base no PAdES.

**2 PERFIL DE ASSINATURA DIGITAL COM BASE NOS PADRÕES CMS/CADES**

**2.1 Atributos assinados**

A Tabela 1 apresenta os atributos assinados para assinaturas no formato CAdES. A coluna Ref aponta a seção no documento ETSI TS 101 733 [1] em que o atributo está especificado.

Tabela 1: Atributos assinados para assinaturas no formato CAdES

|  |  |  |
|---|---|---|
| **Atributo** | **Ref [1]** | **Requisitos adicionais / Observações** |
| id-aa-ets-contentTimestamp | 5.11.4 | Os carimbos do tempo utilizados DEVEM seguir o perfil definido no documento DOC-ICP-12 [6]. |
| id-aa-ets-signerAttr | 5.11.3 |  |
| id-aa-ets-signerLocation | 5.11.2 | Nos processos de assinatura digital, caso o signatário deseje informar o local físico onde a assinatura digital foi gerada, esse DEVE ser expresso, no mínimo, pela combinação de dois elementos: a) Identificador do país, como especificado no padrão internacional ISO 3166 [10]. No caso do Brasil, esse valor é 76 (setenta e seis) b) Localidade: Nome do Município-UF. |
| id-signingTime | 5.9.1 |  |
| id-contentType | 5.7.1 |  |
| id-messageDigest | 5.7.2 |  |
| id-aa-signingCertificate | 5.7.3 | Os certificados digitais empregados DEVEM atender ao perfil definido no documento DOC-ICP-04 [7]. |
| id-aa-ets-sigPolicyId | 5.7.3 |  |

**2.2 Atributos não assinados**

A Tabela 2 apresenta os atributos não assinados para assinaturas no formato CAdES. A coluna Ref aponta a seção no documento ETSI TS 101 733 [1] em que o atributo está especificado.

Tabela 2: Atributos não assinados para assinaturas no formato CAdES

|  |  |  |
|---|---|---|
| **Atributo** | **Ref [1]** | **Requisitos adicionais / Observações** |
| id-countersignature | 5.9.2 | Contra-assinaturas são empregadas quando a ordem de aplicação das assinaturas é relevante, ou seja, quando a função da segunda assinatura é, no mínimo, atestar o recebimento do documento com a primeira assinatura já presente. O uso de contra-assinaturas DEVE ser previamente acordado entre as partes geradora e verificadora, demodo que o verificador esteja ciente da presença, número, e significado da contra-assinatura. Contra-assinaturas NÃO DEVEM ser empregadas após a aposição de qualquer carimbo do tempo de arquivamento, devido à |
|  |  | interferência no processo de validação. |
| id-aa-signatureTimeStampToken | 6.1.1 | Os carimbos do tempo utilizados DEVEM seguir o perfil definido no documento DOC-ICP-12 [6]. |
| id-aa-ets-certificateRefs | 6.2.1 | Certificados digitais empregados DEVEM atender ao perfil definido no documento DOC-ICP-04 [7]. |
| id-aa-ets-revocationRefs | 6.2.2 | Listas de Certificados Revogados empregadas DEVEM atender ao perfil definido no documento DOC-ICP-04 [7]. |
| id-aa-ets-attrCertificateRefs | 6.2.3 |  |
| id-aa-ets-attrRevocationRefs | 6.2.4 |  |
| id-aa-ets-escTimeStamp | 6.3.5 | Os carimbos do tempo utilizados DEVEM seguir o perfil definido no documento DOC-ICP-12 [6]. |
| id-aa-ets-certValues | 6.3.3 | Certificados digitais empregados DEVEM atender ao perfil definido no documento DOC-ICP-04 [7]. Conforme especificado no documento DOC-ICP-05 [8], cláusula 4.6.2, os certificados de assinatura digital são retidos permanentemente pelas Autoridades Certificadoras (ACs) da ICP-Brasil para fins de consulta histórica. |
| id-aa-ets-revocationValues | 6.3.4 | Conforme especificado no documento DOC-ICP-05 [8], cláusula 4.6.2, as LCRs são retidas permanentemente pelas ACs da ICP-Brasil para fins de consulta histórica. |
| id-aa-ets-archiveTimestamp | 6.4.1 | Carimbos do tempo empregados DEVEM atender ao perfil definido no documento DOC-ICP-12 [6]. |

**3 PERFIL DE ASSINATURA DIGITAL COM BASE NOS PADRÕES XMLDSIG/XADES**

**3.1 Propriedades assinadas**

A Tabela 3 apresenta as propriedades assinadas para assinaturas em formato XAdES. A coluna Ref aponta a seção no documento ETSI TS 101 903 [2] em que a propriedade está especificada.

Tabela 3: Propriedades assinadas para assinaturas em formato XAdES.

|  |  |  |
|---|---|---|
| **Propriedade** | **Ref[2]** | **Requisitos adicionais / Observações** |
| SignatureProductionPlace | 7.2.7 | Nos processos de assinatura digital, caso o signatário deseje informar o local físico onde a assinatura digital foi gerada, esse DEVE ser expresso, no mínimo, pela combinação de dois elementos: a) Identificador do país, como especificado no padrão internacional ISO 3166 [10]. No caso do Brasil, esse valor é 76 (setenta e seis); b) Localidade: Nome do Município-UF |
| SignerRole | 7.2.8 |  |
| SigningTime | 7.2.1 |  |
| AllDataObjectsTimeStamp | 7.2.9 | Os carimbos do tempo empregados DEVEM atender ao perfil definido no documento DOC-ICP-12 [6]. |
| IndividualDataObjectsTimeStamp | 7.2.10 | Os carimbos do tempo empregados DEVEM atender ao perfil definido no documento DOC-ICP-12 [6]. |
| DataObjectFormat | 7.2.5 | Caso seja codificado, recomenda-se a identificação do conteúdo com o preenchimento do campo MimeType. |
| SigningCertificate | 7.2.2 | Os certificados digitais empregados DEVEM atender ao perfil definido no documento DOC-ICP-04 [7]. |
| SignaturePolicyIdentifier | 7.2.3 |  |

**3.2 Propriedades não assinadas**

A Tabela 4 apresenta as propriedades não assinadas para assinaturas no formato XAdES. A coluna Ref aponta a seção no documento ETSI TS 101 903 [2] em que a propriedade está especificada.

Tabela 4: Propriedades não assinadas para assinaturas no formato XAdES.

|  |  |  |
|---|---|---|
| **Propriedade** | **Ref [2]** | **Requisitos adicionais / Observações** |
| CounterSignature | 7.2.4 | Contra-assinaturas são empregadas quando a ordem de aplicação das assinaturas é relevante, ou seja, quando a função da segunda assinatura é, no mínimo, atestar o recebimento do documento com a primeira assinatura presente. O uso de contra-assinaturas DEVE ser previamente acordado entre as partes geradora e verificadora, de modo que o verificador esteja ciente da presença, número e significado da assinatura paralela. Contra-assinaturas NÃO DEVEM ser empregadas após a aposição de qualquer carimbo do tempo de arquivamento, devido à |
|  |  | interferência no processo de validação. |
| SignatureTimeStamp | 7.3 | Os carimbos do tempo empregados DEVEM atender ao perfil definido no documento DOC-ICP-12 [6]. |
| CompleteCertificateRefs | 7.4.1 | Os certificados digitais empregados DEVEM atender ao perfil definido no documento DOC-ICP-04 [7]. |
| CompleteRevocationRefs | 7.4.2 | As Listas de Certificados Revogados (LCR) e respostas de Online Certificate Status Protocol (OCSP) empregadas DEVEM atender ao perfil definido no documento DOC-ICP-04 [7]. |
| AttributeCertificateRefs | 7.4.3 |  |
| AttributeRevocationRefs | 7.4.4 |  |
| SigAndRefsTimeStamp | 7.5.1 | Os carimbos do tempo empregados DEVEM atender ao perfil definido no documento DOC-ICP-12 [6]. |
| CertificateValues | 7.6.1 | Conforme especificado no documento DOC-ICP-05 [8], cláusula 4.6.2, os certificados de assinatura digital são retidos permanentemente pelas Autoridades Certificadoras da ICP-Brasil para fins de consulta histórica. Os certificados digitais empregados DEVEM atender ao perfil definido no documento DOC-ICP-04 [7]. |
| RevocationValues | 7.6.2 | Conforme especificado no documento DOC-ICP-05 [8], cláusula 4.6.2, as LCRs são retidas permanentemente pelas ACs da ICP-Brasil para fins de consulta histórica. As LCRs empregadas DEVEM atender ao perfil definido no documento DOC-ICP-04 [7]. |
| AttrAuthoritiesCertValues | 7.6.3 |  |
| AttributeRevocationValues | 7.6.4 |  |
| ArchiveTimeStamp | 7.7 | Os carimbos do tempo empregados DEVEM atender ao perfil definido no documento DOC-ICP-12 [6]. |
