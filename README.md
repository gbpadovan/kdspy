# KDSpy - Ferramenta de Análise de Palavras-chave Amazon KDP

## 📋 Descrição

KDSpy é uma ferramenta de automação para análise de dados de palavras-chave e best-sellers da Amazon KDP (Kindle Direct Publishing). O projeto utiliza web scraping com Selenium e automação de interface com PyAutoGUI para extrair dados da extensão KDSpy e gerar relatórios em CSV.

A ferramenta foi desenvolvida para auxiliar autores e empreendedores a identificar oportunidades de nicho no mercado de livros Kindle, analisando competitividade de palavras-chave e ranking de best-sellers.

### 📜 Histórico

Este projeto foi elaborado em **2021** com a finalidade de auxiliar na pesquisa de palavras-chave para lançamento de ebooks na Amazon. A ferramenta foi criada para automatizar o processo manual de análise de competitividade e tendências de mercado, permitindo que autores independentes tomem decisões mais informadas sobre quais nichos explorar e como posicionar seus livros para máxima visibilidade.

## 🎯 Funcionalidades Principais

- **Automação de Navegação**: Controla o navegador Chrome via Selenium para navegar no site da Amazon
- **Integração com Extensão KDSpy**: Automatiza ações na extensão KDSpy usando PyAutoGUI
- **Extração de Dados**: Coleta informações sobre best-sellers e competitividade de palavras-chave
- **Exportação de Dados**: Gera arquivos CSV com os dados coletados
- **Análise de Categorias**: Processa categorias de livros do Amazon KDP
- **Logging Avançado**: Registra todas as operações para auditoria e debugging

## 🏗️ Arquitetura

### Estrutura de Pastas

```
kdspy/
├── classes/                      # Classes principais do projeto
│   ├── tasks.py                 # Tarefas de automação (busca, extração, exportação)
│   ├── kdspy.py                 # Interações com a extensão KDSpy
│   ├── elements.py              # Manipulação de elementos HTML/DOM
│   ├── bscategories.py          # Gerenciamento de categorias Amazon
│   ├── analytics.py             # Análise de dados coletados
│   ├── advanced_logger.py       # Sistema de logging avançado
│   ├── logging_records.py       # Registro de operações
│   └── kdspy_buttons/           # Imagens dos botões para localização visual
├── drivers/                      # WebDriver do Chrome
├── data/                         # Dados coletados e processados
├── logs/                         # Arquivos de log
├── tables/                       # Tabelas de referência
├── kdspy.ipynb                  # Notebook principal com exemplos de uso
├── kdspy_analytics.ipynb        # Análise avançada de dados
├── kdspy_audible.ipynb          # Extensão para Audible
└── kdspy_get_reviews.ipynb      # Coleta de reviews
```

### Classes Principais

#### **Driver**
Classe principal que gerencia o navegador Selenium e coordena todas as operações.

```python
driver = Driver()
driver.task.open_browser()
driver.task.set_usa_address()
driver.task.get_best_sellers_csv()
driver.end_session()
```

**Métodos principais:**
- `wait(sec)`: Pausa a execução por um tempo determinado
- `end_session()`: Finaliza o navegador

#### **Tasks**
Gerencia tarefas de automação no site da Amazon.

**Métodos principais:**
- `open_browser()`: Abre o navegador e fecha pop-ups da extensão
- `set_usa_address()`: Define o endereço para um CEP nos EUA (19149)
- `search_for_keyword(keyword, sleep)`: Busca uma palavra-chave
- `get_best_sellers_csv(categories)`: Extrai dados de best-sellers em CSV
- `extract_data(keyword)`: Extrai dados de uma palavra-chave específica
- `turn_capslock_off()`: Desativa Caps Lock (Windows)

#### **Kdspy**
Automatiza ações na extensão KDSpy usando localização visual de botões.

**Métodos principais:**
- `action(ID)`: Executa ações na extensão
  - `'open'`: Abre a extensão
  - `'close'`: Fecha a extensão
  - `'export'`: Exporta dados
  - `'best_sellers'`: Acessa best-sellers
  - `'pull_results'`: Puxa resultados
  - `'word_cloud'`: Gera nuvem de palavras
  - `'keywords_search'`: Busca de palavras-chave

#### **Elements**
Manipula elementos HTML específicos no site.

**Métodos principais:**
- `press_local()`: Clica em botão de localização
- `filling_zip()`: Preenche campo de CEP
- `press_apply()`: Aplica configurações
- `insert_keyword_textbox(keyword)`: Digita palavra-chave
- `press_submit_search()`: Submete busca

#### **Bscategories**
Gerencia categorias de livros do Amazon KDP.

Carrega e processa uma tabela de categorias e palavras-chave para análise.

## 🚀 Como Usar

### Pré-requisitos

- Python 3.8+
- Google Chrome instalado
- Extensão KDSpy instalada no Chrome
- Windows (devido a dependências específicas como `ctypes.WinDLL`)

### Instalação

1. Clone o repositório
2. Instale as dependências:

```bash
pip install selenium pyautogui pillow pandas numpy
```

