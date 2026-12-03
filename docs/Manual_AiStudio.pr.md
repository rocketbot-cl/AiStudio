



# AiStudio

Módulo para trabalhar com a API do Ai Studio Rocketbot

*Read this in other languages: [English](Manual_AiStudio.md), [Português](Manual_AiStudio.pr.md), [Español](Manual_AiStudio.es.md)*

![banner](imgs/Banner_AiStudio.png)
## Como instalar este módulo

Para instalar o módulo no Rocketbot Studio, pode ser feito de duas formas:
1. Manual: __Baixe__ o arquivo .zip e descompacte-o na pasta módulos. O nome da pasta deve ser o mesmo do módulo e dentro dela devem ter os seguintes arquivos e pastas: \__init__.py, package.json, docs, example e libs. Se você tiver o aplicativo aberto, atualize seu navegador para poder usar o novo módulo.
2. Automático: Ao entrar no Rocketbot Studio na margem direita você encontrará a seção **Addons**, selecione **Install Mods**, procure o módulo desejado e aperte instalar.


## Descrição do comando

### Login

Login no Ai Studio
|Parâmetros|Descrição|exemplo|
| --- | --- | --- |
|API Key|API Key gerada no Ai Studio.|eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.ey...|
|Servidor|Servidor do Ai Studio a ser utilizado.|PROD|
|Atribuir resultado à variável|Variável onde o resultado será armazenado.|Variável|

### Obter tasks

Obtém as tasks do usuário
|Parâmetros|Descrição|exemplo|
| --- | --- | --- |
|Atribuir resultado à variável|Variável onde o resultado será armazenado.|Variável|

### Executar task

Executa uma task do usuário
|Parâmetros|Descrição|exemplo|
| --- | --- | --- |
|Task ID|ID da task a ser executada.|d0877abb7789b897e0b0|
|Modo de execução|Modo de execução da task. Wait for response espera a task terminar e retorna o resultado. Run in background executa a task em segundo plano e não espera terminar.|WAIT|
|Data de início (EMAIL task)|Data de início a partir da qual os e-mails serão pesquisados. Obrigatório no caso de a task ser do tipo EMAIL.|30/10/2021|
|Data de fim (EMAIL task)|Data de fim até a qual os e-mails serão pesquisados. Obrigatório no caso de a task ser do tipo EMAIL.|30/10/2021|
|Texto (tarefas do tipo texto)|Texto a ser enviado para processamento no AiStudio.|Lorem ipsum dolor sit amet consectetur adipiscing elit lacinia varius, facilisi venenatis ornare mattis eget nisl curae integer montes molestie, lectus felis ultricies tempor neque mauris nam aptent.|
|Arquivo de entrada|Arquivo que será enviado à task. Necessário caso a task precise.|Arquivo|
|Tempo para conectar (seg)|Segundos máximos para estabelecer a conexão com o AiStudio. Padrão 30.|30|
|Tempo máximo de resposta (seg)|Segundos máximos de espera da resposta da task. Padrão 300 (5 min). Se excedido, o comando gera um erro.|300|
|Atribuir resultado à variável|Variável onde o resultado será armazenado.|Variável|
|Retornar JSON detalhado|Se marcado, em vez do resultado/False é atribuído à variável um JSON com o formato {status, status_code, message, reason}.||

#### Migração: ativar "Retornar JSON detalhado"

Se o checkbox ficar desmarcado, nada muda. Ao marcá-lo, a variável **nunca vale `False`**: sempre traz um JSON `{status, status_code, message, reason}`. Antes de marcá-lo:

1. **Procure onde a variável do resultado é usada** (condições, outros comandos, logs, e-mails, arquivos).
2. **Altere as condições que comparam com `False`/`True`**: `{resultado} == False` passa a ser `{resultado}['status'] == False`. Caso contrário, a condição nunca é atendida.
3. **Altere onde você lê os dados da task**: agora estão dentro de `message`. `{resultado}['data']` passa a ser `{resultado}['message']['data']`.
4. **O tratamento de erros continua igual**: se a task falhar, o comando continua lançando o erro (Try/Catch). No Catch você pode ler o motivo em `{resultado}['reason']` e o código HTTP em `{resultado}['status_code']`.
5. **Revise onde você exibe ou salva a variável inteira** (logs, e-mails, Excel, banco de dados): o conteúdo tem outro formato.
6. **Teste o robô duas vezes**: com uma task que funcione e forçando um erro (por exemplo, um Task ID inválido).

Para voltar atrás, desmarque o checkbox: o comando volta a funcionar como antes.

### Obter resultados

Obtém os resultados de uma task por ID
|Parâmetros|Descrição|exemplo|
| --- | --- | --- |
|Task ID|ID da task para obter resultados.|d0877abb7789b897e0b0|
|Atribuir resultado à variável|Variável onde o resultado será armazenado.|Variável|
