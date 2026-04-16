# Projeto Extensão Parse 3D

## Descrição

Este projeto é um sistema de gestão de estoque desenvolvido para controlar produtos importados e itens de impressão 3D. Foi criado como parte do Trabalho de Extensão do curso de Análise e Desenvolvimento de Sistemas (ADS) 2026, focado na localidade de Maranguape.

O sistema utiliza Streamlit para uma interface web interativa e Pandas para manipulação de dados, permitindo consultas rápidas e administração de estoque.

## Contexto de Extensão

O projeto foi desenvolvido para atender às necessidades de pequenos empreendedores e entusiastas de impressão 3D em Maranguape, oferecendo uma solução simples e eficiente para gerenciar seus estoques de produtos importados e itens relacionados à impressão 3D.

## Funcionalidades

### 📋 Visualizar Estoque

- **Busca por Nome**: Pesquise produtos em tempo real.
- **Filtro por Categoria**: Visualize itens específicos por categoria (Impressão 3D, Importados, Insumos, Outros).
- **Tabela Interativa**: Visualização clara com preços formatados em Real (R$).

### ⚙️ Painel de Controle

- **Criar (C)**: Adicione novos produtos ao estoque com nome, categoria, quantidade e preço.
- **Ler (R)**: Visualize todos os produtos registrados.
- **Atualizar (U)**: Edite qualquer produto existente através do painel de controle.
- **Deletar (D)**: Remova produtos do estoque quando necessário.

### 💾 Persistência de Dados

- **Armazenamento em CSV**: Os dados são salvos automaticamente no arquivo `estoque_parse3d.csv`.
- **Carregamento Automático**: Ao iniciar a aplicação, o estoque anterior é carregado automaticamente.

## Instalação

### Pré-requisitos

- Python 3.13 ou superior
- Gerenciador de pacotes `uv` (recomendado) ou `pip`

### Passos

1. Clone o repositório:

   ```bash
   git clone https://github.com/seu-usuario/projeto-extensao-parse3d.git
   cd projeto-extensao-parse3d
   ```

2. Instale as dependências:
   ```bash
   uv sync
   ```
   Ou com pip:
   ```bash
   pip install -r requirements.txt
   ```

## Uso

Para executar a aplicação:

```bash
streamlit run app.py
```

Acesse a aplicação no navegador através do link fornecido pelo Streamlit (geralmente `http://localhost:8501`).

### Interface com Abas

**Aba 1 - 📋 Visualizar Estoque**

- Digite no campo de busca para encontrar produtos por nome.
- Selecione uma categoria no filtro para visualizar itens específicos.
- A tabela atualiza automaticamente com os resultados.

**Aba 2 - ⚙️ Painel de Controle**

- **Cadastrar Novo Item**: Expanda a seção "Cadastrar Novo Item" para adicionar produtos.
- **Editar ou Remover Itens**: Selecione um produto existente e modifique seus dados ou exclua-o.
- Todos os dados são salvos automaticamente no arquivo CSV.

## Estrutura do Projeto

- `app.py`: Arquivo principal da aplicação Streamlit com interface e lógica de CRUD.
- `pyproject.toml`: Configuração do projeto e dependências.
- `estoque_parse3d.csv`: Arquivo de dados persistido (criado automaticamente).
- `README.md`: Este arquivo.
- `requirements.txt`: Lista de dependências Python (gerado via `uv`).

## Tecnologias Utilizadas

- **Streamlit**: Framework para aplicações web em Python.
- **Pandas**: Biblioteca para manipulação e análise de dados.
- **Python**: Linguagem de programação principal.

## Contribuição

Contribuições são bem-vindas! Para contribuir:

1. Faça um fork do projeto.
2. Crie uma branch para sua feature (`git checkout -b feature/nova-feature`).
3. Commit suas mudanças (`git commit -am 'Adiciona nova feature'`).
4. Push para a branch (`git push origin feature/nova-feature`).
5. Abra um Pull Request.

## Licença

Este projeto é distribuído sob a licença MIT. Veja o arquivo `LICENSE` para mais detalhes.

## Autor

Desenvolvido por Fernando Sousa como parte do Trabalho de Extensão - ADS 2026.
