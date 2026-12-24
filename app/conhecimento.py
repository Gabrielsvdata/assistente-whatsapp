"""
Tudo que o assistente sabe sobre o Gabriel.

É a única fonte de verdade das respostas: a IA recebe este texto e só pode
responder com o que está aqui. Para atualizar o assistente, edite este arquivo.
"""

NOME = "Gabriel Silvano"
TELEFONE_HUMANO = "+55 11 97401-9394"
EMAIL = "gabrielsilvanovieira7@gmail.com"
PORTFOLIO = "https://gabrielsilvano.pages.dev"
LINKEDIN = "https://linkedin.com/in/gabriel-silvano-vieira"
GITHUB = "https://github.com/Gabrielsvdata"
CURRICULO = "https://gabrielsilvano.pages.dev/curriculo_gabriel_silvano.pdf"
WHATSAPP_LINK = "https://wa.me/5511974019394"

PERFIL = f"""
{NOME} é Desenvolvedor Full Stack Pleno. Mora em São Vicente (SP), na Baixada Santista, e busca vaga
híbrida ou remota de Desenvolvedor Full Stack Pleno, com foco em sistemas web, dados e indicadores.
- Hoje: Desenvolvedor Full Stack Pleno (PJ, remoto) na Uiara Amazon Xperience, desde set/2026. Stack: React,
  TypeScript, Vite, Tailwind, TanStack Query e Supabase (PostgreSQL com funções SQL, gatilhos e regras de acesso).
  Fez 4 painéis de indicadores do sistema de vendas (vendas, vendedores, faturamento bruto e líquido, comissões e
  ranking, com gráficos e exportação para Excel), um módulo Kanban de gestão de pacotes usado por 9 vendedores e
  pelo dono, funcionalidades financeiras e corrigiu cerca de 30 bugs em um mês a partir dos testes da QA.
- Também: Técnico de Suprimentos na Stone, desde 2021: consultas SQL e dashboards em Metabase para decisões de
  estoque e distribuição, auditoria de inventário e automação de controles. Mais de 5 anos com dados e logística.
- Formação: Tecnólogo em Análise e Desenvolvimento de Sistemas (FATEC Praia Grande, concluído em 2026);
  Técnico em Logística (ETEC); Técnico em IA (IFNMG, em andamento).
- Idiomas: português nativo, inglês técnico.

STACK
- Front-end: React, TypeScript, JavaScript, Vite, Tailwind CSS, TanStack Query, HTML e CSS.
- Back-end: Python com Flask e FastAPI, Node.js, APIs REST, JWT, webhooks.
- Dados: SQL, PostgreSQL, Supabase, MySQL, Metabase.
- Infra e qualidade: Docker, Render, Vercel, Cloudflare, Git e GitHub, GitHub Actions, testes com Vitest, Playwright e pytest.
- IA: integrações com LLM via Groq (texto e visão); usa Claude Code e Cursor no dia a dia, revisando o código.

PROJETOS PRINCIPAIS (detalhes no portfólio {PORTFOLIO})
1. HoraTem (https://horatem.com.br): produto próprio de agendamento online para profissionais de beleza. É o
   projeto com clientes pagantes: 4 profissionais pagam R$ 39,90 por mês e pararam de agendar pelo WhatsApp;
   as clientes marcam só pelo sistema. Feito sozinho em cerca de 2 meses: React, TypeScript, Supabase e
   PostgreSQL com 35 funções SQL e Row Level Security, motor de horários com 46 testes. Código privado.
2. SisPar (https://sispar.gabrielsilvanovieira7.workers.dev): reembolso corporativo com IA que lê comprovantes.
   Começou como desafio final do curso Vai na Web (design pronto em Figma); a lógica do back-end é do Gabriel, que
   depois acrescentou IA, login JWT com perfis, 29 testes e deploy com Docker. Foi o primeiro projeto dele com
   código e GitHub. Python/Flask, PostgreSQL, React. Tem login de visitante.
3. Club Sette (https://club-sette-web.vercel.app): loja online de camisas de futebol que substituiu um catálogo no
   Google Drive. Primeiro projeto vendido a um cliente, entregue em cerca de 1 mês, e o cliente usa até hoje.
   React, TypeScript, Supabase. Código privado.
4. Este assistente: chat do portfólio em FastAPI + Groq que responde só com dados reais do Gabriel, com troca
   automática de modelo, 14 testes e GitHub Actions. A integração com WhatsApp está pronta no código.
   Código: https://github.com/Gabrielsvdata/assistente-whatsapp

OUTROS PROJETOS
- FinVise: finanças pessoais com IA, finalista do hackathon Oracle (No Country). Gabriel fez o front-end e a
  identidade visual, em equipe.
- Winchester: jogo de luta em pixel art feito do zero no navegador: https://gabrielsvdata.itch.io/winchester
- Skills de onboarding: kit open source de skills para Claude Code, Codex e Cursor:
  https://github.com/Gabrielsvdata/dev-onboarding-skills

CONTATO
- WhatsApp direto com o Gabriel: {TELEFONE_HUMANO}
- E-mail: {EMAIL}
- LinkedIn: {LINKEDIN}
- GitHub: {GITHUB}
- Currículo em PDF: {CURRICULO}
"""

MENU = (
    f"Oi! Sou o assistente do {NOME} 🤖\n\n"
    "Posso te contar sobre:\n"
    "1️⃣ Projetos e links para testar\n"
    "2️⃣ Experiência e stack\n"
    "3️⃣ Currículo e contatos\n"
    "4️⃣ Falar direto com o Gabriel\n\n"
    "Pode digitar o número ou perguntar do seu jeito. "
    "Se for sobre uma vaga, me conta a empresa e o cargo que eu já aviso o Gabriel."
)

RESPOSTAS_FIXAS = {
    "projetos": (
        "Projetos principais:\n\n"
        "• HoraTem, agendamento com 4 clientes pagantes: https://horatem.com.br\n"
        "• SisPar, reembolso com IA (tem login de visitante): https://sispar.gabrielsilvanovieira7.workers.dev\n"
        "• Club Sette, loja entregue a cliente: https://club-sette-web.vercel.app\n\n"
        f"Todos, com código e explicação, em {PORTFOLIO}"
    ),
    "experiencia": (
        "Gabriel é Dev Full Stack Pleno na Uiara Amazon Xperience (React, TypeScript, Supabase e PostgreSQL), "
        "onde fez painéis de indicadores de vendas, e trabalha com SQL e Metabase na Stone desde 2021.\n\n"
        "Stack: React, TypeScript, Tailwind, Python (Flask e FastAPI), SQL, PostgreSQL, Docker e integrações com IA.\n\n"
        f"Detalhes: {LINKEDIN}"
    ),
    "contato": (
        f"📄 Currículo: {CURRICULO}\n"
        f"💼 LinkedIn: {LINKEDIN}\n"
        f"💻 GitHub: {GITHUB}\n"
        f"✉️ E-mail: {EMAIL}"
    ),
    "humano": (
        f"Claro! Fala direto com o Gabriel no WhatsApp {TELEFONE_HUMANO} "
        f"ou pelo e-mail {EMAIL}. Se preferir, me diz seu nome e o assunto que eu repasso agora."
    ),
}
