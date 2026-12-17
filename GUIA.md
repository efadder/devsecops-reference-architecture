# Software Supply Chain Security

## A nova compilação corresponde ao manifesto aprovado?

A equipe de release pode comparar o inventário de uma compilação com uma lista aprovada. O exercício separa divergência de versão, componente ausente e biblioteca adicional.

### Como executar

1. Use **Code → Download ZIP** no GitHub e extraia a pasta. Também é possível clonar o repositório.
2. Abra o terminal na pasta que contém `run.py`. Confira a versão com `python --version`. Use Python 3.11 ou superior. Se necessário, substitua `python` por `py -3` no Windows ou `python3` no Linux e no macOS.
3. Execute os comandos abaixo em ordem. A demonstração principal usa só a biblioteca padrão e dados fictícios.

```sh
python run.py --check
python retest.py
python -m unittest discover -v
```

A primeira verificação deve exibir `Verified`. O reteste imprime a comparação e cria [o relatório local](#como-ler-o-resultado). A suíte termina com `OK`. Encontrar uma decisão de bloqueio no exemplo é compatível com um teste bem-sucedido.

### Como ler o resultado

Abra `local/retest/index.html` no navegador. Compare a tabela inicial e a lista de mudanças. Nos cartões abaixo, filtre por decisão e abra os detalhes para ver evidência, responsável e ação. O arquivo `local/retest/comparison.json` permite conferir os dados usados no relatório.

A segunda compilação inclui a biblioteca que faltava e ajusta a versão de lab-core. As divergências e ausências passam de 1 para 0 em cada grupo. A biblioteca lab-extra continua sem aprovação.

| Resultado | Como interpretar |
|---|---|
| HOLD | Interromper ou escalar a decisão indicada. |
| REVIEW | Pedir evidência ou uma avaliação humana. |
| CLEAR | O item atendeu ao critério específico na simulação. |
| Missing on retest | O item anterior sumiu. Conferir escopo e coleta antes de concluir. |
| Details changed | A classificação permaneceu igual, mas algum detalhe mudou. |

### Como testar outra hipótese

Compare a [entrada inicial](examples/input.json) e o [reteste](examples/retest.json). Depois dos comandos acima, faça uma cópia do segundo arquivo.

```sh
python -c "from shutil import copyfile; copyfile('examples/retest.json', 'local/variante.json')"
```

Em `bom.components`, altere a versão de lab-core para `2.1.0` e o campo `purl` para `pkg:pypi/lab-core@2.1.0`. Mantenha o manifesto. Deve surgir um HOLD por divergência de versão.

```sh
python retest.py --before examples/retest.json --after local/variante.json --out local/variante
```

Confira `local/variante/index.html`. Para voltar à demonstração, rode `python retest.py`. Use uma pasta diferente a cada comparação que queira preservar. O comando de cópia substitui uma variante anterior de mesmo nome.

### Como usar a evidência

Peça à engenharia de release a justificativa para a dependência extra, o inventário gerado pela compilação e a evidência de origem. A [demonstração de assinatura](signing.md) é opcional e usa uma chave temporária. Validar a assinatura não aprova automaticamente as dependências.

Registre a revisão do código, o escopo, os dois hashes de entrada, a decisão, a justificativa, o responsável e a data do próximo teste. O hash identifica os arquivos usados. A origem e a autorização precisam de confirmação separada.

### Diagnóstico rápido

- Se faltar um arquivo, confira a pasta atual e os caminhos passados na linha de comando.
- Se `--check` falhar, compare as entradas e o código com uma cópia limpa da mesma revisão antes de alterar qualquer referência.
- Se o comando retornar 2, confira a mensagem e a estrutura do JSON. Use UTF-8, chaves únicas e até 16 MiB por entrada. Desconsidere relatórios de uma execução anterior.
- Para estudar um cenário isolado, rode `python run.py` e abra `local/index.html`. A opção `--require-clear` devolve 1 quando pelo menos uma decisão exige análise ou bloqueio. Essa regra inclui todas as alternativas do exemplo.

Os arquivos gerados podem conter informações do cenário. Trabalhe com dados fictícios ou devidamente autorizados e minimizados. Mantenha entradas e saídas privadas fora do controle de versão.
