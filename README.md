# MechManager

Sistema de gerenciamento básico de uma pequena oficina mecânica, desenvolvido em Python com interface de linha de comando (CLI).

## 1. Descrição do projeto

O MechManager tem como objetivo organizar informações de clientes, veículos e ordens de serviço de uma oficina mecânica. O sistema permite registrar atendimentos, acompanhar o andamento dos reparos, controlar a situação dos pagamentos e consultar um resumo dos serviços diretamente pelo terminal.

> **Contexto do levantamento:** este projeto foi elaborado a partir de um cenário hipotético de uma pequena oficina mecânica, considerando conhecimentos prévios sobre o setor de autopeças e premissas acadêmicas. Não foi realizada entrevista ou visita a um estabelecimento específico.

## 2. Objetivos

- Organizar os dados dos clientes e de seus veículos.
- Registrar ordens de serviço vinculadas aos veículos.
- Registrar peças e mão de obra em cada ordem.
- Acompanhar o status do reparo e do pagamento.
- Consultar informações básicas sobre os serviços e o faturamento recebido.
- Manter os dados salvos em arquivo local.
- Oferecer uma interface simples por menus no terminal, sem dependência de bibliotecas gráficas.

## 3. Requisitos funcionais

| Código | Requisito |
|---|---|
| RF01 | O sistema deve permitir cadastrar clientes com nome e telefone. |
| RF02 | O sistema deve apresentar a lista de clientes cadastrados. |
| RF03 | O sistema deve permitir atualizar os dados de um cliente. |
| RF04 | O sistema deve permitir cadastrar veículos vinculados a um cliente. |
| RF05 | O sistema deve apresentar os veículos cadastrados e seus proprietários. |
| RF06 | O sistema deve permitir cadastrar uma ordem de serviço vinculada a um veículo. |
| RF07 | O sistema deve registrar o problema relatado, o diagnóstico e o serviço a ser realizado. |
| RF08 | O sistema deve permitir registrar a descrição, quantidade e valor unitário de uma peça na OS. |
| RF09 | O sistema deve permitir informar o valor da mão de obra. |
| RF10 | O sistema deve calcular o valor total da ordem de serviço. |
| RF11 | O sistema deve permitir alterar o status do reparo para Aberta, Em andamento ou Concluída. |
| RF12 | O sistema deve permitir alterar a situação do pagamento para Pendente ou Pago. |
| RF13 | O sistema deve apresentar as ordens de serviço cadastradas e permitir consultar seus detalhes. |
| RF14 | O sistema deve apresentar um resumo de serviços, ordens por status e faturamento recebido. |
| RF15 | O sistema deve salvar os dados em arquivo local e carregá-los ao iniciar. |

## 4. Requisitos não funcionais

| Código | Categoria | Requisito |
|---|---|---|
| RNF01 | Usabilidade | O sistema deve apresentar menus textuais objetivos, opções numeradas e mensagens claras no terminal. |
| RNF02 | Desempenho | As operações comuns devem responder rapidamente para o volume de dados esperado em uma pequena oficina. |
| RNF03 | Persistência | Os dados devem permanecer disponíveis após fechar e abrir o programa. |
| RNF04 | Integridade | Uma OS só pode ser criada para um veículo já cadastrado. |
| RNF05 | Validação | Campos obrigatórios devem ser verificados; quantidade e valores não podem ser negativos. |
| RNF06 | Portabilidade | O sistema deve funcionar com Python 3, utilizando bibliotecas da própria linguagem. |
| RNF07 | Manutenibilidade | O código deve ser dividido em funções com responsabilidades simples. |

## 5. Histórias de usuário

- **HU01:** Como funcionário, quero cadastrar clientes para manter seus dados organizados.
- **HU02:** Como funcionário, quero cadastrar veículos vinculados aos clientes para identificar os automóveis atendidos.
- **HU03:** Como funcionário, quero registrar ordens de serviço para documentar os problemas e serviços.
- **HU04:** Como funcionário, quero registrar peças e mão de obra para calcular o valor do atendimento.
- **HU05:** Como funcionário, quero atualizar o andamento de uma OS para acompanhar os reparos.
- **HU06:** Como funcionário, quero registrar o pagamento para identificar ordens pagas e pendentes.
- **HU07:** Como funcionário, quero consultar ordens e relatórios para acompanhar os serviços e o faturamento.

