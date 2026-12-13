# Agente Especialista em AppSec

## 1. Especialização do agente

O agente foi especializado em **Application Security (AppSec)**, com foco na identificação, análise e correção de vulnerabilidades em aplicações.

A escolha dessa especialização foi motivada pela proposta de utilizar o agente como ferramenta de apoio à análise de segurança de código, identificando falhas, explicando possíveis impactos e apresentando correções seguras.

O objetivo é que o agente não apenas identifique vulnerabilidades, mas também explique o raciocínio por trás da análise, utilizando referências como CWE e MITRE ATT&CK.

### Prompt inicial

```text
Atue como um Especialista em AppSec. Leia o arquivo app.py nesta pasta.
Identifique se existe alguma vulnerabilidade crítica, explique como
um atacante poderia explorá-la, cite a técnica correspondente no
MITRE ATT&CK e reescreva o código corrigindo a falha de forma segura.
```

## 2. Arquivos criados e alterados

Foi criada a pasta `vulnerability-analysis`, contendo os arquivos relacionados à especialização e à documentação do agente.

As alterações foram organizadas nos seguintes componentes:

- **Skill:** criada para orientar o agente na análise de vulnerabilidades, identificação de falhas e apresentação de possíveis correções.
- **Knowledge:** adicionado o arquivo `security-basics`, fornecendo conhecimentos fundamentais de segurança para auxiliar nas análises.
- **Persona:** modificada para estabelecer o comportamento e a identidade do agente como especialista em AppSec.
- **AGENTS.md:** alterado para definir instruções e orientações que direcionam a atuação do agente durante as tarefas.

## 3. Primeira avaliação realizada

Foi utilizado como exemplo um código Python responsável pela autenticação de usuários utilizando SQLite.

A análise identificou duas vulnerabilidades:

- **Falha de autenticação (CWE-287):** o código verificava `cursor.fetchone` sem executar o método. Como a referência ao método é verdadeira, o programa poderia conceder acesso sem confirmar a existência de uma combinação válida de usuário e senha.
- **Injeção de SQL (CWE-89):** os dados fornecidos pelo usuário eram inseridos diretamente na consulta SQL, permitindo que entradas maliciosas alterassem sua lógica.

A técnica MITRE ATT&CK associada ao cenário de exploração de uma aplicação exposta à rede é **T1190 — Exploit Public-Facing Application**.

### Correção apresentada

A correção proposta utiliza consultas parametrizadas, executa corretamente `fetchone()` e nega o acesso em caso de falha na consulta.

Também foi apresentada uma observação sobre o armazenamento de senhas: em aplicações reais, elas devem ser armazenadas utilizando algoritmos seguros de hash, em vez de serem comparadas diretamente com valores armazenados em texto puro.

## 4. Melhoria escolhida

A melhoria escolhida foi ampliar a atuação do agente para que ele também funcione como um **mentor de segurança**, auxiliando iniciantes na compreensão de problemas e na realização de avaliações defensivas.

A ideia surgiu a partir de uma situação em que foi solicitado auxílio para avaliar um servidor Ubuntu exposto à internet.

Em vez de presumir a existência de uma vulnerabilidade ou começar diretamente com comandos e possíveis correções, o agente foi orientado a primeiro compreender o cenário.

### Prompt utilizado

```text
É um servidor meu, de laboratório, usado para hospedar um site de testes.
Tenho acesso administrativo por SSH. Não recebi alertas nem observei
comportamento estranho; quero fazer uma avaliação inicial. Sou iniciante
em segurança.

Com essas informações, me guie como mentor: diga o que já sabemos,
o que ainda precisamos descobrir e quais seriam as três primeiras
verificações defensivas. Explique o motivo de cada uma em linguagem
simples. Não presuma que exista uma vulnerabilidade e não execute
nenhuma ação; quero entender o raciocínio primeiro.
```

### Objetivo da melhoria

Com essa mudança, o agente passa a considerar o contexto apresentado pelo usuário antes de recomendar qualquer procedimento.

A abordagem busca:

1. Identificar as informações já disponíveis sobre o ambiente.
2. Apontar quais informações ainda precisam ser descobertas.
3. Priorizar verificações defensivas adequadas ao cenário.
4. Explicar o motivo de cada verificação em linguagem acessível.
5. Evitar conclusões precipitadas e ações sem autorização.

## 5. Como executar o agente no Harness

Com os arquivos de especialização configurados, o agente pode ser executado no harness utilizado pelo projeto.

O procedimento geral consiste em:

1. Abrir o projeto no harness.
2. Carregar o agente com os arquivos de persona, knowledge e `AGENTS.md` configurados.
3. Disponibilizar a skill de análise de vulnerabilidades.
4. Enviar um prompt descrevendo a tarefa desejada.
5. Acompanhar a análise e as recomendações apresentadas pelo agente.

Para testar a especialização, pode-se utilizar o prompt inicial de análise do `app.py`. Para testar a melhoria, pode-se utilizar o cenário do servidor Ubuntu.

---

**Resultado esperado:** um agente especializado em AppSec capaz de analisar código, identificar vulnerabilidades, propor correções e orientar avaliações defensivas, adaptando suas explicações ao nível de conhecimento do usuário.