3. Configure os caminhos no arquivo `kdspy.ipynb`:
   - `_DRIVER_PATH`: Caminho para o chromedriver
   - `_PROFILE_PATH`: Perfil do Chrome
   - `_CRX_KDSPY_PATH`: Caminho da extensão KDSpy
   - `_DOWNLOAD_PATH`: Pasta de downloads

### Exemplo Básico

```python
from classes.driver import Driver

# Inicializa o driver
drv = Driver()

# Desativa Caps Lock
drv.task.turn_capslock_off()

# Abre o navegador
drv.task.open_browser()
drv.wait(5)

# Define endereço para EUA
drv.task.set_usa_address()
drv.wait(2)

# Extrai dados de best-sellers
drv.task.get_best_sellers_csv()

# Finaliza
drv.end_session()
```

### Exemplo com Palavras-chave Específicas

```python
drv = Driver()
drv.task.open_browser()
drv.wait(5)

# Extrai dados de uma palavra-chave específica
keyword = "how to be a good mother"
drv.task.extract_data(keyword)

drv.end_session()
```

### Exemplo com Múltiplas Categorias

```python
drv = Driver()
drv.task.turn_capslock_off()
drv.task.open_browser()
drv.wait(5)
drv.task.set_usa_address()
drv.wait(2)

# Busca a partir de um índice específico
search_for = drv.cat.table.bs_keywords.iloc[13:]
drv.task.get_best_sellers_csv(categories=search_for)

drv.end_session()
```

## 📊 Fluxo de Operação

1. **Inicialização**: Cria instância do Driver com configurações do Chrome
2. **Navegação**: Abre o site KDSpy e configura localização (EUA)
3. **Busca**: Insere palavra-chave e executa busca
4. **Coleta**: Abre extensão KDSpy e puxa resultados
5. **Análise**: Processa dados e detecta status (verde/amarelo/vermelho)
6. **Exportação**: Exporta dados em formato CSV
7. **Finalização**: Fecha navegador e libera recursos

## 🔧 Configuração

### Variáveis Importantes

- **`_DRIVER_PATH`**: Caminho absoluto do chromedriver.exe
- **`_PROFILE_PATH`**: Perfil do usuário Chrome para manter cookies/login
- **`_CRX_KDSPY_PATH`**: Caminho da extensão KDSpy (.crx)
- **`_DOWNLOAD_PATH`**: Pasta onde arquivos CSV serão salvos
- **`zip_code`**: CEP padrão para localização (19149 = Filadélfia, EUA)

### Opções do Chrome

```python
chrome_options.add_argument(f"user-data-dir={_PROFILE_PATH}")
chrome_options.add_argument("--incognito")
chrome_options.add_argument("--start-maximized")
chrome_options.add_argument('window-size=1366x768')
chrome_options.add_argument("--force-renderer-accessibility")
chrome_options.add_extension(_CRX_KDSPY_PATH)
```

## 📈 Análise de Dados

### Critério de Seleção de Palavras-chave

Baseado em metodologia de Ben Chinnock para livros de baixo conteúdo:

1. **Bom Ranking**: Verificar posição nos resultados de busca
2. **Baixa Competitividade**: Menos de 1000 competidores
3. **Relevância**: Usar palavras-chave genéricas de alta procura

### Fontes de Palavras-chave

- [Enchanted Learning](https://enchantedlearning.com/wordlist/): Listas de palavras-chave genéricas
- Categorias: school, science, food, animals, jobs, sports, musical instruments

## 📝 Notebooks Inclusos

- **kdspy.ipynb**: Notebook principal com exemplos de uso
- **kdspy_analytics.ipynb**: Análise avançada e visualizações de dados
- **kdspy_audible.ipynb**: Extensão para análise de audiolivros Audible
- **kdspy_get_reviews.ipynb**: Coleta e análise de reviews

## ⚠️ Limitações e Considerações

1. **Dependência Visual**: A extensão KDSpy requer que a janela do Chrome esteja sempre visível
2. **Plataforma**: Desenvolvido para Windows (usa `ctypes.WinDLL`)
3. **Timing**: Requer ajustes de tempo de espera (`sleep`) conforme velocidade da internet
4. **Manutenção**: Mudanças no site da Amazon podem quebrar seletores
5. **Detecção**: Amazon pode bloquear automação agressiva

## 📚 Referências

- [Selenium WebDriver Documentation](https://www.selenium.dev/documentation/)
- [PyAutoGUI Documentation](https://pyautogui.readthedocs.io/)
- [Amazon KDP](https://kdp.amazon.com/)
- [KDSpy Extension](https://kindlespy.com/)

## 📄 Licença

Projeto desenvolvido para análise de mercado e pesquisa de palavras-chave no Amazon KDP.

## ✍️ Última Atualização

- **Data**: 2021-04-06
- **Versão Python**: 3.8+

---

**Nota**: Este projeto é uma ferramenta de automação para fins de pesquisa e análise de mercado. Respeite os termos de serviço da Amazon e da extensão KDSpy ao utilizá-lo.
