# GeoGestão | MVP 1.0

Aplicação web de engenharia de custos de georreferenciamento rural. Interface baseada em `design-referencia.svg` e cálculo baseado na planilha de composição de custos 2024 – NE recebida do cliente. Não depende de CDN nem biblioteca JS externa.

## 1. Demonstração imediata

Abra `index.html` em um navegador moderno. O arquivo é autossuficiente (CSS, JavaScript e referências incorporados). Pode também ser publicado em hospedagem estática. Os dados são armazenados no `localStorage` do navegador, quando disponível. Em alguns navegadores, arquivos locais podem ter persistência limitada; use a hospedagem local ou exporte o backup em Relatórios. Não use o modo local para armazenar dados pessoais reais sem controles adicionais.

Para servir a versão estática por HTTP, na pasta do projeto execute:

```sh
python -m http.server 8080
```

Abra http://localhost:8080/ (uso local). Não exponha esse servidor à internet.

## 2. Fluxo de demonstração

1. Na Visão geral, confira o cenário original: 1.000 km, 300 dias de execução, duas equipes, nove profissionais, BDI de 22,97%, custo direto de R$ 1.278.068,69 e preço estimado de R$ 1.571.641,06.
2. Em Orçamentos, altere os parâmetros, clique em Salvar e recalcular, e confira o redimensionamento. Use Salvar versão para preservar o orçamento. Use Restaurar referência para voltar ao cenário do Excel.
3. Em Clientes e contratos, cadastre um cliente e um contrato vinculado a uma versão salva. O contrato guarda uma cópia dos parâmetros.
4. Em Equipes de campo, cadastre uma equipe e registre produção por contrato.
5. Em Financeiro, registre receitas e despesas por contrato. Pendências são separadas do saldo realizado.
6. Em Relatórios, emita a memória de cálculo ou acompanhamento contratual, imprima/salve em PDF usando o navegador e exporte CSV ou backup JSON. Importe backup somente de origem confiável.

## 3. Base Django (desenvolvimento)

O pacote inclui uma estrutura Django com login por sessão, CSRF, API autenticada e armazenamento de um workspace JSON por usuário. A interface usa o mesmo motor de cálculo do modo estático. SQLite é o padrão de desenvolvimento; PostgreSQL é configurável. A base Django foi verificada sintaticamente, mas não executada neste ambiente (Django não está instalado). Testes de autenticação e isolamento estão incluídos para execução local.

Recomenda-se Python 3.12 ou superior. Execute cada comando na pasta do projeto:

```sh
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux/macOS:

```sh
source .venv/bin/activate
```

Instale dependências:

```sh
python -m pip install -r requirements.txt
```

Crie as tabelas:

```sh
python manage.py migrate
```

Crie o primeiro usuário administrativo:

```sh
python manage.py createsuperuser
```

Execute os testes:

```sh
python manage.py test
```

Inicie o servidor de desenvolvimento:

```sh
python manage.py runserver
```

Acesse http://127.0.0.1:8000/ e entre com a conta criada. Para PostgreSQL, configure as variáveis `POSTGRES_DB`, `POSTGRES_USER`, `POSTGRES_PASSWORD`, `POSTGRES_HOST` e `POSTGRES_PORT` antes de executar migrate; o banco e o usuário precisam existir.

## 4. Estrutura

- `index.html`: versão estática autossuficiente, gerada pelo build.
- `style.css`: sistema visual responsivo.
- `app.js`: navegação, cálculos, formulários, CRUD, relatórios e persistência.
- `refs.json`: 41 referências de compras da planilha (6 GNSS L1/L2, 29 GPS de navegação, 6 marcos).
- `build.py`: recompila index.html e templates/app.html a partir dos arquivos fonte; execute `python build.py` após editar CSS/JS/referências.
- `geosite/`, `workspace/`, `templates/`: base Django, persistência e login.
- `design-referencia.svg`: wireframe fornecido pelo usuário.

## 5. Decisões de modelagem e limites

- O orçamento replica a metodologia original: BDI aditivo, 18,75 litros de diesel por caminhonete/dia, combustível em dias corridos, motocicletas rateadas e anteprojeto excluído por padrão. Alternativas podem ser escolhidas explicitamente na interface.
- O preço global utiliza dias de execução, e não o prazo contratual completo. Área em ha e lotes são divisores de preço, não dimensionadores independentes. Os valores históricos não foram atualizados nem validados juridicamente.
- Cadastros reais começam vazios. O orçamento de referência é apenas cenário de cálculo. Inventário e frota são cadastros básicos, não controle completo de movimentações, manutenção ou estoque transacional.
- Os relatórios são impressos pelo navegador, não um PDF emitido/assinado pelo servidor. Os registros financeiros são controle simples por contrato, não contabilidade fiscal.
- A base Django é um MVP por conta, não um SaaS pronto para produção. O cálculo e as validações de negócio são client-side; o servidor guarda o documento JSON e faz validação estrutural básica. Antes de operar comercialmente, implementar modelos relacionais, validação autoritativa no backend (incluindo Decimal e auditoria), organizações/tenants e permissões, controle de concorrência/versionamento do workspace, testes de segurança, backup, HTTPS e deploy. Não expor o servidor de desenvolvimento. Em produção configurar `DJANGO_DEBUG=0`, `DJANGO_SECRET_KEY`, `DJANGO_ALLOWED_HOSTS`, `DJANGO_CSRF_TRUSTED_ORIGINS` e infraestrutura apropriada.

## 6. Verificação realizada

Cálculo inicial reproduz os valores da planilha com arredondamento aos centavos. As 12 telas foram navegadas em Chromium com viewport desktop 1440×900 e mobile 390×844; sem erros JS nem rolagem horizontal da página no mobile. Fluxo de edição de orçamento, salvamento de versão, cliente, contrato, equipe, produção, receita e relatório foi exercitado com armazenamento simulado em memória (restrição do navegador do ambiente de testes). Persistência real no navegador local e backend Django precisam ser verificados no ambiente de implantação.
