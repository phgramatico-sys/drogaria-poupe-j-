# Drogaria Poupe Já SBC · Site institucional

Site da **Drogaria Poupe Já**, uma farmácia de bairro no Riacho Grande, em São Bernardo do Campo (SP).
É um projeto real, feito para um cliente, e faz parte de um sistema com três peças:

| Peça | O que é | Repositório |
|---|---|---|
| **Site** | Vitrine, fidelidade, cadastro e atendimento | este |
| **App de vendas** | Pedidos no estilo iFood (PWA + Capacitor) | [Poupe-J-APP](https://github.com/phgramatico-sys/Poupe-J-APP) |
| **Painel administrativo** | Pedidos, estoque, CRM e equipe | [Poupe-J-APP](https://github.com/phgramatico-sys/Poupe-J-APP) (`admin.html`) |

🔗 **No ar:** https://drogaria-poupe-j.vercel.app

<p>
  <img src="docs/img/site-desktop.jpg" alt="Página inicial no computador" width="64%">
  <img src="docs/img/site-mobile.jpg" alt="Página inicial no celular" width="22%">
</p>

## Funcionalidades

- **Página única e responsiva**, com vitrine de produtos por categoria, seção de serviços e campanhas sazonais (ex.: Dezembro Laranja).
- **Programa de Fidelidade** com catálogo de brindes e simulador de pontos.
- **Cadastro integrado ao CRM**: o formulário grava o contato no banco do painel (Supabase, via função RPC) com consentimento LGPD para receber mensagens. Sem banco configurado, cai para o WhatsApp.
- **Assistente virtual 24h**: responde dúvidas básicas (horário, endereço, entrega, pontos, serviços) e encaminha as complexas (preço, estoque, sintomas, uso de remédio) para o WhatsApp com a pergunta já escrita. Em emergência, orienta ligar para o SAMU 192.
- **"Monte sua farmacinha"**: o cliente marca itens e envia a lista pronta pelo WhatsApp.
- **Status de aberto/fechado** calculado pelo horário de São Paulo.
- **SEO** com dados estruturados (`Pharmacy` em JSON-LD), Open Graph e acessibilidade (ARIA, foco visível, contraste).

<p>
  <img src="docs/img/cadastro.jpg" alt="Formulário de cadastro com consentimento LGPD" width="64%">
  <img src="docs/img/chat.jpg" alt="Assistente encaminhando para o WhatsApp" width="22%">
</p>

## Tecnologias

- **HTML, CSS e JavaScript puro**, sem framework: carrega rápido em celular simples e 3G.
- **Vercel** para hospedagem, com deploy contínuo a cada push no GitHub.
- **Supabase (PostgreSQL)** para o cadastro de clientes, compartilhado com o painel.
- **Função serverless** (`api/chat.js`, Node.js) pronta para ligar uma IA no assistente. A chave da API fica só nas variáveis de ambiente da Vercel, nunca no front-end.

## Estrutura

```
src/src.html   código-fonte do site (HTML, CSS e JS legíveis)
src/img/       imagens, ícones e vídeo usados no site
src/build.py   monta o index.html embutindo as imagens
index.html     site pronto, gerado pelo build (é o que a Vercel publica)
api/chat.js    função serverless opcional do assistente com IA (POST /api/chat)
docs/img/      capturas de tela deste README
```

## Como editar

Edite sempre o `src/src.html` (nunca o `index.html` direto) e gere o site de novo:

```bash
python3 src/build.py
```

O build troca os marcadores `{{LOGO}}`, `{{DEZLAR}}` etc. pelas imagens da pasta `src/img/` em base64. Assim o site vira um único arquivo, que abre num só pedido mesmo em internet lenta. A pasta `src/` não é publicada (ver `.vercelignore`).

## Rodar localmente

Gere o site e sirva a pasta:

```bash
python3 src/build.py
npx serve .
```

O cadastro usa a configuração pública do app (`config.js` com a URL e a chave **anon** do Supabase). Sem ela, o formulário envia os dados pelo WhatsApp.

## Segurança e LGPD

- Nenhuma chave secreta no código: a chave `service_role` do Supabase e a da Anthropic ficam só na Vercel.
- O formulário só marca "aceita receber mensagens" com o consentimento explícito do cliente, e o texto explica como pedir a exclusão dos dados.
- O assistente não indica remédio nem dose: encaminha para o farmacêutico.

---

Desenvolvido por [@phgramatico-sys](https://github.com/phgramatico-sys)
