# Python Modules

Repositório com os exercícios dos **módulos de Python** da **42**. Todos os módulos fazem parte do **Common Core**, na **Milestone 3**, e cada um deles corresponde a um projeto dessa etapa.

Os módulos formam uma progressão: começam com funções e entrada/saída básicas e terminam com validação de dados com Pydantic, passando por orientação a objetos, exceções, arquivos, módulos, ambientes virtuais e padrões de projeto.

## Índice

| Módulo | Tema |
| --- | --- |
| [module00](#module00--primeiros-passos-em-python) | Primeiros passos: funções, entrada, condições e laços |
| [module01](#module01--orientação-a-objetos) | Orientação a objetos |
| [module02](#module02--tratamento-de-exceções) | Tratamento de exceções |
| [module03](#module03--estruturas-de-dados) | Estruturas de dados, geradores e comprehensions |
| [module04](#module04--arquivos-e-streams) | Arquivos e streams |
| [module05](#module05--polimorfismo-e-classes-abstratas) | Polimorfismo, classes abstratas e Protocol |
| [module06](#module06--pacotes-e-imports) | Pacotes, módulos e imports |
| [module07](#module07--padrões-de-projeto) | Padrões de projeto e herança múltipla |
| [module08](#module08--ambientes-virtuais-e-dependências) | Ambientes virtuais, dependências e configuração |
| [module09](#module09--validação-de-dados-com-pydantic) | Validação de dados com Pydantic |

---

## module00 — Primeiros passos em Python

**Resumo:** exercícios curtos com tema de jardim (`ft_hello_garden`, `ft_plot_area`, `ft_harvest_total`, `ft_water_reminder`, `ft_seed_inventory`, entre outros). Cada exercício é uma função que lê dados do usuário e imprime um resultado.

**Conceitos aprendidos:**

- Definição e chamada de funções com `def`
- Saída com `print` e entrada com `input()`
- Conversão de tipos (`int(...)`) e operações aritméticas
- Formatação de texto com f-strings
- Condicionais `if` / `else`
- Laços com `while`
- Recursão, comparada com a versão iterativa do mesmo problema (`ft_count_harvest_iterative` e `ft_count_harvest_recursive`)
- Parâmetros com valor padrão
- Type hints (`str`, `int`, `-> None`)
- `match` / `case` (structural pattern matching)

---

## module01 — Orientação a objetos

**Resumo:** os exercícios evoluem a partir de uma classe `Plant`, que ganha comportamento, proteção de dados, subclasses e estatísticas ao longo dos exercícios.

**Conceitos aprendidos:**

- Bloco `if __name__ == "__main__":` para separar o código reutilizável do ponto de entrada
- Criação de classes, construtor `__init__`, atributos de instância e métodos
- Valores padrão no construtor e criação de várias instâncias
- Encapsulamento: atributos "privados" por convenção (`_height`, `_age_days`), com getters e setters que validam os valores (rejeitam altura e idade negativas)
- Herança (`Flower`, `Tree`, `Vegetable` e `Seed` herdam de `Plant`)
- `super()` para reaproveitar o comportamento da classe pai
- Sobrescrita de métodos (`show`, `grow`, `age`, `bloom`) e polimorfismo
- `@staticmethod` (`verifiy_age`) e `@classmethod` (`Plant.anonymous()`, usado como construtor alternativo)
- Classe aninhada (`Plant.Stats`) para contar chamadas de métodos
- Função que aceita qualquer objeto da hierarquia (`display_statistics_any`)

---

## module02 — Tratamento de exceções

**Resumo:** uma sequência sobre como fazer o programa falhar de forma controlada, com o tema de temperatura e rega de plantas.

**Conceitos aprendidos:**

- `try` / `except` para capturar erros sem derrubar o programa (`ft_first_exception`)
- `raise` para lançar erros próprios, como `ValueError` com mensagem personalizada (`ft_raise_exception`)
- Captura de vários tipos de erro com blocos `except` separados: `ZeroDivisionError`, `FileNotFoundError`, `ValueError` e `TypeError` (`ft_different_errors`)
- Acesso à mensagem do erro com `except ... as e`
- Exceções personalizadas e hierarquia de exceções: `GardenError` como base, `PlantError` e `WaterError` como filhas, e captura de todas pela classe base (`ft_custom_errors`)
- `finally` para garantir a limpeza de recursos, mesmo quando há erro ou `return` (`ft_finally_block`)

---

## module03 — Estruturas de dados

**Resumo:** exercícios com tema de jogo (pontuações, coordenadas, conquistas, inventário e eventos), usando as estruturas de dados nativas do Python.

**Conceitos aprendidos:**

- Argumentos de linha de comando com `sys.argv` (`ft_command_quest`)
- Listas e funções embutidas (`sum`, `max`, `min`, `len`), com validação de entradas inválidas (`ft_score_analytics`)
- Tuplas, desempacotamento e leitura repetida da entrada até ela ser válida; uso do módulo `math` para calcular distâncias (`ft_coordinate_system`)
- Conjuntos (`set`) e suas operações: `union`, `intersection` e `difference`, usadas para comparar as conquistas de vários jogadores (`ft_achievement_tracker`)
- Dicionários: inserção, atualização, `keys()`, `values()`, detecção de chaves duplicadas e cálculo de porcentagens (`ft_inventory_system`)
- Geradores com `yield` e `Generator` do módulo `typing`, que produzem dados sob demanda, inclusive em um fluxo infinito (`ft_data_stream`)
- List comprehensions e dict comprehensions, com filtros por condição (`ft_data_alchemist`)
- Geração de dados aleatórios com o módulo `random`

---

## module04 — Arquivos e streams

**Resumo:** leitura, transformação e gravação de arquivos de texto, com tratamento dos erros de acesso.

**Conceitos aprendidos:**

- Abrir, ler e fechar arquivos com `open()`, `read()` e `close()` (`ft_ancient_text`)
- Modos de abertura de arquivo (`"r"` e `"w"`) e escrita com `write()`
- Tratamento de `FileNotFoundError`, `PermissionError` e `IsADirectoryError`
- Manipulação de texto com `splitlines()` e `join()`
- Fluxos padrão: `sys.stdin`, `sys.stdout` e `sys.stderr`, enviando mensagens de erro para o `stderr` (`ft_stream_management`)
- Gerenciador de contexto com `with open(...)`, que fecha o arquivo automaticamente
- Captura de `OSError`, a classe mais geral dos erros de arquivo, e retorno de uma tupla `(sucesso, mensagem)` (`ft_vault_security`)

---

## module05 — Polimorfismo e classes abstratas

**Resumo:** um sistema de processamento de dados em três etapas, cada uma construída sobre a anterior: `data_processor`, `data_stream` e `data_pipeline`.

**Conceitos aprendidos:**

- Classes abstratas com `ABC` e `@abstractmethod`, que definem um contrato (`validate`, `ingest`) que as subclasses precisam cumprir
- Polimorfismo: `NumericProcessor`, `TextProcessor` e `LogProcessor` tratam tipos de dados diferentes pela mesma interface
- Verificação de tipos com `isinstance`, inclusive para listas e dicionários aninhados
- Composição: a classe `DataStream` registra vários processadores e envia cada dado ao primeiro que o aceita (usando o `for ... else`)
- Um estado compartilhado na classe base (`rank`, `total_processed`, `storage`) com comportamento comum já implementado
- `typing.Protocol` para definir uma interface estrutural, sem precisar de herança (`ExportPlugin`)
- Padrão de plugins, com `CSVExportPlugin` e `JSONExportPlugin` trocáveis sem mudar o pipeline
- Uso de `Any` e de uniões de tipos (`int | float | list[...]`) nos type hints

---

## module06 — Pacotes e imports

**Resumo:** um pacote chamado `alchemy`, com subpacotes `grimoire` e `transmutation`, e uma série de scripts (`ft_alembic_*`, `ft_distillation_*`, `ft_transmutation_*` e `ft_kaboom_*`) que importam o mesmo conteúdo de formas diferentes.

**Conceitos aprendidos:**

- Diferença entre `import modulo` e `from modulo import nome`
- Estrutura de pacotes com `__init__.py`
- Imports relativos (`from .elements import ...`, `from ..potions import ...`) e absolutos (`from alchemy.elements import ...`)
- `__all__`, que controla o que fica visível quando o pacote é importado (por isso `alchemy.create_earth()` falha em `ft_alembic_4`)
- Alias de importação (`healing_potion as heal`)
- Reexportação de nomes no `__init__.py` para oferecer uma interface mais simples do pacote
- Imports circulares: `dark_spellbook` e `dark_validator` importam um ao outro e causam erro (`ft_kaboom_1`)
- Solução para o import circular com import tardio, dentro da função (`light_spellbook`)
- Subpacotes aninhados e acesso por caminho completo (`alchemy.transmutation.recipes`)

---

## module07 — Padrões de projeto

**Resumo:** um sistema de criaturas e batalhas, dividido em três exercícios (`ex0`, `ex1`, `ex2`) e executado por `battle.py`, `capacitor.py` e `tournament.py`.

**Conceitos aprendidos:**

- **Abstract Factory / Factory Method:** `CreatureFactory` e suas fábricas (`FlameFactory`, `AquaFactory`, `HealingCreatureFactory`, `TransformCreatureFactory`) criam criaturas base e evoluídas sem que o código que as usa conheça as classes concretas
- **Herança múltipla e mixins de capacidades:** `Sproutling(HealCapability, Creature)` e `Shiftling(TransformCapability, Creature)` combinam uma capacidade com a criatura base
- Inicialização explícita de cada classe pai (`Creature.__init__(...)` e `TransformCapability.__init__(...)`)
- **Strategy:** `NormalStrategy`, `AggressiveStrategy` e `DefensiveStrategy` encapsulam o comportamento de batalha e podem ser trocadas
- Validação da estratégia com `isinstance` e uma exceção própria, `InvalidStrategyError`, que interrompe o torneio
- Organização do código em pacotes (`ex0`, `ex1`, `ex2`) e imports entre eles
- Composição de objetos em estruturas como `list[tuple[Creature, BattleStrategy]]`

---

## module08 — Ambientes virtuais e dependências

**Resumo:** como isolar um projeto, declarar as suas dependências e separar a configuração do código.

**Conceitos aprendidos:**

- **Ambientes virtuais (`venv`):** detectar se o programa roda dentro de um, comparando `sys.prefix` com `sys.base_prefix`, e mostrar o caminho do `site-packages` (`construct.py`)
- **Gerenciamento de dependências:** `requirements.txt` (usado com `pip`) e `pyproject.toml` (usado com Poetry), com a diferença entre os dois formatos
- Verificação de pacotes instalados com `importlib.metadata.version` e tratamento de `PackageNotFoundError` (`loading.py`)
- Uso de bibliotecas de dados: `pandas` (DataFrame), `numpy` (cálculo vetorizado) e `matplotlib` (gráfico salvo em PNG)
- Configurações do `mypy` e do `pyright` no `pyproject.toml`
- **Variáveis de ambiente:** `os.getenv` e a biblioteca `python-dotenv` com `load_dotenv()` (`oracle.py`)
- Boas práticas de segurança: segredos em um arquivo `.env`, ignorado pelo Git (`.gitignore`), e um `.env.example` versionado como modelo

---

## module09 — Validação de dados com Pydantic

**Resumo:** modelos de dados com tema espacial (`SpaceStation`, `AlienContact` e `SpaceMission`) que validam os dados de entrada automaticamente.

**Conceitos aprendidos:**

- Modelos com `pydantic.BaseModel` e atributos tipados
- Restrições de campo com `Field`: `min_length`, `max_length`, `ge` e `le`, e valores padrão (`default`)
- Campos opcionais com `str | None`
- Enumerações com `Enum` (`ContactType`, `Rank`) como tipo de campo
- Validações de regras de negócio que envolvem vários campos, com `@model_validator(mode="after")` (por exemplo, contatos físicos precisam ser verificados e missões precisam de um comandante ou capitão)
- Modelos aninhados: `SpaceMission` contém uma lista de `CrewMember`
- Tratamento de `ValidationError` e leitura das mensagens com `e.errors()`
- Trabalho com datas por meio de `datetime`

---

## Como executar

Cada exercício é um script independente. Execute-o dentro da pasta do módulo, por exemplo:

```bash
python3 module03/ex1/ft_score_analytics.py 10 20 30
python3 module07/tournament.py
python3 module09/ex0/space_station.py
```

Os módulos 08 e 09 exigem bibliotecas externas. Crie um ambiente virtual e instale as dependências antes de executar:

```bash
python3 -m venv matrix_env
source matrix_env/bin/activate
pip install -r module08/ex1/requirements.txt
pip install python-dotenv pydantic
```