### Critérios de aceitação — HU03

1. O funcionário deve selecionar um veículo cadastrado.
2. O problema relatado, o diagnóstico e o serviço devem ser informados.
3. A OS deve receber um identificador.
4. A nova OS deve iniciar com status **Aberta** e pagamento **Pendente**.
5. O sistema deve impedir a criação de uma OS sem veículo válido.

## 6. Casos de uso

**Ator principal:** Funcionário da oficina.

| Código | Caso de uso | Resultado esperado |
|---|---|---|
| UC01 | Cadastrar/atualizar/consultar cliente | Cliente registrado, atualizado ou listado. |
| UC02 | Cadastrar/consultar veículo | Veículo associado a um cliente e apresentado na listagem. |
| UC03 | Registrar ordem de serviço | OS criada para um veículo existente. |
| UC04 | Consultar ordens de serviço | Lista de ordens e detalhes apresentados. |
| UC05 | Atualizar status do reparo | Status da OS atualizado. |
| UC06 | Registrar pagamento | Pagamento marcado como Pago ou Pendente. |
| UC07 | Consultar relatórios | Resumo dos serviços e valores apresentado no terminal. |

### Diagrama de casos de uso

```mermaid
flowchart LR
    F[Funcionário da oficina]
    subgraph M[MechManager CLI]
        UC1((Gerenciar clientes))
        UC2((Gerenciar veículos))
        UC3((Registrar OS))
        UC4((Consultar OS))
        UC5((Atualizar reparo))
        UC6((Registrar pagamento))
        UC7((Consultar relatórios))
    end
    F --- UC1
    F --- UC2
    F --- UC3
    F --- UC4
    F --- UC5
    F --- UC6
    F --- UC7
```

### Fluxo principal — UC03: Registrar ordem de serviço

1. O funcionário escolhe a opção **Ordens de serviço** no menu principal.
2. Seleciona a opção de cadastrar uma nova OS.
3. O sistema apresenta os veículos cadastrados.
4. O funcionário informa o identificador do veículo.
5. Informa o problema, o diagnóstico e o serviço.
6. Informa, se houver, a descrição da peça, quantidade e valor unitário.
7. Informa o valor da mão de obra.
8. O sistema calcula o total e registra a OS como Aberta e Pendente.

**Fluxo alternativo:** se não houver veículo cadastrado ou o identificador informado não corresponder a um veículo, o sistema informa o problema e não cria a OS.

## 7. Produto Mínimo Viável (MVP)

A primeira versão inclui:

- Cadastro, consulta e atualização de clientes.
- Cadastro e consulta de veículos.
- Registro, listagem e consulta detalhada de ordens de serviço.
- Registro simples de uma peça e mão de obra por OS.
- Cálculo do valor total da OS.
- Acompanhamento do reparo: Aberta, Em andamento e Concluída.
- Situação do pagamento: Pendente ou Pago.
- Relatório resumido de ordens e faturamento recebido.
- Salvamento local dos dados em JSON.
- Navegação por menus textuais no terminal.

### Fora do MVP

- Controle completo de estoque.
- Agendamento de serviços.
- Controle de despesas.
- Pagamentos parcelados.
- Login e permissões de usuários.
- Envio automático de mensagens.
- Interface gráfica e acesso simultâneo por vários usuários.

## 8. Modelagem dos dados

O programa utiliza listas separadas de dicionários:

- `clientes`: cada dicionário representa um cliente e contém identificador, nome e telefone.
- `veiculos`: cada dicionário representa um veículo e guarda `id_cliente`, além de placa, modelo, cor e motorização.
- `ordens`: cada dicionário representa uma ordem e guarda `id_veiculo`, problema, diagnóstico, serviço, peças, mão de obra, total, status e situação do pagamento.
- `pecas`: lista de peças registrada dentro de cada ordem de serviço.

