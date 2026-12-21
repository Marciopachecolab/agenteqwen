# Publicação privada: estado e retomada

## Situação atual: publicação confirmada

Após o usuário criar o destino e ajustar o acesso, a consulta confirmou:

```powershell
rtk gh repo view Marciopachecolab/hibrido_leonard --json visibility
```

```json
{"visibility":"PRIVATE"}
```

O remoto foi associado somente ao Git interno. O envio foi feito com o helper
de autenticação do gh passado na própria chamada, sem escrever configuração
global ou copiar credenciais:

```powershell
rtk git -C C:/desenvolvimento/agenteqwen/hibrido_leonard -c credential.helper= -c 'credential.helper=!gh auth git-credential' push -u origin main
```

```text
branch 'main' set up to track 'origin/main'.
To https://github.com/Marciopachecolab/hibrido_leonard.git
 * [new branch]      main -> main
```

Conferência pela API e pelo Git local:

```powershell
rtk gh api repos/Marciopachecolab/hibrido_leonard/git/ref/heads/main --jq .object.sha
rtk git -C hibrido_leonard log -1 --format=%H
```

Ambos retornaram `230490916b9d1d7edad4e0122664ea5717625ae1`.
Este registro é uma atualização posterior ao primeiro envio e também deve
ser enviado. O SHA final da publicação fica comprovado no relatório da conversa,
evitando inserir no próprio commit um identificador que só existirá depois dele.

Os bloqueios e passos pendentes descritos a seguir são o histórico preservado
das tentativas anteriores. O destino já existe e o envio foi desbloqueado.

## Destino autorizado

`Marciopachecolab/hibrido_leonard`, com visibilidade privada. Não publicar
em outro repositório nem usar visibilidade pública. Usar apenas o Git interno
de `C:/desenvolvimento/agenteqwen/hibrido_leonard` para commits e envio.

## Resultado da tentativa após o login do usuário

O GitHub CLI autenticou corretamente na sessão Windows do proprietário.
A sessão isolada CodexSandboxOnline não teve o mesmo acesso à credencial.
Foi utilizada a sessão autorizada do proprietário; nenhuma credencial foi
extraída, copiada ou gravada pelo agente.

Comando de verificação:

```powershell
rtk gh auth status
```

Saída essencial na sessão do usuário:

```text
Logged in to github.com account Marciopachecolab (keyring)
Active account: true
Git operations protocol: https
```

Consulta do destino antes da criação:

```powershell
rtk gh repo view Marciopachecolab/hibrido_leonard --json visibility
```

```text
Could not resolve to a Repository with the name 'Marciopachecolab/hibrido_leonard'.
```

Tentativa de criação privada, dentro do Git interno:

```powershell
rtk gh repo create Marciopachecolab/hibrido_leonard --private --description 'Motor de derivacao fonetica do latim ao frances e documentacao das avaliacoes' --source . --remote origin
```

```text
GraphQL: Resource not accessible by personal access token (createRepository)
```

Tentativa pela API REST oficial:

```powershell
rtk gh api --method POST user/repos -f name=hibrido_leonard -F private=true -F auto_init=false --jq .html_url
```

```text
Resource not accessible by personal access token (HTTP 403)
```

Os dois métodos foram recusados. O repositório não foi criado, não há remoto
configurado pelo agente e nenhum commit foi enviado. Essa recusa veio do
GitHub, não de uma revisão automática de aprovação de ferramentas.

## Como desbloquear

O usuário pode criar pela interface do GitHub um repositório **privado e vazio**,
sem README, licença ou gitignore, com o nome exato `hibrido_leonard`, na conta
Marciopachecolab. Alternativamente, pode habilitar a permissão de criação no
token usado pelo gh.

Segundo a [documentação oficial do GitHub](https://docs.github.com/en/rest/repos/repos#create-a-repository-for-the-authenticated-user),
tokens refinados precisam de Administration de escrita ou Repository creation
de escrita para essa criação. Para enviar os commits, será necessário também
acesso ao destino e permissão de escrita de conteúdo. Conceder acesso somente
ao repositório necessário quando ele já existir. Não enviar tokens na conversa.

## Passos seguintes registrados antes do desbloqueio

1. Confirmar acesso ao destino e visibilidade privada.
2. Confirmar que o topo do Git local é hibrido_leonard.
3. Associar o remoto ao Git interno, se ainda estiver ausente.
4. Enviar main sem force e sem modificar o repositório principal.
5. Conferir que o SHA remoto corresponde ao local e que a visibilidade é privada.
6. Atualizar ESTADO com o resultado real, registrar e enviar a atualização.

Não executar novas avaliações fonéticas para publicar documentos. O manifesto
original e os resultados de medições permanecem preservados.
