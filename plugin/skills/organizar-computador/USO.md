# Organização local opcional

Use Python 3.10+ numa pasta local controlada, sem outros processos alterando os arquivos. Faça backup. Use arquivos regulares no mesmo volume e caminhos relativos à raiz. Fora do Windows, o volume precisa aceitar links físicos. Exclua projetos, pastas sincronizadas, links, arquivos sensíveis e destinos ocupados. A classificação e verificação de duplicados entre candidatos são responsabilidade de quem prepara a lista. Resolva colisões antes da simulação. Não use planos recebidos de terceiros.

Crie `pares.json` fora da pasta organizada, em UTF-8, por exemplo:

```json
[{"origem":"nota.txt","destino":"Notas/nota.txt","classe":"recurso"}]
```

Execute na pasta do utilitário. Substitua PASTA e os caminhos pelos valores locais.

```sh
python organizar.py simular PASTA pares.json
```

Isso lê os arquivos e gera `pares.plano.json` ao lado da lista, sem mover nada. A simulação recusa um destino em que alguma pasta do caminho já existe como arquivo, e o `mover` e o `desfazer` repetem essa conferência para todo o lote antes de registrar o primeiro movimento. A identidade registra volume, identificador, tamanho, modificação em nanossegundos e SHA-256. Confira todo o plano. Somente após aprovação explícita, substitua HASH pelo SHA-256 exibido. O hash vincula a execução ao plano, sem substituir a autorização humana.

```sh
python organizar.py mover PASTA pares.plano.json --aprovar HASH --lote 1
python organizar.py estado PASTA pares.plano.json
python organizar.py mover PASTA pares.plano.json --aprovar HASH
```

Repita o último comando em lotes de até 50 por padrão. O log SQLite local em `_registro-organizacao/` associa cada ID ao plano. Preserve ambos. Após interrupção, confira caminhos e log, depois repita a ação. No Windows, o utilitário renomeia o arquivo sem substituir um destino ocupado. Nos demais sistemas, cria o novo vínculo, verifica a identidade e só então retira o nome antigo. Nos dois casos, confere a identidade e o conteúdo antes de registrar a conclusão. Se houver conflito, pare e revise sem forçar. Não execute em paralelo.

Para reverter, após autorização, repita em lotes até terminar:

```sh
python organizar.py desfazer PASTA pares.plano.json --aprovar HASH
```

O utilitário preserva pastas criadas e o registro. Não reutilize plano já desfeito. Diante de falhas de disco, restaure a partir do backup.