Os identificadores fazem a ligação entre os registros. Assim, uma OS aponta para um veículo e o veículo aponta para seu cliente. Isso evita repetir todos os dados do cliente dentro de cada ordem.

## 9. Estruturas de Python utilizadas

| Estrutura | Onde aparece no projeto |
|---|---|
| `if/elif/else` | Escolha das opções dos menus, validações, seleção de status e situação do pagamento. |
| `while` | Repetição dos menus até o usuário escolher voltar ou sair; validação de entradas. |
| `for` | Percorrer clientes, veículos, ordens e peças para listar, localizar e calcular valores. |
| Subprogramas | Funções para cadastrar, atualizar, consultar, salvar, carregar, calcular e gerar relatórios. |
| Listas | Armazenamento de clientes, veículos, ordens e peças. |
| Strings | Nomes, telefones, placas, descrições, opções e mensagens. |
| Dicionários | Representação dos registros de clientes, veículos, ordens e peças. |
| Arquivos | `dados_mechmanager.json`, utilizado para persistir os dados entre execuções. |

O laço `while` é utilizado explicitamente para manter os menus em execução e permitir que o usuário realize várias operações antes de sair. O `for` percorre as listas de registros.

## 10. Como executar

**Requisitos:** Python 3 instalado. O projeto utiliza apenas módulos da biblioteca padrão do Python, sem necessidade de instalar pacotes externos.

1. Coloque o arquivo `mechmanager_cli.py` em uma pasta.
2. Abra o terminal nessa pasta.
3. Execute:

```bash
python mechmanager_cli.py
```

Em alguns ambientes, pode ser necessário utilizar:

```bash
python3 mechmanager_cli.py
```

Na primeira execução, o programa começa sem registros. Conforme os dados são cadastrados ou atualizados, eles são salvos no arquivo `dados_mechmanager.json`, criado na mesma pasta do programa. Esse arquivo deve ser mantido junto ao programa para que os dados sejam carregados nas próximas execuções.

## 11. Plano de atividades semanais

| Semana | Atividade |
|---|---|
| 1 | Leitura do capítulo, definição do problema e levantamento de demandas hipotéticas. |
| 2 | Definição dos requisitos funcionais e não funcionais, histórias de usuário e MVP. |
| 3 | Modelagem dos dados e elaboração dos casos de uso. |
| 4 | Desenvolvimento dos menus e cadastros de clientes e veículos. |
| 5 | Desenvolvimento das ordens de serviço e cálculo dos valores. |
| 6 | Implementação de status, pagamentos, relatórios e persistência em arquivo. |
| 7 | Testes, correções e preparação da apresentação. |

## 12. Roteiro para apresentação (10 a 15 minutos)

1. **Contexto e demandas (2 min):** explicar o cenário hipotético da oficina e as necessidades consideradas.
2. **Objetivos (1 min):** apresentar o que o MechManager pretende resolver.
3. **Requisitos e MVP (3 min):** mostrar os principais requisitos e o que entrou ou ficou fora da primeira versão.
4. **Demonstração (3 a 4 min):** executar o programa no terminal, cadastrar um cliente, cadastrar um veículo, criar uma OS, alterar status e pagamento e consultar o relatório.
5. **Estruturas no código (2 a 3 min):** mostrar exemplos de condicionais, laços `while` e `for`, funções, listas, strings, dicionários e arquivos JSON.
6. **Conclusão (1 min):** explicar o que foi atendido e as limitações da versão.

## 13. Limitações da versão acadêmica

- Os dados são armazenados localmente em JSON; não há banco de dados.
- O sistema é destinado a um único computador e não possui acesso simultâneo por vários funcionários.
- O controle de peças não representa estoque: as peças são informadas diretamente na OS.
- A versão atual permite registrar no máximo uma peça pelo fluxo de cadastro de cada OS.
- Não há funções para editar ou excluir veículos e ordens de serviço.
- O relatório de faturamento soma o valor das ordens marcadas como pagas; não é um sistema contábil.
- O sistema é um protótipo acadêmico e não foi projetado para uso comercial em produção.
